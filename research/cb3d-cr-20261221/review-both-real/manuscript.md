# theorem thm:same_actual_planes_both

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. For the starting members of U before the Y insertions the sector (S1) is available as in V. In the actual final members after Y changes, (NC1) has its original meaning only: at real $\theta$, the quotient of the positive graph by $u^2$ is uniformly bounded and holomorphic in $u$ on $\Re u>D|u|^2$, for some fixed $D$ per member. No sector reaching into the left half-plane is claimed or required after Y. This applies to every assertion about the final members, including assertions imported from U. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.
# An internal doublet, all seam grades and full pressure approximation

## U1. Statement

**Theorem U.** There is a sequence of finite legal one-seam mirror pairs $A_j,MA_j$ in model units, using the same unit pure incident wave $e^{iz}$, with the following simultaneous properties. We use $\Sigma_j$ for the exposed open face of the connected chamber $Q_j$ inside the negative half of the envelope $O_j$, $Z_j$ for the actual Dirichlet exterior field of $O_j$ and $g_j$ for the pair of real pressures of $Z_j$ into the exterior. The notation $j$ is now a sequence index, not the quadrature index.

1. The materials and chambers are topological balls, $JA_j=A_j$, there is no hidden common fluid and $|A_j\triangle MA_j|$ is bounded below by a positive constant. All the geometry lies in one bounded set. The envelopes converge smoothly on their parameterized faces to a fixed one-seam envelope, keeping the same circular seam and the first six graph coefficients. Each open exposed face is real analytic without a rotational open patch. The positive graph has the bounded holomorphic extension in (NC1) with parameters allowed to depend on $j$.
2. The complete Dirichlet levels on $Q_j$ satisfy
$$
                    \lambda_1<1=\lambda_2=\lambda_3<\lambda_4 ,
$$
with uniform adjacent gaps. Both eigenfunctions at one are even under $J$. There is a real basis $v_{1j},v_{2j}$ of this **actual** doublet such that, with the common direction of differentiation from $Q_j$ into the exterior, the discrepancy
$$
           f_j=\partial_{\nu_{Q_j}}(v_{1j},v_{2j})|_{\Sigma_j}-g_j   \tag{U.1}
$$
extends smoothly to the closed face and vanishes with **every derivative** at every point of the circle. The exterior has no logarithms at any degree there, and the two independent real leading directions of the actual $g_j$ have a uniform nonzero margin on two fixed arcs.
3. For every fixed $s\ge0$ integer,
$$
                           \|f_j\|_{C^s(\bar\Sigma_j)}\longrightarrow0 .
                                                                    \tag{U.2}
$$
The norms may use the smoothly converging face charts. The construction retains a collar of positive depth at the exposed face in smooth collar charts, including the quadrant chart at the seam. The two-dimensional resonant region is wholly internal to the negative half of the housing. The limit of the chambers in the volume and Dirichlet compactness sense below is a fixed layer and a separated smooth internal room. No shrinking radius of the circular seam or shrinking thickness of the exposed layer is required.
4. In particular the actual full Robin loss tends to zero for any family of impedances in the question with a common strictly positive coercivity constant on the imaginary parts. The full far fields of the two physical materials tend to one another. Their actual interior fields have unbounded energy in the sense detailed at the end of the proof.

The assertions in (U.1) and (U.2) apply to the same basis on the same chamber and to its own physical $Z_j$. The radiating exterior solutions are never chosen from auxiliary incident data. The cost of the construction includes degeneration of the interior passages and unbounded modal normalization. No exact zero of the remaining smooth open-face discrepancy is asserted.

Use the rim chapters F through N and V, the analytic extension estimates of S and the fixed-collar transfer proof Z2–Z6 of [ports-body.md](../cr-20261221/ports-body.md). We give the changes, including the true simultaneous approximation needed to keep the seam equations solvable. The housing and the spectral placement here are different from those in Z1 and F2.


Additionally prove Theorem Y of the final six chapters, using only the actual setup of U. Check the full argument including the analyticity estimates in Y5–6, the principal symbols and low and high frequencies in Y10–13, all simultaneous corrections, convergence and all inputs actually used. No claim of equality throughout the face, or of a CB counterexample, is made.
# Exact full angular pressure readings on shrinking curves

## Y1. Statement and roles of the two length parameters

This chapter uses the actual geometries and normalizations of Theorem U (the three outer-wide chapters), in particular its exact complete even doublet. In the signed wall coordinates scaled by $b$ the seam radius is one. Write $W_E$ as in (U.8), and use **minus** the $W_Q$ of (U.8) for the scaled pair to be glued to it. Let $p_E,p_Q$ be their common-direction real conormal **pairs** into the exterior across the open interface. On a zero wall the conjugating factor $\sqrt{R_c}$ just multiplies the pressure. Thus $p_Q=p_E$ is exactly equality in (U.1), including both original real phases. The basis in $Q$ is changed as in U, the outgoing field is always recomputed with the single original unit plane.

**Theorem Y.** The sequence in U can be taken with the following additional property on **each individual finite pair**. There are infinitely many disjoint smooth closed curves on the open exposed face, with distances to the edge comparable to $b R_j$, $R_j\downarrow0$, such that
$$
                 p_Q=p_E\quad\text{everywhere on each curve}.       \tag{Y.1}
$$
They are complete angular graphs, one point at each $\theta$ on each curve. Here $j$ numbers curves on a fixed pair. One can require $R_{j+1}<R_j^2/2$ and any further positive upper bounds chosen at the successive steps. In particular the sum of the radii is finite. All seam derivatives still agree; all spectral, pressure, topological and asymptotic conclusions of U concern these same geometries and fields. The open exposed face is analytic and its positive seam graph satisfies (NC1). We will not require the stronger expanding angular strip in (S1) for the new curves.

The argument uses the positive wall as well as the buried side. All the remote buried calibrations are made with the three-control system in U7. We work at one fixed finite member of U after U10, so may take the subsequent movements arbitrarily small in any prescribed finite norms and relative to the given clearances. The new controls for a reading at $R$ are concentrated at width
$$
                  K=\tau R,\qquad 0<\tau\ll1 .                     \tag{Y.2}
$$
Here $\tau$ is first fixed sufficiently small; estimates as $R\to0$ below are at that fixed $\tau$. This order matters because the readout uses analyticity beyond the formal seam expansions. At each new curve we restart the construction to all orders at a lower finite grade. The earlier readings are corrected along with the new one.



Prove Theorem CU, including SP and CI for the true unit plane, all inputs actually used from U, Y and their genuine physical construction, including the tangent-disk interpretation of (NC1) and changes in the end caps. No angular marker excluding every completion is part of CU; verify its own index obstruction without it. No general uniqueness is claimed.
# The slab and index obstruction on members with full seam and circle readings

## CU1. Result and scope of the selection

Use Theorems U and Y, with the underlying V charts and the U changes to those charts. In particular all pressures and eigenfunctions are computed for the **same** actual geometry at a step. Work in physical model units at wave number one. Write $B$ for the satellite radius denoted $R$ in SP and CI, and $L$ for the distance of either satellite center to the origin. They correspond to $R_b$ and $R$ in U2. The small circular seam radius is still $b$. Reading radii in Y are unrelated to $B$.

**Theorem CU.** Fix any positive integer $m$. In U and Y one can select the two reference end radii equal to a sufficiently large **fixed finite** $B$, and make the choices below so that all the conclusions of U and Y hold and every final envelope has the following additional property:
$$
 \text{every matching one-room completion of this envelope has }
                              \lambda_m(Q)<1 .                 \tag{CU1}
$$
Here the negative outer face $\Sigma$ and the positive reflected face are held fixed, with the physical pressure of that envelope. The estimate is independent of the topology and clearance on a proposed replacement buried side within the one-room hypotheses. In particular, taking $m\ge2$, none of the actual constructed rooms can match, since their full spectrum has $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$. The same exclusion applies to every replacement having fewer than $m$ Dirichlet eigenvalues below one. There is no prescribed nonzero pressure mismatch and no angular marker of AR2 in this selection. We impose control of a remote analytic cap.

For the original $B=12$ one can instead select the common layer and the same type of analytic controls to exclude each constructed member by CI5. This last version uses the thin layer at a specified location and does not carry the arbitrary index assertion.

We use SP and CI directly. The remaining issues are admissibility of these choices in U, control of the actual exterior near the cap and uniform analytic control through the infinite circle construction. In particular smooth approximation alone on the cap would be insufficient. The statement concerns the specified selections, without a claim about all allowed choices in U or Y.


Use also this fixed four-power prescription as specified in AF4.  In a face geodesic collar of $\Sigma$ let $s$ be distance from the seam, $\theta$ arclength on it, $\chi$ a real smooth cutoff supported in the collar and equal to one near zero. Put
$$
 a_p=\chi s^{\alpha_p},\quad
 128\alpha=(34,35,38,44),\quad i(p)=(1,2,1,2)_p,\quad
 \zeta=(1,1,i,i),\quad
 C=i\,\mathrm{Id}+\epsilon\sum_{p=1}^4
 \zeta_p(a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p).
$$
Here $(a\otimes g)w=a\int_\Sigma gw$ and $0<\epsilon$ is sufficiently small as specified below. 
In AF the cutoff should be invariant under $J$, which acts by reversal of the $y$ coordinate in physical space, and the power operator stays fixed for an entire path. Additionally prove Theorem AF below. Check in particular the simultaneous interior observations in U, the complete doublet retuning, the layer limit and signs of both high-frequency responses, the full-sphere physical loss, all four exact levels and ordering of choices of finite budgets. The Y strengthening in CU is not needed for AF. A short extract DT2 supplies an inverse estimate at exact resonance. Only this estimate on the U variant is invoked, not the detuned motions, the unrelated Z construction or any of their further consequences.
# Arbitrarily many simultaneous exact halvings with the entire resonant eigenspace retained

## AF1. Result on physical rooms

Use U with its own reference envelope $O^0$, shell layer $S$ of first Dirichlet level above three, and internal reservoir $\Omega$. Use the **same** model coordinates, $J$ symmetry and real pair order as U. All modes below are at wave number one. The only incident field in every physical problem is $e^{iz}$, coefficient one. In this chapter $g^0$ and $g_j$ denote the true exterior pressure pairs at the reference and constructed envelopes. Moving faces $\Sigma_j$ are identified with the fixed reference face by the smooth converging charts, with the actual area form used in norms on each member.

Use the positive four-power prescription in the question with one fixed small $\epsilon$ and smooth invariant collar cutoff, transported on the common face charts using actual distance to the seam. Put
$$
 X_1=\Phi,\qquad
 X_2=\Psi=\min_{D\in\mathbb R^{2\times2}}\|N D-g_j\|^2_{L^2(\Sigma_j)},
 \qquad
 X_3=\|U_A|_{\Sigma_j}\|_2^2,\qquad
 X_4=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$
Here $N$ is the pair of actual conormals on $\Sigma_j$ of a real basis of the **complete doublet** in the room, with the right matrix action on row pairs. The third and fourth losses use the genuine radiating problem on the actual smooth material. The second is independent of basis.

**Theorem AF.** There are positive constants $p_1,p_2,p_3,p_4$ and $s_*>0$ with the following properties. Given any sequences of positive numbers $\epsilon_j\to0$ and integers $n_j\to\infty$, one may choose the U anchors and a path of real buried motions for each sufficiently large $j$ with these features.

* The anchors have the properties of U, including the two-phase all-order rim identities, vanishing full-face discrepancy in every fixed smooth norm, analytic open exposed face without a rotational patch, and complete even doublet. Throughout each path the envelope and its true exterior pressure, wave and auxiliary operator are **fixed**. The path and anchor use one and the same narrow passage system.
* On the whole descending path, with $s$ running **down** from $s_*$ to $s_*2^{-n_j/2}$, one has **exactly**
$$
                    X_l(s)=p_l s^2\qquad(1\le l\le4).            \tag{AF.1}
$$
The paths start from finite legal materials. Thus the four squared losses have the same successive halving times. The complete room eigenvalues satisfy $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$ with uniform neighboring gaps. The two modes are even under $J$. All topology and one-room assertions of U hold, with a common lower bound on the symmetric difference. In particular $MA$ is also the half-turn of $A$ about the incident axis.
* Use fixed smooth graph charts on five pairs of patches or fewer, with a reflected motion where needed. The paths are smooth, with height and $s$-speed in every $C^m$ norm at most $\epsilon_j$ for $m\le j$. Heights are measured from the corresponding resonant anchor. Hence at loss level $X_1$ the entire change **along the path from there on** costs at most $\epsilon_j\sqrt{X_1/p_1}$ in any such norm. A uniform open neighborhood in these graph coordinates is geometrically safe. The motions are away from the rim. No approximate spectral constraints are used.
* One may additionally require any fixed finite list of real $L^2$ observations of the moving frame pressures to be exactly the observations of $g_j$ throughout the path. Use fixed functionals on pulled-back pairs, for instance. With this refinement the constants may depend on the list. The powers and the physical loads do not change on a path.

The all-order assertion concerns the anchors. The path need not preserve these infinitely many observations. A stronger selection below will exclude completion with the retained spectral index for **any** motions at each selected envelope. There is no positive lower bound asserted uniformly in $j$.

We prove a separate full-face approximation statement en route. For any fixed finite list of real, $J$-even $L^2$ pairs $Z_i$ on the reference face, the pressures of a real frame on true resonant rooms with such tiny motions can converge to
$$
                        g^0+\sum_i \xi_i Z_i                     \tag{AF.2}
$$
in the **whole** $L^2$ norm, uniformly with any prescribed finite number of parameter derivatives on a fixed bounded parameter ball. Here $\xi_i$ are real and $\xi=0$ gives the U anchors. One can take convergence in every fixed derivative order by diagonalization. No uniformity is asserted over the unit ball of choices of the $Z_i$.


Additionally prove Theorem FA below, including the LM and BL results used in its proof. AS2–4 are included for the translated estimates. B2 there refers to the angular norm given just before AS2 with $\Theta_d$ the strip $|\Im\theta|<d$ modulo $2\pi$. Check the actual singular log coefficient, the transport exponents, the four independent buried directions with only one real graph, uniformity in the window and actuation costs, all-grade exactness on every parameter and the order of quantifiers. Verify in particular that one fixed exterior suffices before selecting any desired accuracy or number of levels and that these statements do not prove an exact completion. The fixed $L^2$ observations in FA may be specified on the smooth reference face of U2 and transported by identification to the final analytic open face, as in AF1 and FA7. All physical rooms are at real parameters. All strips and complex parameters in the arguments serve only as estimates.
# A single exterior experiment for all the finite descents

## FA1. The order of quantifiers

**Theorem FA.** Work at $k=1,d=e_z$ with incident coefficient exactly one, and with the one-room geometry, symmetries and four losses of AF1. Use all the smooth physical material requirements of U. One can choose **once**, before specifying any desired number of levels or accuracy,

* one bounded envelope $O$ with one orthogonal circular rim, real analytic on the open exposed faces, with no open rotational patch there, the actual outgoing experiment $Z$ on its exterior and its entire pressure pair $g$ on $\Sigma$,
* one impedance of the four-power prescription, one thin comparison layer $S$, one interior reservoir $\Omega$ and fixed locations of the motion charts,

so that the following statements hold. The exposed wall here includes the entire face outside the rim. No chamber is presupposed on taking the pressure.

1. Let $Z_i$ be **any fixed finite list** of real $J$-even smooth pairs on the closed exposed face, flat on the rim. There are families of finite legal rooms with the common envelope, parameterized by an arbitrary fixed bounded closed real ball of coefficients $\xi$ about zero. The entire eigenspace at one has a real frame whose conormal pair $N$ satisfies
$$
       j_\Gamma^\infty(N-g)=0,\qquad
       N\longrightarrow g+\sum_i \xi_i Z_i
                \quad\text{in every fixed } C^t(\bar\Sigma).       \tag{FA.1}
$$
The jets are **exact for every parameter on every member**, including all angular derivatives. Convergence includes any fixed number of parameter derivatives. For arbitrary $J$-even $L^2$ pairs one has the identical jet assertion and the convergence in full $L^2$. The squared loss $\Psi$ is still computed using the best matrix, not the displayed frame.

2. There are $s_*>0$ and four numbers $p_l>0$ for which (AF.1) holds over **any prescribed finite** interval $[s_*2^{-n/2},s_*]$ with this *same* $O,Z,g,C$. All the jet identities just stated hold throughout the actual descent. Any fixed finite list of real $L^2$ pressure observations as in AF1 can be required exact throughout. The choice of the finite list may precede the choice of $O$ and of the four rates. The anchor for a family is at $\xi=0$, before the choice of initial point of descent. The paths use just buried motions, now also in a rim collar, flat there at the seam. In fixed graph charts the heights from the anchor and the speeds in $s$ can be required below **any** positive tolerance in **any** prescribed finite $C^t$. There is a common geometrically safe open ball for the changes in the charts in a fixed low norm with the indicated join conditions. The cost from any level to the last is bounded by the speed tolerance times $\sqrt{\Phi/p_1}$.

3. All rooms have $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$ with uniform neighboring gaps and both modes even under $J$, no hidden component and a common positive lower bound on the symmetric difference. The frames in (FA.1) have the mass normalization limit (U.13) after multiplication by their small $\alpha\to0$. There is no bounded normalized mass hypothesis. We may further make the CU selection, with any one fixed $m\ge2$ chosen in advance. In that selection no matching room at this envelope can retain the indicated spectral placement. There is no explicitly required nonzero reading of a chamber field in the construction of the anchors.

These quantifiers do not give one starting room supporting all descents. The construction of a finite room depends on the requested accuracy or last level. The exposed pressure in every single formula is computed with the **same** pure wave, with neither a prescribed continuation on the open face nor an extra wave at any stage.



Now prove Theorem JA below using the new controls JA through JH. The preceding HA to HG chapters provide inputs as indicated there; the HA joint realization for one physical projection is not a premise and is not requested in this review. Focus on the two-phase nonlinear construction, actual scaled contact signals, all angular frequencies and smooth limiting argument. No equality on a surface patch or complete solution of CB is asserted.
# Both components of the physical field and the resonant pair on one envelope

## JA1. Statement

Use the physical model and hypotheses in HA1. In particular $A$ is an actual smooth material, $Q$ the one connected difference chamber, $Z$ the outgoing total field of the common envelope $O$, and $U_A$ the true total field of $A$, with the **same** coefficient-one incoming plane wave $e^{i z_{\rm phys}}$.

**Theorem JA.** There are one fixed $O$ as in FA2, one fixed comparison layer and reservoir as in U, and a sequence of finite legal rooms as in U1 with
$$
        j^\infty_\Gamma U_A=j^\infty_\Gamma Z,\qquad
        j^\infty_\Gamma\partial_\nu(v_1,v_2)=j^\infty_\Gamma g , \tag{JA.1}
$$
on **each** member of the sequence. The first identity is complex and uses the smooth physical wall of the single material. The second uses a real frame of the complete doublet at one in $Q$, with $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$, and its normal into the exterior across $\Sigma$. Both neighboring gaps have a common positive lower bound. The second identity holds with the same frame for which the full pressure discrepancy tends to zero in every fixed smooth norm on the closed face. The positive arm is fixed and real analytic in the open face, with the nonrotation witness and the positive-sector property of FA2. The optional CU choice is allowed.

All orders in (JA.1) include all angular derivatives at **every** point of the common circle. In particular the physical BG2 conditions of PI hold for every real projection at once. We retain smoothness of the signed wall, with no claim of an angular analytic strip across its negative side in the final limit. The construction changes the buried geometry by a countable sequence of disjoint smooth oscillatory corrections at the rim, with simultaneous adjustments on fixed interior patches. The limit on each member is a single smooth geometry, with finite internal passages and the exact doublet. No incident data are adjusted and the physical exterior equation is solved anew on each material.

We will use HA–HG for several local and uniform estimates but not their conclusion (HA.1). The new point is a second independent real direction on the buried arm, generated by the **quadratic** shape response with a positive tensor of amplitudes. An angular average used to solve for amplitudes is removed before passing to the next step. There is no averaging of the experiment in (JA.1). The loss of compactness and the open-face gap in the conclusions are as in U12.

## proof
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

## Uniform estimates and dependence

All estimates for a given finite truncation use only finitely many derivatives of the graph, a fixed local tube with $b$ bounded above and away from zero, uniform coordinate bounds and the $H^1$ norm of the field on a slightly larger tube in $E$. Norms for the field and for its expansion coefficients are linear bounds in that $H^1$ norm. They hold uniformly on bounded sets with these controls. One useful low regularity version is as follows.

For integer $j\ge0$, assume the graph has bounded continuous derivatives $\partial_u^i\partial_\theta^l$ for $0\le i\le6$ and $0\le l\le j+18$ with (E7). The two functions $c_2,c_6$ have bounded $H^{j+1}(S^1)$ norms with the preceding linear bound. If after the flattening below the field is an analytic family into $H^1$ and the graphs are analytic into this mixed space, both extracted coefficients are analytic into $H^{j+1}(S^1)$, hence into $C^j$. Analytic dependence means locally real analytic with Banach space parameters. This also works in the scaled variables $T=t/b,X=x/b$ with fixed tube, where the operator has $L(T)=b^2+(1+T)^{-2}(\partial_\theta^2+1/4)$ and the two center coefficients are $b^2c_2,b^6 c_6$. In this form a parameter $b$ can tend to zero provided the scaled equation, graph bounds, (scaled) fixed first five coefficients with their continuous $b=0$ values, and field bounds persist. No physical scattering statement at zero frequency is required.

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

### Pressure and the zero test

On $\Sigma$, one has $\varphi=-\pi/4+O(r)$ and the unit normal into $E$ is the positive angular unit vector up to $O(r)$. In the geodesic collar $r=s+O(s^2)$ and the physical azimuth differs smoothly from its initial value by $O(s)$. Normal differentiation of the factor between $W$ and $Z$ contributes zero times the Dirichlet trace. At leading degree $W=c_2(t^2-x^2)=2c_2ua$ up to higher orders. In (E5) at $m=10$, the normal angular derivative of $\cos(10\varphi)$ has factor $-10\sin(-10\pi/4)=10$ before division by $r$. This proves (E8), including the sign, with the differentiated remainder controlled by (E2).

For equal far fields, Rellich uniqueness gives equality of the two physical totals on the connected exterior $E$ of the union. The restrictions there have zero Dirichlet trace on both open faces and belong locally to $H^1$ up to the edge. By exterior Dirichlet uniqueness they agree there with $Z$. The total for $A$ is smooth up to the complete smooth wall of $A$ by Dirichlet boundary regularity. Its normal derivative along the smooth face $\Sigma$ therefore has a one-sided smooth extension to the edge. This contradicts (E8) at any point with $T_{10}\ne0$, by Taylor's theorem through degree nine in $s$. No continuation of the solution through an entire difference room is used.


# The prescribed five-jet, the actual tenth obstruction and higher triangular terms

Use the coordinates and normalizations of Theorem E. This chapter also gives the elementary geometric checks for the radial trial in part four of the stage question. It keeps the trial separate from any modified exterior.

## Local construction

Take the analytic even comparison field $T/\sqrt b$ independent of $\theta$ with the prescribed Cauchy data (MT, rooms-04, PC11). The local analytic equation is solved by Cauchy–Kowalevski at the noncharacteristic plane $x=0$. Only a finite polynomial calculation is needed here. If $D_n=\sum_j p_{n,j}t^{n-j}x^j$, the recurrence at even $j\ge2$ is
$$
 p_{n,j}=-\frac{(n-j+2)(n-j+1)p_{n,j-2}
             +\sum_{k=0}^{n-j}L_k p_{n-2-k,j-2}}
                     {j(j-1)}.                               \tag{T1}
$$
All odd $j$ are zero and missing lower terms count as zero. For the Cauchy data use
$$
 p_{2,0}=1/2,\qquad p_{4,0}=1/(4b^2)-(1+1/(4b^2))/24
$$
and all others zero. The leading term is $ua$. Substitute $a=u\eta$ and divide by $u^2$. The resulting analytic equation has derivative one in $\eta$ at $(0,0)$ and therefore defines the analytic sheet through the $u$ axis. At trace degree $n$ its new coefficient $h_{n-1}$ has multiplier one from $ua$. For the trace through degree six the successive residuals are
$$
 h_2,\quad h_3-1/(4b^2),\quad h_4+\sqrt2/(192b^3),\quad
 h_5-1/(120b^2),                                              \tag{T2}
$$
each evaluated after setting the earlier residuals to zero. One direct check is to insert
$$
 H_3=1/2,\quad H_4=-1/48,\quad H_5=B_0/30,\qquad
 B_0=b^2,\quad y_0=u/(\sqrt2 b),\quad
 H=h/(\sqrt2 b)=\sum H_i y_0^i.
$$
Then $t/b=y_0+H$, $x/b=y_0-H$. For the comparison field divided by $b^2$ the scaled center coefficients required by the traces at orders $3,4,5$ are $0,1/4-(B_0+1/4)/24,0$ with center coefficient $1/2$ at order two. With these values the order six trace vanishes. This follows by (T1) and is reproduced in the last checks of the script **edge-ten.py**. The triangular multiplier one proves (T2) and determines the five-jet without making any assignment to the actual sixth center coefficient.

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

## Complete formula at degree ten

Use dimensionless functions
$$
 A_0=b^2 c,\qquad L=b^6 d_6,\qquad H_j=(\sqrt2 b)^{j-1}h_j.
$$
For compactness in the next display only put $A=A_0$, $B=B_0$, $K=H_7-2H_6$. Primes are $\theta$ derivatives. We obtain
$$
\begin{aligned}
 32 b^{10} T_{10}
  ={}&A\left(-\frac{143}{51840}+\frac{2881}{15120}B
              -\frac{407}{14175}B^2+\frac{2}{567}B^3\right)\\
    &+A''\left(\frac1{48}-\frac{158}{945}B+\frac4{567}B^2\right)
           +A''''\left(\frac1{405}+\frac2{567}B\right)\\
    &+ A\left(4H_9+\frac{H_6}{18}-\frac{1+4B}{9}H_7\right)
       +\frac{2 A K''+4 A' K'-4 A''K}{9}
       -\frac{128}{105} B L .                                \tag{T4}
\end{aligned}
$$
In particular the coefficient on $d_6$ in $T_{10}$ is $-4/(105 b^2)$. Denote by $T_{10}^{(0)}$ the expression at $d_6=0$ with the actual $c$. The order-ten compatibility equation is
$$
             d_6=\frac{105 b^2}{4}\ T_{10}^{(0)}.              \tag{T5}
$$
It holds exactly when the logarithm at that degree vanishes. The true logarithm coefficient is $4T_{10}/\pi$ in $W$, including its phase. For $\sqrt\rho\, Z$ every field coefficient is multiplied by $\sqrt b$.

To reproduce the full algebra of (T4), work in $t/b,x/b$. In (T1) replace $L_k$ by $(-1)^k(k+1)Y+\mathbf1_{k=0}B_0$. Start at each degree with center coefficient zero. The provisional trace at degree $n$ is exactly
$$
 \sum_{\ell\le n,\ j\ {\rm even}}p_{\ell,j}
        [y_0^n](y_0+H)^{\ell-j}(y_0-H)^j .
$$
Only $H_i$ through $i=n-1$ can occur. The trace divisor for a new center harmonic is $\sum_{j\ {\rm even}}\binom nj (-1)^{j/2}$, since its value is taken at $(1,1)$. If this is nonzero take the negative provisional trace divided by that divisor, otherwise retain $A_0$ at degree two and $L$ at degree six. For the degree-ten provisional trace divide by $(\sqrt2 b)^{10}=32b^{10}$. These finite sums are an alternative exact expression for (T4). The script **edge-ten.py** evaluates them over rational polynomial coefficients including the angular product rule. Its output **edge-ten.txt** gives all the center values and the unscaled trace before division. The center printed at degree ten is the provisional zero and carries no physical assignment.

## Direct graph term and the effect of recalculating the exterior

For $n=10,14,\ldots$ with all previous resonances compatible fix the previous free coefficients and change just
$$
 \Delta h_{n-4}=s_0,\qquad\Delta h_{n-3}=f,\qquad
 \Delta h_{n-2}=e_0,\qquad\Delta h_{n-1}=g.
$$
These high coefficients cannot disturb a lower resonance at fixed free data. Then
$$
\begin{aligned}
 \Delta T_n={}&2cg+\frac{L_0(cf)}{2(n-1)}-\frac{f L_0 c}{6}\\
 &+(2n-16)h_4 c s_0+
 \frac1{\sqrt2}\left[\frac{L_1(c s_0)}{2(n-1)}
                         -\frac{s_0 L_1 c}{6}\right].         \tag{T6}
\end{aligned}
$$
To prove this, $D_2=2cua$, $D_3=0$, and
$$
 D_4/r^4=-\frac{L_0 c}{12}\cos(2\varphi)+2h_3 c\cos(4\varphi).
$$
Its $a$ derivative at $a=0$ is $-u^3L_0 c/6$. Similarly (E3) with source $-t L_1 D_2$ gives
$$
 D_5/r^5=-\frac{L_1 c}{32}\cos(3\varphi)
          -\frac{L_1 c}{48}\cos\varphi
          +(2\sqrt2 h_4 c+L_1 c/96)\cos(5\varphi).
$$
Its $a$ derivative there is $u^4(-10h_4 c-L_1 c/(6\sqrt2))$. For $D_4$, the correction to this derivative from moving to the old face has order at least five in $u$. These are all direct contributions together with $2cg$, since the new powers are at least $n-4$ and products of two such changes start above $n$.

Write $\tau=\sin(n\pi/4)$. The earliest changes to the field polynomials are
$$
 \Delta D_{n-3}=-2\sqrt2\tau c s_0\,\Re(\xi^{n-3}),\qquad
 \Delta D_{n-2}=-2\tau c f\,\Re(\xi^{n-2}).
$$
Indeed the harmonic divisors are $\tau/\sqrt2$ and $\tau$. The trace change of the former at degree $n$ is $2(n-3)h_4 c s_0$ by its angular derivative. The latter contributes zero there since $\sin((n-2)\pi/4)=0$. Degree $n-1$ cannot contribute by $h_2=0$, in particular $e_0$ is absent. For the degree $n$ equation the new source is
$$
             -L_0\Delta D_{n-2}-t L_1\Delta D_{n-3}.
$$
Only its angular frequency $n-2$ contributes to the trace, as $\cos((n-4)\pi/4)=0$. The factor from inversion and tracing is $\tau/(4(n-1))$. Adding these changes gives (T6).

In particular, writing $\omega=\Im(\bar c c')$, $\widehat f=f-\sqrt2 s_0/b$ and taking real wall coefficients gives
$$
 \Im(\bar c\,\Delta T_n)=
 \frac{\omega\widehat f'-(n-4)\omega'\widehat f/6}{(n-1)b^2}. \tag{T7}
$$
No extra real phase is available from the direct $s_0$ term. The transverse equation (T7) degenerates at zeros of the Wronskian. This calculation alone gives no surjectivity there.

For actual changes of the exterior use the full chain rule. At fixed $b$ and fixed (E7), let $\mathcal B_h c=T_{10}^{(0)}$ in (T4). Along a differentiable family with differentiable fixed-chart physical pullback, the linearized value is
$$
 \dot T_{10}=(\dot{\mathcal B}_h)c
       +\mathcal B_h\dot c-\frac4{105b^2}\dot d_6.             \tag{T8}
$$
Here $(\dot{\mathcal B}_h)c$ is precisely (T6) at $n=10$ for the wall velocities, while $\dot c,\dot d_6$ are derivatives of the actual exterior center values. For analytic pullbacks this follows directly from Theorem E. For $C^1$ pullbacks with smooth spatial control the same estimates apply to differences and their first derivatives by the linear strip construction. More explicitly one may apply the analytic argument to the local solution map taking both the graph and outer cutoff data as inputs. On a sufficiently thin fixed flattened collar with zero traces on its sides and ends, the local divergence form is coercive by transverse Poincaré. Multiply the pulled back field by a fixed radial cutoff equal to one near the edge and vanishing before the outer end. The commutator with the differential operator is a bounded analytic map of the graph and an $H^1$ input into $H^{-1}$ supported away from the edge, using the weak divergence form. Inversion by a local Neumann series gives an analytic $H^1$ family agreeing near the edge with the original field at the prescribed inputs. Theorem E thus applies on the smaller collar. Take the input even and with both face traces zero, which is preserved by the fixed chart. Composition with a $C^1$ family proves the claim. The same argument gives a uniform local Lipschitz estimate on bounded small neighborhoods. In particular, a far-cap displacement leaves only the last two terms of (T8). Ignoring those terms for a fixed actual displacement would give only a partial derivative.

## The finite radial trial

On the profile above write $r_0=R_0/b$. Then
$$
 r_0^2=1+2y_0+2H+2y_0^2+2H^2,\qquad
 v=(y_0-H)/r_0 .
$$
To check the conversion put $w=r_0^2-1$ and use $\log r_0=\frac12\sum_{j=1}^5(-1)^{j+1}w^j/j$ and $r_0^{-1}=\sum_{j=0}^5\binom{-1/2}{j}w^j$ modulo $y_0^6$. Subtract the current residual coefficient at degree $j$ times $v^j$, successively for $j=1,\ldots,5$, since $v=y_0+O(y_0^2)$. The coefficients, also obtained by **edge-ten.py**, give
$$
 P_5(v)=v+v^2+\frac{11}{6}v^3+\frac{95}{24}v^4+
                   \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Consider the material interior to the radial graph
$$
 R(\omega)=b\exp\left(\frac{P_5(v)}{1+(2v)^6}
                +\frac{v^7}{2}+v^6 f(\omega)\right),
 \quad f(\omega)=(\omega_y+2\omega_z+\omega_y\omega_z)/10,
 \qquad v=\omega_x.                                         \tag{T9}
$$
It is positive and real analytic on the sphere, including the poles. The first five coefficients are unchanged. The map between its logarithm and the wall graph has an invertible linear change at the seam by $v=y_0+O(y_0^2)$ and the nonzero radial component of the normal. Thus the actual graph satisfies (E7). The degree-six angular part is nonconstant since $f$ is nonconstant at $v=0$, and its multiplier at fixed $u$ is nonzero. For instance at the seam radial displacement $\delta R$ at fixed direction changes $a$ by $\delta R/\sqrt2$, with no adjustment from the leading slope $h_u(0)=0$.

The reflection $M$ preserves $f$. The odd part of the displayed exponent is strictly positive for $v>0$, so $R(\omega)>R(M\omega)$ on that hemisphere. Both bodies are smooth embedded radial balls with connected one-sided full walls and connected exteriors. The room between the two radii in $v<0$ has positive volume and is connected, being parametrized by the open hemisphere times the open interval. It has exactly the two smooth faces of the question and the circle seam. The common fluid above the larger radius is connected. The two walls have orthogonal normal directions there by (E7).

No open patch of this analytic trial can be rotational about any line. If a rotation generator is tangent on an open patch of the wall, its scalar product with the analytic normal vanishes everywhere by analytic continuation. In coordinates $(x,Y)$ with $Y=(y,z)$ the generator is of the form
$$
   (\alpha+w\cdot Y,\ \beta-xw+K_0Y),\qquad K_0^\top=-K_0 .
$$
The wall in a collar is $\rho=b+x+O(x^3)$, with angular dependence only from order six. At $x=0$ tangency gives $\beta\cdot n=\alpha+b w\cdot n$ for every planar unit vector $n$, hence $\alpha=0$, $\beta=b w$. Differentiate the tangency condition in $x$ at fixed angle. This gives $-w\cdot n=w\cdot n$ since $\rho_{xx}=0$ there and the angular derivative term is $O(x^6)$. Thus $w=0$. The remaining planar rotation would require angular independence, already contradicted at order six. This proves the claim for both reflected walls and both open exterior faces.



# A real outer pressure test with the complete chamber doublet

## O1. Scope

Use model units $k=1$, $p=e^{iz}$ and the involutions $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$. The edge variables are
$$
 z+iy=\rho e^{i\theta},\quad t=\rho-b,\quad
 u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2 .
$$
The material $A$ is on the side $a<H(u,\theta)$, $B=MA$. We use precisely the five-jet
$$
 H_5^{\rm fix}=\frac{u^3}{4b^2}-\frac{\sqrt2\,u^4}{192 b^3}+\frac{u^5}{120b^2}.
$$
Here and below $h_i=[u^i]H$ are ordinary power coefficients. The common unbounded fluid has a right angle, bounded locally by the positive arm and its reflection. Its total field is $Z$ with unit incident coefficient. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad c=[t^2]W(0,t,\theta),\qquad d_6=[t^6]W(0,t,\theta),
 \qquad \omega=\Im(\overline c\,c').
$$
We use the *actual* exterior coefficients. Primes on circle functions indicate $\partial_\theta$. We use the edge expansion chapter for the existence and estimates of these coefficients, for the automatic compatibility in degree six and for the degree-ten obstruction $T_{10}$. In particular the leading term is $2cau$, and a change of $h_9$ alone by $g$ at fixed $c,d_6$ changes $T_{10}$ by $2cg$. The equation with a nonzero $T_{10}$ has a nonremovable logarithm in degree ten. The estimates used below are continuous control of $c,d_6$ through any fixed angular order from the local pulled-back field in $H^1$ and the graph through six radial derivatives and sufficiently many angular derivatives. A scaled version at wave number zero follows from the identical estimates with the bounded zeroth-order coefficient $b^2$ in the scaled equation. We specify the pullbacks below.

**Theorem O.** There exist finite, $J$-symmetric, smooth one-seam pairs as above with the following properties simultaneously.

* Each material is a topological ball with embedded connected smooth boundary and connected exterior. The chamber $Q=B\setminus\overline A$ is connected in $x<0$, with just the two specified faces. The common fluid is connected. The symmetric difference has positive volume.
* The full Dirichlet eigenvalue at $1$ on $Q$ has multiplicity exactly two. There is one lower eigenvalue. This property can be retuned under sufficiently small $J$-symmetric deformations by changing the buried face alone.
* $c$ is nowhere zero and $\omega/\sin\theta$ extends smoothly without zeros. In particular the two real phases of the leading pressure are independent on two edge arcs, with a quantitative bound below.
* $h_6$ is nonconstant and $T_{10}\not\equiv0$. One can require no open patch of either outer face to be a surface of revolution about any line.

For these fixed envelopes **every** admissible buried wall fails the true equal-far-field test. Indeed equality would identify $Z$ on the exterior with the restriction of the true smooth-wall total field of $A$, by Rellich, reflection and exterior uniqueness. Smooth boundary regularity gives a Taylor expansion to order ten up to the seam, contradicting the logarithm.  This last observation is pointwise in the wall. The optional quantitative O7 is outside this theorem.

## O2. Small center, fixed incident wave

In terms of $v$ equal to the $x$-component of a unit direction, take the central $A$-body with radius
$$
 b\exp L_b(v),\qquad L_b(v)=v+\chi(v)(P_5(v)-v),
$$
where $\chi$ is even, smooth, equal to one near zero, between zero and one, and supported in $|v|<1/4$. Here
$$
 P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
        \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Substitution of $v=x/\sqrt{x^2+\rho^2}$ gives the fixed jet above as verified in the edge computation. The odd difference is strictly positive for $v>0$. Reflect this body in $x=0$, taking the regular union as central envelope. After scaling by $1/b$, its shape is an analytic family in $b^2$ near zero. The dimensionless coordinates in this section are $(X,Y,Z_*)=(x,y,z)/b$, $\rho_*=\rho/b$, $T=t/b$, $a_*=a/b$, $u_*=u/b$. The center's rotation symmetry is used only to prove a nondegeneracy estimate. It is removed at the seam in O6.

Here are details of the low-frequency argument. On a fixed enclosing sphere of radius $L$ in scaled units the exact exterior outgoing Dirichlet-to-Neumann multiplier on degree $l$ is
$$
 N_{b,l}=-(l+1)/L+ib+b P_l'(bL)/P_l(bL),\qquad
 P_l(w)=\sum_{j=0}^l\frac{(2l-j)!\,l!}{(2l)!\,j!\,(l-j)!}(-2iw)^j .
$$
This follows by substitution of $r^{-l-1}e^{ibr}P_l(br)$ into the radial equation. Each coefficient has magnitude at most $1/j!$. Thus the family is analytic uniformly near zero after subtracting $N_0$, including between the $H^{1/2}$ and $H^{-1/2}$ trace spaces. At zero, the negative boundary term $-N_0$ and the gradient energy give coercivity. At each fixed positive frequency the same truncation gives an invertible Dirichlet scattering problem on a bounded Lipschitz exterior with connected fluid. For clarity, $P_l(w)\to e^{-iw}$ locally uniformly with derivatives, and $P_l$ has no positive real zero by the nonzero flux of its radial outgoing solution. Hence $N_b-N_0$ is bounded in $L^2$, a compact perturbation in the variational form by compactness of the trace. The homogeneous problem vanishes by the exterior radiation identity, Rellich and continuation. This reasoning also applies to a finite number of disjoint components.

In a seam neighborhood pull back by
$$
 (U,D,\theta)\longmapsto (u_*,a_*,\theta)
 =(U+H_*(D,\theta),D+H_*(U,\theta),\theta),
 \quad H_*(s,\theta)=H(bs,\theta)/b
$$
on the quadrant. Use the relative map from the old to the new collar and interpolate away from the edge in smooth face charts, keeping the enclosing sphere fixed. More explicitly the prescribed displacement on each open face away from this collar can be given by a transverse graph, with parametrization chosen to agree on the overlap by blending the tangential reparametrizations in a face coordinate. Extend by a tubular cutoff, using the collar map on the smaller collar. For radial families analytic in $b^2$ the central seam graph is analytic jointly near the seam, and one may use radial maps on the remaining surface, interpolating the two face parametrizations within the overlap where both are analytic in surface variables. These maps are small in Lipschitz norm relative to the identity. For isolated jet perturbations supported in a smaller collar the quadrant displacement already cuts off in its own argument. Multiply each displacement by a second cutoff in the transverse argument, identically one over the entire relevant strip on the face. Then no tangential interpolation is needed. The pulled-back energy forms depend analytically in operator norm under analytic Lipschitz displacements by the Jacobian formula. Invertibility persists by the Neumann series. The incident data enter on the sphere by $\partial_r p_*-N_b p_*$. The same construction gives continuity under smooth convergence of graphs and local parametrizations.

Let $A_0,B_1$ be the quadratic edge coefficients of $\sqrt{\rho_*}$ times the static total fields with respective harmonic incidents $1,Z_*$ on the limiting central envelope, factoring out $\cos\theta$ in the second case. Scattered parts decay. We claim
$$
                         A_0>0,\qquad B_1>0.                       \tag{O.1}
$$
The constant-incident solution is positive by the maximum principle. The dipole-incident solution is odd in $Z_*$ and positive on the exterior with $Z_*>0$. To check the latter at infinity, its decaying correction is $O(1/r)$ with derivative $O(1/r^2)$ by the exterior harmonic representation. For $Z_*\le r/2$ integrate the derivative from the plane $Z_*=0$ to bound the correction by $O(Z_*/r^2)$. For $Z_*>r/2$ its value bound suffices. Apply the maximum principle. Rotation invariance about $X$ separates exactly the zero and first cosine modes. After multiplication by $\sqrt{\rho_*}$ the two positive meridian functions solve
$$
 {\cal L}_m w=\left(\Delta_{a_*,u_*}+(1/4-m^2)/\rho_*^2\right)w=0,
 \quad m=0,1.
$$
Write $h$ for the limiting positive graph and suppress stars on $a,u$. In the small angular sector the function
$$
                 (a-h(u))(u-h(a))(1+a+u)
$$
is positive inside, zero on the arms, and has $\mathcal L_m$ strictly positive, since its Laplacian is $2(a+u)+O(a^2+u^2)$ and $h=O(u^3)$. A small positive multiple is dominated by $w$ on the outer circular arc, including near its endpoints by the ordinary boundary point lemma on the open arms. Comparison holds on this small sector by testing with the negative part and using the Dirichlet Poincaré bound on the containing disk. Evaluation on the bisector proves (O.1).

Consequently, if the regular physical incident field near zero is even under both $M,J$ and has Taylor data $C+D z+O(|(x,y,z)|^2)$, the scaled edge coefficient for this isolated center has expansion
$$
             b^2c=A_0 C+b(K C+B_1D\cos\theta)+O_{C^j}(b^2)          \tag{O.2}
$$
for every fixed $j$. Here $K$ is a constant accounting for the first derivative of the radial radiation problem on constant data. Indeed on the scaled sphere the regular field and its derivatives have the two displayed orders, with the sphere forcing expanded by the multiplier formula. The shape and interior equation have no first variation at zero. The only angular first harmonic in the first derivative comes from the incident linear term. The edge estimates give the expansion in $C^j$ by applying them to difference quotients, or by analytic dependence. For the latter argument with fixed physical background, the regular incident solution is analytic in a ball about zero. The construction of this background and the correction due to scattering back to it follow next.

## O3. Three attachments and two pressure directions

Choose three directions
$$
 e_\ell=(1/2,(\sqrt3/2)\sin(2\pi\ell/3),(\sqrt3/2)\cos(2\pi\ell/3)),
 \qquad 0\le\ell<3 .
$$
First take all six balls of radius $\pi$ with centers $R e_\ell,R M e_\ell$, without necks or center. At $R>9$ they are disjoint and strictly on their respective sides. For this six-ball problem alone the true total field near the origin is
$$
                   C(R)+D(R) z+O(|(x,y,z)|^2)
$$
by $M,J$ symmetry. Both coefficients are real analytic in $R$ by local translations of the obstacles, cut off before the origin and a truncating sphere, and the invertible exterior equation of O2. Interior derivative evaluation is continuous by elliptic regularity. As $R\to\infty$, $(C,D)\to(1,i)$. To see this, solve for the six scattered components using isolated outgoing solution operators from Dirichlet $H^{1/2}$ traces. The off-diagonal trace operators are $O(1/R)$ by Green representation on translating spheres of fixed radius, including one spatial derivative, while each individual incident trace is bounded. A Neumann series and the same representation at the origin prove the limit. Hence choose a finite $10<R<12$ with
$$
                     \mu=A_0 B_1\Im(\overline C D)\ne0 .              \tag{O.3}
$$
This specifies an existence construction, for instance taking the first successful rational in any enumeration with a certified strict test. No numerical lower bound for this choice of $R$ is assumed.

Now insert the central envelope. In scaled coordinates the incoming field there is the six-ball background plus a regular return of size $O(b)$ in fixed physical $C^j$ norms near zero. Here is a direct estimate. On scaled incident Dirichlet and derivative data on the fixed sphere at $L$, use the product $H^{1/2}\times H^{-1/2}$ norm. For regular Helmholtz data the isolated scattered field's Cauchy traces there are bounded by a uniform constant times this norm, by O2. Their outgoing representation at fixed physical distance has kernel $b\,e^{i|X_{\rm ph}-bY|}/(4\pi|X_{\rm ph}-bY|)$ in scaled sphere variables $Y$, and its scaled normal derivative. All required derivatives on the remote balls are $O(b)$. Solving the six-ball return problem therefore sends these data to regular solutions of size $O(b)$ on a fixed physical neighborhood, with all fixed derivatives controlled. Restriction back to the scaled sphere is bounded. Sum the resulting norm-convergent series. Superposition solves the exact scattered problem by its traces, so no independent extra incidents have been introduced. The return contributes $O(b)$ constant data and $O(b^2)$ variation at the scaled center, hence
$$
 \widehat c:=b^2 c=A_0 C+b(K_b+B_1D\cos\theta)+O_{C^j}(b^2),
                    \qquad |K_b|=O(1).                              \tag{O.4}
$$
In particular $\Im(\overline{\widehat c}\,\widehat c')/\sin\theta=-b\mu+O(b^2)$ uniformly. For the division at the two endpoints use evenness under $J$, which forces the numerator to vanish there, and take $j\ge2$ in (O.4).

Use the two arcs $\cos\theta>3/4$ and $\cos\varphi<-3/4$. Choose $b>0$ sufficiently small. By (O.4) and (O.3) we may allow a further sufficiently small $J$-even $C^2$ perturbation of $\widehat c$ and still have
$$
 \begin{split}
  &A_0|C|/2<|\widehat c|<2 A_0|C|,\qquad
  |\Im(\overline{\widehat c}\,\widehat c')/\sin\theta|>b|\mu|/2,\\
  &|\Im(\overline{\widehat c(\theta)}\widehat c(\varphi))|>b|\mu|
          \quad\hbox{on the two arcs}.
 \end{split}                                                        \tag{O.5}
$$
These strict inequalities can also be imposed on the closed arcs. The leading pressure vector on the exposed $\Sigma$ is $G=2(\Re c,\Im c)^{\mathsf T}$, since the exterior direction on that arm is increasing $u$ to leading order, and arclength from the seam agrees with $a$ to first order. For the two-column matrix $[G(\theta),G(\varphi)]$, the determinant divided in absolute value by the Frobenius norm gives
$$
                  \sigma_{\min}\ \ge\ \frac{|\mu|}{\sqrt2\, b A_0 |C|}.
                                                                    \tag{O.6}
$$
This bound involves the actual finite background of (O.3) and the two static coefficients of (O.1). It does not import a prescribed edge phase from a different obstacle.

## O4. Connecting the materials and tuning the full spectrum

Fix the small $b>0$ just chosen. Vary the common satellite radius $s$ over a sufficiently small closed interval containing $\pi$ in its interior. By continuity we retain (O.5) with room on that interval. Join each positive-side ball to the central $A$ by a tube of radius $\eta$ along its ray, with smooth flares of size $O(\eta)$ at both ends. Reflect to obtain $B$. This surgery is equivariant under the dihedral group generated by the $2\pi/3$ rotation about $x$ and $J$. For specificity, the ray is transverse at both attachment points. In small end charts flatten the original boundary as a graph over the plane perpendicular to the ray, translating along the ray by its graph height minus the axial value. This leaves transverse distances unchanged. Join the plane to the cylinder by a scaled smooth quarter bend, with planar and cylindrical ends, and undo the flattening. One obtains such a bend by integrating a unit tangent whose turning angle increases smoothly from zero to $\pi/2$, constant near the two ends, and translating to set the final radius and initial height. The charts and all attachments for fixed small $\eta$ may vary smoothly in $s$. All changes from the disconnected bodies lie in an $O(\eta)$ neighborhood of the joining segments. Attachments are disjoint and away from the seam and the opposite material. In particular the new parts of the positive body lie strictly on the side where it was already the larger one, away from $\overline B$.

Before attachment each central body and the regular union are radial balls. Their positive and negative radial inequalities are strict away from the unique equatorial seam. The central chamber fibers as a nonempty radial interval over the open negative hemisphere. The attachments join balls along a tree on each side, by boundary disks, giving three-dimensional balls for the two materials and the regular union, and adding three connected lobes to the central chamber. In particular the complement of each closed material and that of the closed union are connected by separation for an embedded sphere. There is only one chamber on the negative side and no hidden common fluid. Positive asymmetric volume follows already from an interior ball in one lobe. These properties persist for all sufficiently small smooth changes below. Near the seam this uses the fixed transverse first jet and small $C^1$ graph changes, away from it disjoint compact pieces have positive clearance. Equivalently, the collar maps for both crossing graphs and ordinary smooth tubular charts away from the seam yield a small ambient diffeomorphism carrying all the regions.

As $\eta\downarrow0$, the exterior coefficients converge in each fixed $C^j$ to the disconnected values for $s$ in the selected interval. Here are details to handle the vanishing necks. Truncate on a common enclosing sphere and extend zero through the obstacles into the ball. The exact variational forms satisfy a common Gårding estimate on these zero-trace subspaces by O2 and the compact trace on the fixed ball. Any bounded sequence, with $s\to s_*$, has a weak $H^1$ limit vanishing in the limiting obstacles, and is strongly precompact in $L^2$ and in $L^2$ on the enclosing sphere. Tests smooth up to the enclosing sphere, vanishing near all limiting obstacles and joining segments, pass to the limit. These are dense among tests vanishing on the limiting obstacles. Indeed the Lipschitz walls give the usual zero-trace density away from the obstacles, while a segment can be cut out with a logarithmic cutoff in its distance between radii $\tau^2,\tau$. Its squared gradient integral is $O(1/|\log\tau|)$ by cylindrical integration and the two end caps. If the norms were unbounded, divide the solutions by their norms to obtain a homogeneous limiting solution, zero by uniqueness, contradicting the Gårding estimate. For the actual bounded sequence uniqueness then identifies the limit. In a fixed seam collar with unchanged graph, testing the homogeneous difference with a cutoff times its conjugate upgrades local $L^2$ convergence to local $H^1$ convergence. The edge estimates now apply. This subsequence proof gives uniformity in $s$ and ensures (O.5) for small positive $\eta$.

On the chamber the Dirichlet spectrum tends to the direct sum of the central chamber spectrum and three isolated ball spectra. Indeed compactly supported smooth approximations to finitely many limiting modes give the upper min-max bound, and bounded-energy normalized families extended by zero into a fixed ball have strongly convergent $L^2$ subsequences vanishing off the limiting components almost everywhere. Their limits belong to the zero-trace spaces by Lipschitz regularity. The lower bound follows by applying weak lower semicontinuity to linear combinations. The same argument with interior test functions identifies individual limits as eigenfunctions. These arguments also hold along $s\to s_*$.

The central chamber lies in a ball of radius $O(b)$, so its lowest eigenvalue is arbitrarily high for small $b$. The first single-ball eigenvalue is $\pi^2/s^2$, simple by positivity, with a fixed gap to the second on our small interval. Thus the first three chamber eigenvalues form the entire cluster near $1$. For small $\eta$ the projection of their span onto the three isolated ball ground states, in a common ambient $L^2$ space, is an isomorphism. Failure along a subsequence would produce a normalized limit in the three-dimensional ground space orthogonal to that space. The projection intertwines the dihedral action, so the cluster is the permutation representation. The positive simple first eigenfunction spans the invariant line because $Q$ is connected. Its orthogonal complement in the cluster carries the irreducible real plane representation, on which the symmetric chamber operator is scalar. Hence $\lambda_2=\lambda_3$ exactly. The two endpoint values of the common eigenvalue straddle $1$, by the uniform small-neck limit. Varying $s$ is continuous by the variational principle on smoothly deformed domains, so fix a positive $\eta$ and an interior $s$ giving $\lambda_2=\lambda_3=1$.

## O5. Maintaining the whole doublet by buried corrections

At the selected geometry the doublet splits into one even and one odd line under $J$, with real normalized eigenfunctions $\psi_+,\psi_-$. Under small $J$-equivariant changes of the full geometry each restricted eigenvalue stays simple and is differentiable in a Lipschitz pullback near the identity. Indeed the pulled-back Dirichlet and mass forms vary analytically in a $W^{1,\infty}$ neighborhood, the resolvent is obtained by inversion of the form pencil away from the spectrum, and integration on an isolating contour gives a differentiable one-dimensional eigenprojection in each parity space.

For a real $J$-even speed $h$ compactly supported on the open buried face, with positive direction outward from $Q$, differentiation gives
$$
        D\lambda_\pm[h]=-\int_I h\,(\partial_{\nu_Q}\psi_\pm)^2 .
                                                                    \tag{O.7}
$$
For example, the Eulerian derivative has boundary data $-h\partial_{\nu_Q}\psi_\pm$ and the differentiated equation has right side $D\lambda_\pm\,\psi_\pm$ for the operator $-\Delta-\lambda_\pm$. Testing against $\psi_\pm$ gives (O.7). The displacement is zero near the edge, so the nonzero derivative trace has a lifting in smooth boundary charts, and the remaining zero-trace test uses the weak equation. No edge normal trace is used in (O.7).

On any open buried patch the two squared derivatives are independent. Otherwise on some open subset one derivative is a constant real multiple of the other, or one vanishes identically. This follows by taking the ratio where a denominator is nonzero and using continuity. Zero Cauchy data there force the corresponding eigenfunction combination to vanish, by extension by zero and interior continuation. This contradicts independence. The squares are $J$-even, so two symmetrized test speeds give an invertible two-by-two derivative matrix. Fix those speeds in buried charts disjoint from the seam. The implicit function theorem gives small buried adjustments restoring *both* eigenvalues exactly to $1$ for small $J$-symmetric changes. The cluster gap to every other mode persists. Since the adjustments are supported strictly inside $B$, with their reflected copies strictly inside $A$, they do not change the outer field. All modifications below can be made in this one neighborhood. The clearance and spectral gaps are fixed before decreasing their sizes.

## O6. Moving the obstruction and removing rotation patches

First change $h_6$ by a small nonzero multiple of $\cos\theta$, supported in the seam collar by a smooth cutoff equal to one on both sides of $u=0$ near zero. This retains (O.5) and the spectral correction neighborhood. Then add
$$
              \lambda u^9\chi_0(u/\delta)
$$
to $H$, with a smooth even cutoff $\chi_0=1$ near zero, supported in $(-1,1)$. These are deformations of one smooth $A$-wall, reflected to get $B$, and thus also of the real exterior. Let $T^0,c^0$ be the actual values before this last deformation. Uniformly for $0\le\lambda\le1$ we have
$$
       T_{10}(\lambda,\delta)=T^0+2\lambda c^0+o_{C^0}(1),
       \qquad
       \partial_\lambda T_{10}(\lambda,\delta)=2c^0+o_{C^0}(1)
                      \quad(\delta\downarrow0).                    \tag{O.8}
$$

Indeed the graph displacement and its parameter derivative are $O(\delta^3)$ in $C_u^6 C_\theta^m$ for every fixed $m$. The pulled-back exterior solution and its parameter derivative differ from the base and zero by $O(\delta^3)$ in $H^1$ by O2. Apply the edge estimates to $c,d_6$ through the angular orders in the degree-ten formula. The only remaining direct term is $2\lambda c$ by the trace recursion. More generally, for any differentiable exterior change preserving the five-jet, the derivative of $T_{10}$ is the differential of that trace polynomial in $(h_6,\ldots,h_9,c,d_6)$ evaluated on the real graph changes and the two actual coefficient derivatives. The latter come from the differentiated pulled-back problem. In the fluid interior the Eulerian derivative of $Z$ is outgoing, has no varying incident term, and has Dirichlet data $-V\cdot\nabla Z$ on both open faces for displacement $V$, by differentiating the zero trace. This proves (O.8) without treating either free edge coefficient as independent of the shape.

Because $c^0$ is nowhere zero, either $\lambda=0$ or $\lambda=1$ gives a nonzero obstruction, with a positive margin at a chosen point. Fix such a choice and a small finite $\delta$. This argument detects a true exterior logarithm through the direct action of a wall jet together with a bound on its physical feedback. It does not assert that the original trial graph in the question has that logarithm.

To remove all rotational open patches without an analyticity assumption, use arbitrarily small $J$-symmetric smooth normal graphs on the positive outer arm $M\Sigma$ flat to infinite order at its boundary. Extend by zero to the rest of the $A$-wall and reflect to make $B$. The space of such scalar graphs on the closed face is a closed Fréchet subspace of smooth functions. On each member of a countable basis of open subpatches of the positive arm, chosen away from $y=0$ and with closures disjoint from their $J$-images, require that at some six points the rows
$$
                (\mathbf n,\ \mathbf X\times\mathbf n)
$$
span $\mathbb R^6$, where $\mathbf X$ and $\mathbf n$ are the perturbed positions and unit normals. This is an open dense requirement in a sufficiently small open neighborhood of zero in the graph space. Here are details of density. At any small starting graph and any such open patch, the collection of possible rows, varying the point and the graph one-jet by arbitrarily small amounts locally, spans the full space. Otherwise the affine field $v+\Omega\times \mathbf X$ of some nonzero pair would be orthogonal to an open set of normals at every such $\mathbf X$, since variations of the slope sweep an open set. The positions sweep a three-dimensional open set by varying the point and graph height. An affine field zero there is identically zero. Select six independent rows with distinct base points by openness. At those points the determinant is a nontrivial real analytic function of the six one-jets using the graph formula for normals. It can therefore be made nonzero by arbitrarily small changes of the six jets, implemented by fixed smooth bumps and their reflections. They can be as small as needed in any prescribed finite family of seminorms.

Baire's theorem gives graphs meeting every requirement. Any rotational open patch would admit a nonzero infinitesimal rotation tangent everywhere on one of these subpatches, impossible by the six rows. The same holds by reflection on the other outer arm. Work in an open neighborhood preserving the strict nonzero test, (O.5) and the spectral correction neighborhood. The first two follow by O2 and the edge estimate. Finish with the buried retuning of O5, which leaves the exterior unchanged. This proves Theorem O.


## O8. Removing chamber parity and making the actual pressure projection invertible

There is an independent obstruction at the $J$-symmetric example of Theorem O. The two real pressure components are even under $J$, while the doublet has just one even direction. Equality of the mirror far fields would yield two independent even real chamber modes, by restriction of the true solution and its symmetry. Thus that particular pair was already excluded by parity. The following refinement avoids that rank defect while retaining the *same* exterior and the nonzero logarithm.

**Refinement.** After arbitrarily small buried changes dropping the requirement $JA=A$, one can keep the full isolated doublet at one and arrange
$$
        \det P\ne0,\qquad
        P_{ij}=\int_\Sigma g_i\,\partial_{\nu_Q}\psi_j,\quad
        g_1=\Re q,\quad g_2=\Im q,                                \tag{O.11}
$$
for a real orthonormal basis of the doublet. This remains possible after sufficiently small general smooth outer changes, with the entire two-by-two symmetric cluster matrix restored by buried corrections. In particular the pressure test can exclude a mirror pair passing the complete cluster dimension and projection-rank checks. Mirror reflection alone then gives no half-turn assertion.

First, for an unrestricted small geometric change use the rank-two spectral projection to transport a real basis and orthonormalize in the changed mass form. The energy matrix minus the identity in this basis is a smooth function of the shape, and its differential at the tuned pair on compact buried speeds is
$$
        -\left(\int_I f p_i p_j\right)_{ij},\qquad
                       p_j=\partial_{\nu_Q}\psi_j|_I .
$$
Indeed differentiate energy minus mass on any fixed linear combination of the transported basis. Terms from the changing basis vectors with zero trace cancel at the common eigenvalue. On the support of the speed, the Eulerian derivative has trace $-f\partial_{\nu_Q}\psi$, giving twice the negative of the boundary energy term, while differentiating the domain contributes that term once positively. This proves the formula by polarization. On any open patch the three products $p_1^2,p_1p_2,p_2^2$ are independent. A relation would give a finite set of possible ratios on a patch where a denominator is nonzero, contradicting zero-Cauchy uniqueness there. Hence three compact buried controls give an isomorphism onto the symmetric matrices. The implicit function theorem restores the full matrix under all small deformations. Every compact speed annihilating the three products is tangent to an exact preserving curve with the correcting controls of order two. In the even subproblem use the two diagonal controls of O5.

We record two points on the buried surface at the tuned dihedral geometry of O4. On the central buried collar take a fixed circle at $u<0$ close to but separated from the seam. The odd mode $\psi_-$ is a first Dirichlet eigenfunction in the half chamber $Q\cap\{y>0\}$. Indeed the odd subspace is identified with that half-chamber problem by reflection, and the ground state of $Q$ is even. The half chamber is connected by the central radial intervals, the positive-$y$ lobe and the cut half of the in-plane lobe with their tubes. The negative-$y$ lobe and its tube stay on the opposite side. Thus $\psi_-$ has one sign there, and $p_-$ is nonzero by the boundary point lemma on the open semicircle. Its rotational image under the dihedral group enjoys the corresponding nonvanishing off its own mirror plane. At $\theta=0,\pi$ on the buried circle one has $p_-=0$ but the rotated odd derivative is nonzero. Since the rotation acts in the doublet, $p_+$ is nonzero there. Also
$$
           \sum_{\ell=0}^2 p_+(\theta+2\pi\ell/3)=0
$$
on this circle by the absence of an invariant vector of the cyclic action on the doublet. Thus $p_+$ takes both signs, and by evenness it has opposite signs at two interior points of the upper semicircle. Between them $p_-$ is bounded away from zero.

These strict tests persist through the sufficiently small changes of O5–O6. The positive-arm, edge and retuning changes can be supported away from this buried circle. For retuning choose controls in another patch. The modes converge in the energy space under small $C^1$ deformations by their spectral projections, and in $C^1$ on a neighborhood of the test circle by local smooth boundary estimates since the wall there is unchanged. Hence we retain points where $p_-=0$, $p_+\ne0$ by parity and points where $p_+=0$, $p_-\ne0$ by the intermediate value theorem. This argument requires no axial symmetry after the perturbations.

Here and below the face pairings also have the weak meaning given by lifting Dirichlet data. They agree with the displayed integrals. Indeed the chamber Dirichlet eigenfunctions have local $H^2$ regularity up to the edge. One direct verification uses the flattened right angle, tangential difference quotients in the seam variable as in the exterior expansion, and the transverse Dirichlet estimate in a quadrant. With a transverse cutoff the flat estimate follows by odd reflection across both axes. The leading transverse coefficient error is arbitrarily small in a sufficiently small collar. For a weak solution one can justify absorption by adding a large positive constant to the negative transverse Laplacian and inverting on the quadrant at each fixed seam angle. The inverse maps $L^2$ into $H^2\cap H^1_0$ with a uniform Hessian estimate by the reflected Fourier multiplier and with gradient bound $O(\lambda^{-1/2})$ at shift $\lambda$. The transverse coefficient perturbation, cut off outside the collar, is then a contraction in the shifted equation. Derivatives of coefficients are bounded and all mixed and tangential terms are in $L^2$ by the difference quotient estimates. Weak uniqueness for the shifted transverse operator identifies the constructed strong solution. The same estimate on a fixed collar gives continuity for smooth parameter changes. The $g_i$ vanish linearly at the seam with bounded first derivatives by the exterior expansion, so their zero extensions onto $I$ belong to the Dirichlet trace space.

Suppose a nonzero combination $h$ of the $g_i$ annihilates the whole doublet in (O.11). By the Dirichlet Fredholm alternative there exists a real $Y$ satisfying
$$
      (\Delta+1)Y=0,\qquad Y|_I=0,\qquad Y|_\Sigma=h .
$$
Indeed lift these data and test the resulting zero-trace forcing against the doublet. Its compatibility conditions are precisely the two pairings with $h$. One may choose $Y$ even in the even geometry. For a normalized doublet vector $\psi$ transported along a preserving curve of buried speed $f$, the derivative of the corresponding pairing is
$$
             \frac{d}{d\tau}\bigg|_0
               \int_\Sigma h\,\partial_{\nu_Q}\psi(\tau)
              =-\int_I f\,p_\psi\,p_Y,\qquad
                  p_Y=\partial_{\nu_Q}Y|_I .                      \tag{O.12}
$$
The Eulerian derivative solves the homogeneous equation, has trace $-f p_\psi$ on $I$ and zero on $\Sigma$. Apply Green's identity with $Y$. One can differentiate the pairing by a lifting supported away from the compact control supports, hence the formula needs no variation of an edge normal trace. Adding a doublet vector to $Y$ has no effect along a preserving speed.

If the even column of $P$ vanishes, use $h=g_1$ and $\psi=\psi_+$, keeping $J$ for this step. Both columns then vanish by parity, and $h$ is nonzero by (O.5). If every even preserving speed gave zero in (O.12), the linear functional on even speeds would factor through the two diagonal constraints. All products in this relation are even, so
$$
                        p_+p_Y=A p_+^2+B p_-^2
$$
pointwise on the open buried wall. At a zero of $p_+$ with $p_-\ne0$ we get $B=0$. Consequently $Y-A\psi_+$ has zero Cauchy data on an open patch and vanishes in $Q$, contradicting $h\ne0$. Thus an arbitrarily small preserving even change gives a nonzero even column. The point on the mirror plane with $p_-=0$, $p_+\ne0$ persists by parity and smooth dependence near that point.

The odd column still vanishes. Take $h$ from the nontrivial left kernel and now let $\psi=\psi_-$, admitting all compact buried speeds preserving the full symmetric matrix to first order. The same argument would give
$$
                  p_-p_Y=A p_+^2+B p_+p_-+D p_-^2
$$
if the derivative vanished for all these speeds. The point with $p_-=0$, $p_+\ne0$ forces $A=0$. On a patch with $p_-\ne0$ this gives the Cauchy data of $B\psi_++D\psi_-$ for $Y$, again impossible. Some actual preserving curve therefore has nonzero derivative of the odd column against the left kernel. At the rank-one matrix with nonzero even column this is a nonzero determinant derivative up to a fixed nonzero scalar. Taking a sufficiently small nonzero step proves (O.11). Independence of the real data used in this argument follows from (O.5).

Small further general smooth changes preserve the open determinant condition after full retuning by continuity of the cluster and pressure. One may also see continuity of (O.11) under $C^1$ pullback convergence of the chamber if the zero-extended pressures converge in the pulled-back $H^{1/2}$ trace norm. Use a fixed bounded trace lifting and the weak eigenfunction identity to evaluate the pairing. This completes the refinement. In particular (O.11) precludes exclusion solely by a rank argument, while the degree-ten test still excludes the entire fixed-envelope family.


# Effect of an exterior annulus on the physical free coefficients

## P1. Statement

We retain the model, $W$, $H$, $c=c_2$ and the reflected, five-jet-fixed edge of Theorem O and the expansion theorem E. Put
$$
 L_0=1+b^{-2}(\partial_\theta^2+1/4),\qquad m=6,10,14,\ldots,\qquad
 \sigma=\sin(m\pi/4).
$$
The letter $m$ here is the degree of a free exterior amplitude. Thus $m+4$ is the order at which that amplitude participates in the next obstruction. Use the log-degree-zero center normalization of Theorem E even in the presence of earlier logarithms. All coefficients come from the outgoing solution with the prescribed incident wave.

Choose a real bump $\chi\in C^\infty_c(1,2)$ such that
$$
                   \int s^{-m}\chi(s)\,ds=0,\qquad
                   \int s^{2-m}\chi(s)\,ds=1.                    \tag{P.1}
$$
Two bumps in disjoint subintervals suffice by the strict increase of $s^2$. For a real smooth periodic $D(\theta)$ change the positive arm and its mirror by changing the positive argument part of $H$ to
$$
          H_\lambda(u,\theta)=H(u,\theta)+\lambda F_\delta(u,\theta),
       \qquad F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta).
                                                                    \tag{P.2}
$$
The buried arm is unchanged. For each fixed $\delta$ this motion is flat at the seam.

**Lemma P.** For $\delta\downarrow0$ and $\lambda$ in any fixed bounded interval, the lower free coefficients $c_l$, $l<m$, change by $o(1)$, and
$$
 \begin{split}
 c_m[H_\lambda]-c_m[H]
    &=\lambda\,{\cal D}_m(c,D)
       +{\bf1}_{m=6}\lambda^2 \kappa\,cD^2+o(1),\\
 {\cal D}_m(c,D)&=-\frac{8\sigma}{\pi}
        \left\{\frac{L_0(cD)}{4(m-1)}-\frac{D L_0 c}{12}\right\}.
 \end{split}                                                        \tag{P.3}
$$
Here $\kappa$ is real. Remainders are small in every fixed $C^j(S^1)$ and after one $\lambda$ derivative. The assertion also holds for a baseline varying with $\lambda,\delta$ in fixed smooth charts and tending to a fixed smooth baseline in every required finite norm, including its first two parameter derivatives. In this version the coefficients on the right are evaluated at the varying baseline and a derivative differentiates both the baseline and the annular motion. Only finitely many chart and parameter derivative bounds are needed for any given output norm.

The quadratic term is relevant at $m=6$ but makes no contribution to the projection by $\Im(\bar c\,\cdot)$. In particular
$$
 \Im(\bar c\,{\cal D}_m(c,D))
   =-\frac{4\sigma}{\pi(m-1)b^2}
        \bigg(\omega D'-\frac{m-4}{6}\omega'D\bigg),
                \qquad \omega=\Im(\bar c c').                      \tag{P.4}
$$
This identifies a transport coefficient different from that of a direct jet in the order $m+4$ trace.

## P2. Bounds for localized perturbations

First hold the baseline fixed. In its flattened collar coordinates $(U,A,\theta)$ of E, namely $u=U+H(A,\theta), a=A+H(U,\theta)$, implement (P.2) by
$$
        (u,a)\longmapsto
       \big(u+\lambda F_\delta(A,\theta)\beta(U/\delta),
             a+\lambda F_\delta(U,\theta)\beta(A/\delta)\big),
$$
where $\beta=1$ near zero, supported in $[0,1/2)$ on the nonnegative axis. The angular variable is unchanged. Denote the displacement per unit parameter by $V$. Its support lies at $c_0\delta<r<C_0\delta$ for fixed constants $0<c_0<C_0$ and $r^2=u^2+a^2$. The first derivatives are $O(\delta^{m-4})$, also with any fixed number of $\theta$ derivatives in these charts. The scaled derivatives $\delta\partial_U,\delta\partial_A$ preserve all these bounds. Use the weighted equation (E1) in this collar. One can realize it in the global weak problem by conjugating with the factor $\sqrt{\rho/b}$ near the seam, continued as a smooth positive multiplier equal to one away from the seam and near the enclosing sphere. The change in the weak problem is entirely local.

Pull the perturbed field back by this displacement. For a complex perturbation parameter $z$ in $|z|\le \epsilon\delta^{4-m}$, $\epsilon$ sufficiently small, the pulled-back operator is an analytic small perturbation of the baseline by the Jacobian formulas. For real parameters it is the exact exterior equation. As in O2, the truncated outgoing inverse is uniformly bounded and the incident datum on the enclosing sphere does not change. The unperturbed field and all its tangential derivatives have $H^1$ norm $O(\delta^2)$ on the perturbation shell by the leading degree in E. It follows that the difference of the pulled-back fields has $H^1$ norm $O(\delta^2)$ throughout the truncated domain on this parameter disk. The same holds after any fixed number of angular derivatives in a smaller fixed collar. In fact the right side of the difference equation is the changed form acting on the old field, supported on the shell, with angular derivatives bounded by $C_j\delta^2$ as divergence-form data. Apply angular difference quotients in the baseline chart as in (E10). The coefficient commutators are bounded uniformly in $\delta$ since only angular derivatives of first derivatives of the displacement occur, and the localized energy estimate closes by induction.

Let $Y_j^{\rm mat}$ be the coefficient of $z^j$ for $j\ge1$, with no extra factorial. Cauchy's estimates give
$$
        \|Y_j^{\rm mat}\|_{H^1}\le C(C'\delta^{m-4})^j\delta^2       \tag{P.5}
$$
and the corresponding estimates with finitely many angular derivatives in the collar. The same estimates hold in every fixed scaled $C^k$ on enlarged shells containing the motion and bounded away from the edge in scaled variables. To see this, on such shells scale both transverse variables by $\delta$ and retain $\theta$. Transverse gradient energy is invariant and the transverse $L^2$ bound follows from angular-section Poincaré in the wedge using the zero wall traces. The equation there has uniformly elliptic transverse principal part with bounded scaled derivatives. Tangential and mixed terms can be moved to the right as in (E11) using the already obtained angular bounds. The coefficients are uniformly smooth in the scaled variables, even on the parameter disk after taking $\epsilon$ small. The source for the pulled-back difference has the same scaled smooth bounds of order $\delta^2$ by E. The strip estimates of (E11), differentiation along the sides and solution for the normal second derivative give the stated bounds on smaller shells. The estimates are uniform up to their smooth faces. Cauchy's formula applies first in the energy topology and yields the stronger bounds by the local estimates or weak integration of the uniformly bounded derivatives.

The Eulerian first and second coefficients $Y_1,Y_2$ equal the material ones off the support and satisfy
$$
 \begin{split}
    Y_1&=Y_1^{\rm mat}-V\cdot\nabla W,\\
    Y_2&=Y_2^{\rm mat}-V\cdot\nabla Y_1-\tfrac12 V^{\mathsf T}\nabla^2 W V .
 \end{split}
$$
All derivatives here are in $(u,a)$ at fixed $\theta$. Thus (P.5) and the scaled shell bounds persist for $Y_1,Y_2$, by the scaled bounds on the original field. Each solves (E1) on the baseline domain in the collar. Differentiating the exact Dirichlet trace gives on the positive face
$$
 Y_1=-F_\delta W_a,\qquad
 Y_2=-F_\delta (Y_1)_a-\tfrac12 F_\delta^2 W_{aa},                   \tag{P.6}
$$
and the reflected formulas hold on the other face. In particular the coefficients of these Eulerian fields at the seam are identical to those of the material derivatives there. The equalities use deformation by the straight graph displacement (P.2), with no alteration of the incident field.

We record a direct consequence of the strip proof for extracting coefficients close to the edge. Suppose an even field $Y$ solves (E1) on $r<c_0\delta$, has zero wall traces there, and the energies of the requisite flattened angular derivatives are bounded in norm by $E_0$. For $l\le m$ the extracted free amplitudes satisfy
$$
             \|c_l[Y]\|_{C^k}\le C_k\delta^{-l}
                         (1+|\log\delta|)^N E_0                    \tag{P.7}
$$
for a finite $N$ depending on the extraction order. Indeed rescale $r=\delta R$. The rescaled graph $H(\delta s,\theta)/\delta$ is uniformly smooth in the required finite norms. The scaled equation has angular and potential operator $\delta^2 L(\delta T)$ where $T=t/\delta$. No inverse power of its angular coefficient is needed. The input to (E11) is provided directly by the assumed tangential energy, and the strip equation and all subsequent estimates in E use only transverse ellipticity and upper bounds for the other coefficients. The transformed scaled $L^2$ bound in the inner collar follows from the zero-trace Poincaré inequality in angular sections as above. Thus all scaled log coefficients through degree $m$ are bounded by $C_k E_0$. Undoing $\log r=\log\delta+\log R$ gives (P.7).

Apply (P.7) to (P.5), or to the Taylor remainder by summing the energy estimates on $|z|$ bounded. For $l\le m-4$ all changes are $O(\delta^2(1+|\log\delta|)^N)$. At $l=m$, terms from order two on are $O(\delta^{m-6}(1+|\log\delta|)^N)$ and from order three on $O(\delta^{2m-10}(1+|\log\delta|)^N)$. These estimates allow one derivative on bounded parameter intervals. It remains to calculate the linear term at all $m$ and the quadratic term at $m=6$.

## P3. A local singular test with an integrable residual

For any smooth periodic test $\psi(\theta)$ construct a local even function $K$ with zero face traces, supported in the collar, starting as
$$
 K=r^{-m}\psi\cos(m\varphi)+
 r^{2-m}\left(\frac{L_0\psi}{4(m-1)}\cos(m\varphi)
              -m h_3\psi\cos((m-2)\varphi)\right)
           +O_{\rm ann}(r^{3-m}(1+|\log r|)^N).                    \tag{P.8}
$$
Here $\varphi=\arg(t+ix)$ and $h_3=1/(4b^2)$. The residual $(\Delta_{t,x}+L(t))K$ is in $L^2$ in the collar. To construct $K$, use the angular recurrence (E13) from degree $-m$ through degree $2$. There is no degree $1-m$ correction since the faces have no quadratic wall term and the first lower-order operator is of relative degree two. The particular coefficient at $2-m$ follows from $(2-m)^2-m^2=-4(m-1)$. The leading wall error at that order is $\sigma m h_3\psi$ and $\cos((m-2)\pi/4)=\sigma$, giving the other term in (P.8). At higher orders the same polynomial-in-log recurrence works at negative resonant degrees by invertibility of $2l+\partial_{\log r}$ on polynomials for $l\ne0$. Degree zero has no Dirichlet angular kernel. Choose any fixed zero convention for free terms. Subtract the remaining equal traces on the two actual faces as a function of $(r,\theta)$ constant in $\varphi$. These traces are $O_{\rm ann}(r^3(1+|\log r|)^N)$ since the two faces can be parametrized by $r$. A smooth radial cutoff then gives the claimed test. Its residual is $O_{\rm ann}(r(1+|\log r|)^N)$ near zero. All these constructions are linear combinations of finitely many $\theta$ derivatives of $\psi$ with smooth coefficients away from the edge and the indicated bounds after fixed angular differentiations of the coefficients.

For $Y=Y_1,Y_2$ apply Green's identity on a collar cut at $r=\epsilon$, with volume $du\,da\,d\theta$ in (E1) and bilinear pairings. The conormal on the positive arm times the coordinate measure is $(H_u\partial_u-\partial_a+\rho^{-2}H_\theta\partial_\theta)\,du\,d\theta$. Since $K$ vanishes there, its conormal is $-(1+H_u^2+\rho^{-2}H_\theta^2)K_a$ in this measure. The two arms contribute equally. At the inner cylinder the constant term involving $c_m[Y]$ in the integral of $K\partial_\nu Y-Y\partial_\nu K$ is
$$
 -2m\int_{-\pi/4}^{\pi/4}\cos^2(m\varphi)\,d\varphi
             \int \psi c_m[Y]\,d\theta
                   =-\frac{m\pi}{2}\int\psi c_m[Y]\,d\theta .
$$
All other constant terms are finite differential pairings with free coefficients of strictly lower degrees. Indeed insert E through order $m$ and (P.8) with its finite continuation, expanding the angular endpoints at $r=\epsilon$. The only occurrence of $c_m[Y]$ uses the leading term of $K$ and the constant endpoints. Powers below zero or logarithms at exponent zero cancel in the integrated identity since the remaining integrals have limits. The contribution of all other constant terms tends to zero with $\delta$ by (P.7). The bulk residual paired with $Y$ tends to zero by (P.5). Therefore
$$
 \int\psi c_m[Y]\,d\theta=
        \frac4{m\pi}\int Y(u,H,\theta)K_a(u,H,\theta)
                     (1+H_u^2+\rho^{-2}H_\theta^2)\,du\,d\theta+o(1).
                                                                    \tag{P.9}
$$
Here the error is small in any fixed $C^j$ as a function paired against $\psi$. For the finite lower terms integrate derivatives of $\psi$ by parts on the circle and use (P.7) at higher angular orders. For the bulk residual first pull the integration back to the fixed quadrant, transfer the finite angular derivatives of $\psi$ there and use Cauchy–Schwarz, (P.5) and angular Sobolev embedding. This gives the bound directly in the indicated strong norms.

On the true positive wall,
$$
 \begin{split}
 K_a&=m\sigma u^{-m-1}
        \left(\psi+\frac{u^2L_0\psi}{4(m-1)}
              +O(u^3(1+|\log u|)^N)\right),\\
 W_a&=2cu-\tfrac16 u^3 L_0 c+O(u^4),\qquad W_{aa}=O(u^2).
 \end{split}                                                        \tag{P.10}
$$
Indeed the angular derivative of the last cosine in (P.8) vanishes on the straight face, and evaluation of the leading derivative at $a=H=O(u^3)$ instead of zero gives only relative order four because the leading harmonic is odd across the straight face. For $W$ the degree-three term vanishes and degree four is
$$
       -\tfrac1{12} L_0 c\,r^4\cos(2\varphi)+2c h_3 r^4\cos(4\varphi).
$$
The second term has zero normal derivative at the straight face. These formulas prove (P.10).

Substitute $Y_1$ from (P.6) into (P.9), noting the metric factor is $1+O(u^4)$. The order $\delta^{-2}$ term vanishes by the first moment in (P.1), there is no order $\delta^{-1}$, and the next term is
$$
    -\frac{8\sigma}{\pi}\int D\left(
                     \frac{c L_0\psi}{4(m-1)}
                    -\frac{\psi L_0 c}{12}\right)d\theta .
$$
Moving $L_0$ onto $cD$ gives the first linearly varying term of (P.3). The shell remainder in (P.10) contributes $O(\delta(1+|\log\delta|)^N)$ with any prescribed number of angular derivatives after the same integrations by parts.

## P4. The real quadratic correction

Let $m=6$. On compact meridian annuli in scaled variables $s=u/\delta,\ v=a/\delta$ the functions $\delta^{-4}Y_1$ converge, up to the moving sides and with every fixed number of derivatives in scaled charts, to
$$
                        c(\theta)D(\theta)\,{\cal U}(s,v) .
$$
The real function $\mathcal U$ is harmonic on the positive quadrant, has finite transverse Dirichlet energy, and traces $-2s\chi(s)$ and its reflection. In fact the estimates of P2 give local smooth compactness on the annuli containing the displacement. On any other fixed scaled annulus the same estimates follow from (P.5) and the scaled transverse equation on a larger annulus with zero traces, or with traces given by (P.6) using a smooth lifting. The transverse $L^2$ bound on annuli with nonzero trace follows by subtracting the displayed displacement term $V\cdot\nabla W$ from the zero-trace material coefficient. The coefficients of the meridian equation tend to those of the flat Laplacian, with the other terms suppressed by $\delta^2$. The boundary limit follows from (P.6) and (P.10). The total transverse gradient energy in the limit is finite by (P.5) and scaling, also at each $\theta$ by the angular estimates.

For existence of the finite-energy profile, lift the indicated compact traces in an annulus and solve for the zero-trace correction on the infinite strip in $\log\sqrt{s^2+v^2}$ and the polar angle. Dirichlet energy is invariant under these coordinates and angular Poincaré gives coercivity. Uniqueness of a finite-energy solution follows by the same argument for the difference, which lies in $H^1$ on the strip by Poincaré. This proves convergence of the entire scaled family. In particular on the moving positive wall
$$
      \delta^{-3}(Y_1)_a(\delta s,H(\delta s,\theta),\theta)
            =cD\,{\cal U}_v(s,0)+o(1)
$$
on the support of $\chi$. In (P.6) the $W_{aa}$ term is $O(\delta^8)$. Thus (P.9) for $Y_2$ gives precisely the additional term in (P.3) with
$$
             \kappa=-\frac{4\sigma}{\pi}
                         \int s^{-7}\chi(s){\cal U}_v(s,0)\,ds
                    \in\mathbb R.                                 \tag{P.11}
$$

Finally consider varying baselines as in P1. Label the baseline parameter separately by $\tau$ while taking the Taylor expansion in the annular amplitude $z$. Throughout P2–P4 the estimates at the indicated sizes, before passing to limits, hold also with up to two derivatives in $\tau$ in fixed flattened coordinates. For precision, the unperturbed family and its derivatives are bounded in energy by differentiating the truncated inverse in fixed charts. Estimates in E for the coefficients and scaled strip remainders can be differentiated with respect to smooth charts. One way to see the bounds is to extend the baseline graph in a small complex ball of the required finite mixed norm, use the accretive strip estimates and analytic substitutions in the proof of E, and apply Cauchy's estimates. The same reasoning applies to (P.7) using the rescaled collar. The small size on the perturbation shell persists for the unperturbed fields and their derivatives by the degree-two start in E. For (P.5) pull back simultaneously by the baseline chart and the shell motion above. Even on its complex amplitude disk, the changed form, minus the baseline form, and its baseline derivatives have bounded coefficients supported on a fixed scaled shell, since the motion was defined in the baseline coordinates. Differentiating the inverse difference equation therefore retains the $O(\delta^2)$ energy bound. With the angular difference quotients and scaled shell estimates already proved, this gives the same bounds for derivatives through order two in $\tau$. Equivalently all the bounds through (P.7) before taking real angular projections hold on a small complex baseline neighborhood. The shell cutoffs are functions of the fixed chart variables, and the chosen baseline inverse stays invertible there.

The Green identity (P.9) is only needed on real baselines. Its lower and bulk terms and (P.10) have the same derivative bounds by the explicit finite constructions and integration in the baseline charts. The sole compactness limit in P4 holds in $C^1$ of the real baseline parameter by the two-derivative bounds and uniqueness of the limiting profile. For example every subsequence admits a further subsequence converging on compact scaled annuli with one parameter derivative by the uniform estimates and Arzelà–Ascoli. Its values are fixed by the preceding uniqueness argument, hence so is its derivative. Take $\tau=\lambda$ in the real family after evaluating the Taylor expansion at $z=\lambda$. This proves the varying-baseline statement. Formula (P.4) follows from $\Im(\overline c\, c'')=\omega'$.



## D4. The two-ball background and reference center

Let $r_*$ be the unique root of $\sin r-r\cos r=0$ in $(\pi,3\pi/2)$. The Dirichlet ball of radius $r_*$ at frequency one has exactly one lower eigenvalue, then the degree-one angular triplet at one and a strict gap above it. Indeed the radial sector has eigenvalues $j^2\pi^2/r_*^2$, $j\ge1$. The degree-one regular radial function at frequency one is $(\sin r-r\cos r)/r^2$, positive before its first root $r_*$ by the derivative $r\sin r$ of its numerator. The higher angular sectors have strictly larger first eigenvalues by the positive increase of the angular potential $l(l+1)/r^2$ in the radial Rayleigh quotient. Each function in the triplet extends to an entire Helmholtz solution decaying at spatial infinity, for example by differentiating the translated regular radial solution $\sin r/r$.

Use the central construction O2. Instead of the three attachments of O3, take one ball centered at $(R,0,0)$ and its reflected partner at $(-R,0,0)$, initially of radius $r_*$. The background now consists of these two balls alone. Its jets $C+D_z z$ at zero have $\Im(\overline C D_z)\ne0$ for a choice $12<R<14$. Indeed the analytic translation argument in O3 applies on $R>10$ and the same limiting value at infinity is one. The two reflections $M,J$ still hold for this background. Thus O2 and the return estimate of O3 give (O.4)–(O.6) for this new construction, with the corresponding constants of the two-ball problem, at sufficiently small fixed $b$. Also choose $b$ small enough that the entire negative half of the central union has first Dirichlet eigenvalue greater than $2$, by containment in a ball of radius $O(b)$. All inequalities can be retained with strict room.


## R2. Shape derivative at the ball

At the ball of radius $r_*$ itself the unit-level triplet has an orthonormal basis with normal derivatives $a n_i$ for the three coordinate functions of the unit normal and a common real $a\ne0$. This follows from the regular radial degree-one solutions and the simple zero of the radial factor. The first splitting matrix at this ball for a real outward normal displacement $v(n)$, by the energy-minus-mass differentiation of O8, is
$$
             -r_*^2 a^2\left(\int_{S^2} v(n)n_i n_j\,dS\right)_{ij}.
$$
Only this formula at the undeformed ball is used in F2. The ball here has radius exactly $r_*$ before the separate connections and tunings in F2.

## R4. Uniform retuning argument for varying Dirichlet domains
We give the argument with a limiting interior domain $B_*$ and a doublet. Here the degenerating parts outside that domain are assumed to have volume tending to zero. In F2 below the central part instead has a fixed positive volume for each fixed $b$, so one uses the separated direct sum and the independent energy gap of that part as in O4, and the triplet replaces the doublet. The frame proof applies with the corresponding dimension and the indicated parity restriction on the matrix entries.

First omit the restoring deformations. Each fixed-index Dirichlet eigenvalue of $Q_\tau$ tends to the corresponding one of $B_*$. To verify the upper bound, use compactly supported approximations to the limiting eigenfunctions inside $B_*$. For the lower bound use bounded-energy zero extensions into $D$ and strong $L^2$ compactness. A weak limit vanishes almost everywhere outside $B_*$ since the layer and tube have volume tending to zero and the interior domain tends to $B_*$ off its boundary. Thus the limit belongs to $H^1_0(B_*)$, and the min-max lower bound follows. Interior tests give the actual limiting eigenvalue equations. Along subsequences, normalized eigenfunctions converge strongly also in the extended $H^1_0(D)$ norm since the gradient norms converge to those of the limits.

Choose three fixed smooth compactly supported deformations on a patch of the interior piece disjoint from the pole and the equator as in R2. They are given by a common small ambient diffeomorphism depending analytically on three real parameters near zero, with initial speeds the chosen independent speeds. Place a fixed small contour around one excluding every other limiting eigenvalue. For small $\tau$ the enclosed cluster has dimension two with a uniform gap to the other spectrum. We justify the uniform matrix correction at this possibly split starting cluster.

Use the energy norm on $H_0^1(Q_\tau)$, uniformly controlling the mass norm by inclusion in $D$. On the contour the inverse of the energy-minus-spectral-parameter-times-mass pencil is uniformly bounded from the dual to the energy space. Indeed expansion in the Dirichlet basis gives the bound by $\sup_j\lambda_j(Q_\tau)/|\lambda_j(Q_\tau)-z|$ there. The pullback variation of the two forms is uniformly small for small parameters, with uniformly bounded derivatives through order two, by the common diffeomorphism. Thus the contour inverse and the spectral projection obtained by integrating it against the mass operator have uniform bounds through two derivatives. Start with frames in the unperturbed clusters converging to an orthonormal basis of the limiting doublet. One may obtain these by projecting the two limiting basis functions in ambient $L^2(D)$ onto the extended cluster, then orthonormalizing. Convergence and conditioning follow from the preceding compactness for every orthonormal pair of modes. The resulting frames converge strongly in energy by the same argument. Project the frames into the transported cluster, and mass-orthonormalize by the positive inverse square root of their two-by-two Gram matrix. These operations have uniform derivative bounds in a common parameter neighborhood.

Let $M_\tau$ be the energy matrix minus identity in these frames. It tends to zero at the parameter origin. Its differential there converges to the three-control matrix of O8 on $B_*$. Indeed differentiating the two forms on the fixed initial frames passes to the limit by energy convergence. Terms from varying frames are paired with energy minus mass on a cluster whose two eigenvalues tend to one. They are bounded by a constant times the maximum distance of those eigenvalues to one since the frame derivatives are bounded. Hence they tend to zero. On the limiting domain the differential is exactly the negative matrix of integrated normal derivative products from O8, invertible by the choice of speeds. The uniform second derivative bound now gives a zero of $M_\tau$ at parameters tending to zero. Explicitly, subtract from the parameters the residual multiplied by the inverse derivative at the origin. On a sufficiently small fixed ball this is a contraction with factor below $1/2$ for all small $\tau$ and with center drift tending to zero. This fixes the entire cluster at one, with the strict neighboring gaps preserved.



# A prototype for the actual two-phase rim equation

## F1. Variables and the target

This and the following rim chapters have a different target from the logarithm test. Here the leading amplitudes on **both** sides of $\Sigma$ are those of the actual problems on the very same finite geometry. The outer problem uses the prescribed pure wave, and the interior one uses the genuine Dirichlet modes at one. We seek equality as functions on the entire edge, with no prespecified angular band. The coordinate conventions and signs below apply only to the rim chapters.

Use the one-seam geometry with $\rho=(y^2+z^2)^{1/2}$ and $z+iy=\rho e^{i\theta}$. In a central neighborhood of size $b$, scale all lengths by $1/b$. Write
$$
 X=x/b,\quad R_c=\rho/b,\quad T=R_c-1,\quad
           u=(T+X)/\sqrt2,\qquad a=(T-X)/\sqrt2 .
$$
The scaled wall is $a=h(u,\theta)$ with fluid $a>h$. The unscaled wall is $H(s,\theta)=b h(s/b,\theta)$. The five-jet of $H$ is fixed as in O1, so
$$
                  h(u,\theta)=u^3/4-\sqrt2\,u^4/192
                                  +b^2u^5/120+O(u^6).
$$
All geometries in these chapters are $J$-symmetric, so the chosen data are even in $\theta$. Use the real and imaginary parts of $Z$ as a real column. An invertible real matrix $T_b$ on this column will provide well-conditioned local coordinates for the two phases. In formulas identifying a real pair with a complex number, multiplication by $i$ is the real quarter turn of the pair. The change $T_b$ is used only for comparison. We do not change the incoming wave in the physical problem.

For the exterior let $(p,q)=(u,a)$ and $W_E=\sqrt{R_c}\,T_b(\Re Z,\Im Z)^{\mathsf T}$. For the chamber let $(p,q)=(-u,a)$ and $W_Q=\sqrt{R_c}\,(\Psi_0,\Psi_1)^{\mathsf T}$ with a chosen pair of real Dirichlet modes. The equations near the edge have the form
$$
 \left(\Delta_{p,q}+b^2+(1+T)^{-2}(\partial_\theta^2+1/4)\right)W=0,
 \qquad T=(q\pm p)/\sqrt2,                                      \tag{F.1}
$$
with plus for the exterior, minus for the chamber. Both cut out right angles between smooth walls, with zero value on them. Write their leading terms as $2c_E pq$ and $2c_Q pq$, respectively. The desired equation here is
$$
                             c_E=c_Q .                           \tag{F.2}
$$
The physical chamber pair for comparison in the original real coordinates is $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$. The minus sign compensates for $p=-u$ in the chamber. Thus (F.2) equates the two leading conormals in the **same** direction through $\Sigma$, in both original quadratures.

We shall use the following local consequences of the edge proof E. They also hold without transverse interchange symmetry. In the chamber use the flattened quadrant with the separate graphs of the two walls. The coefficient and tangential estimates (E9)–(E11) are unchanged with separate graphs. In (E12) use all the angular Dirichlet frequencies $2,4,6,\ldots$ on an interval of width $\pi/2$. Unequal face traces are lifted by linear interpolation in the angular variable instead of a constant lift. The polynomial-in-log inversion (E13) works at each of those frequencies by the same scalar inversion on its simple kernel. No symmetry across the bisector is used in these replacements. In particular the coefficients through degree four, their fixed angular derivatives and the finite remainder estimates are bounded by the local $H^1$ norm on a larger scaled tube for bounded graph norms. Analytic dependence on pulled-back forms follows exactly as in E. The degree-four calculation is given explicitly in the next chapter.

Throughout take a sufficiently high **fixed finite** collar norm, denoted by $\mathcal X$. It is the $C^K$ norm in $(u,\theta)$ including mixed derivatives of total order at most $K$, on even-in-$\theta$ perturbations $H_1$ compactly confined to a fixed smaller collar and with zero jets at $u=0$ through order $K$. All actual steps will use smooth perturbations flat at zero. One can take $K$ larger than all the finitely many derivative orders used for E through degree four, and for the local singular test below through degree two with ten angular derivatives of its coefficients. No increasing sequence of these norms is needed for the angular tail argument. We use nested fixed scaled collars, always well away from the axial neck. The exact quadrant pullback adding the two graph displacements in the two transverse coordinates, with cutoffs away from the corner as in O2, is a bounded extension into ambient charts. All pullbacks can be chosen equivariant under simultaneous rotations of the angular variable, geometry and data.

## F2. A small central receiver and one nearly spherical end

Use the rotational central pair of O2 and attach a single ball at $(R,0,0)$ along the $x$-axis by a straight thin round tube, with the reflected negative ball and tube as in D4. For now the radius of the spherical end is $r_*$ of D4 and the tube radius is $\eta$ in physical units. The positive-side attachment is on $A$ and the negative one on $B$. The chamber consists of the central crescent, the negative tube and the negative ball. In the $1/b$ scaling the central part has fixed shape up to the analytic $b^2$ dependence, with a connected meridian and a nonempty negative-axis segment inside it. The central radial functions are $\exp L_b(v)$ and $\exp L_b(-v)$ with strict ordering on the open hemisphere. These facts give the connected meridian and an axial segment between the two negative poles. The tube joins at the further pole of this segment. The end flares may use fixed scaled profiles as in O4 in $O(\eta)$ neighborhoods of the attachment points, smooth and rotational. In particular the straight tube length is $L_b^*+O(\eta)$ where $L_b^*>0$ is the distance along the axis between the unconnected pole points.

At fixed small $b$, let $\eta\downarrow0$. The complete cluster of the chamber at one in the limit is the three-dimensional first angular triplet of the negative ball. The central chamber has first eigenvalue greater than two. As in O4 and R4, Dirichlet zero extension, compactness and the min-max principle give convergence of the eigenvalues and strong energy convergence of projected frames to the limiting triplet. Hence there is one lower eigenvalue, a three-level cluster and a positive gap to the rest. These two gaps can be bounded below independently of small $b$ by taking $\eta$ sufficiently small depending on $b$. The perturbations below always respect the *whole* cluster.

Take four fixed smooth end deformations near the negative sphere on an annulus away from both its axial poles, with corresponding reflected displacement of the positive end. At the spherical limit the differential of energy minus mass on the triplet uses products of $n_x,n_z,n_y$ by the calculation in R2, in that order, even-even-odd under $J$. The four independent products for the allowed symmetric matrix entries are $n_x^2,n_z^2,n_y^2,n_xn_z$. Choose two rotational speeds on the end annulus to distinguish $n_x^2$ and $n_z^2+n_y^2$, a cosine first harmonic for $n_xn_z$, and a cosine second harmonic for $n_z^2-n_y^2$. They can be chosen with an invertible derivative: writing $n_z=\sqrt{1-n_x^2}\cos\theta$ and $n_y=\sqrt{1-n_x^2}\sin\theta$ proves this by ordinary angular integration and independence of $n_x^2$ and $1-n_x^2$ on any open latitude interval. Use ambient displacements in fixed charts of finite angular bandwidth in the rotating cylindrical frame.

First keep axial rotation symmetry and use just the two rotational speeds. On the cluster the rotationally invariant line and the rotating plane persist, by equivariance of the projection and its isomorphism with the limiting triplet. The two scalar eigenvalues can be returned exactly to one with parameters tending to zero, by the uniform contour and form argument of R4 on the two sectors. In detail the form inverse on an isolating contour and its first two derivatives are uniformly bounded using the Dirichlet basis and the fixed end charts. The projected mass-normalized frames converge in energy, and the differentiated energy-minus-mass matrices converge to the limiting shape matrix since the frame derivative terms are bounded by the shrinking distance of the cluster to one. Therefore the two-by-two derivative tends to the indicated invertible matrix. The uniform second derivative bound gives a zero by contraction in a small parameter ball as in R4. We call this the **base geometry** at $(b,\eta)$. Its four-control derivative for subsequent $J$-even changes is uniformly invertible, and its full Dirichlet spectrum at one is exactly a triplet.

## F3. Exterior normalization and a uniform local inverse

Choose $12<R<14$ as in D4 for the two-ball background, so the origin coefficients in $C+D_z z+O(|(x,y,z)|^2)$ satisfy $\Im(\overline C D_z)\ne0$. First remove the tubes. Take $T_b$ carrying the mean and the first cosine coefficient of the real pair of *scaled* central exterior amplitudes of this disconnected geometry to $(1,0)^{\mathsf T}$ and $(0,1)^{\mathsf T}$. By (O.4) this is well defined with
$$
                 \|T_b\|\le C'/b,\qquad\|T_b^{-1}\|\le C',
\qquad
                 c_E=1+i\cos\theta+O_{C^j}(b)                      \tag{F.3}
$$
in the pair notation for every fixed $j$. The entire transformed field in a bounded scaled central neighborhood has bounded $H^1$ norm there. Indeed the expansion behind (O.2)–(O.4) holds in this local energy norm before extraction. Its leading term is $C$ times a real static solution and the remaining field is $O(b)$. Since the mean of the untransformed coefficients is $A_0 C+O(b)$ with $A_0>0$, $T_b$ acts boundedly on $C$. This proves the assertion. The same estimate holds for small complex rotations of the incident data about the $x$-axis in the complexification of the real pair. The two-ball and central disconnected bodies are rotational, so the constant background value $C$ at the origin is unchanged by real rotations and hence by analytic continuation. The incident real pair on any fixed physical enclosing sphere is uniformly bounded under these complex rotations. In the shrinking central scale the linear and higher background terms cost $O(b)$ as before, uniformly by the same exterior inverse. No observation or physical comparison uses a changed incidence.

Here and below a local inverse takes a forcing on a fixed scaled central collar, acting on $H^1$ tests there with the required Dirichlet traces, to the solution restricted to a fixed scaled central collar. The weak input in physical energy units is $b$ times that scaled functional, since the gradient form scales by $b$. Collars can be nested arbitrarily within a fixed central region separated from the attachments. All estimates hold also for the conjugated equation (F.1), since the scaling multiplier $\sqrt{R_c}$ and its reciprocal have bounded derivatives there. Choose them equal to one outside a slightly larger central region where necessary.

For the disconnected exterior the local outgoing inverse, **before** application of $T_b$, is a real static local inverse acting separately on each quadrature plus $O(b)$ in the indicated dual-energy to energy norm. To verify this, first solve on the central obstacle alone at scaled frequency $b$ on a scaled enclosing sphere. O2 gives this estimate by the multiplier expansion and the analytic $b^2$ shape. The outgoing field generated by any such forcing has bounded Cauchy norms on that sphere, using a slightly larger empty annulus or the exact outgoing multiplier. Its trace on the remote balls is $O(b)$ in $H^{1/2}$ by the same representation and derivative bounds used for (O.4). The return field is $O(b)$ in the scaled central region by the fixed two-ball inverse and the central inverse, and subsequent returns are bounded by the convergent series. This proves the local operator estimate. Conjugating the two-component operator by $T_b$ leaves its real static part unchanged and keeps the norm of the remainder bounded. Thus the normalized local inverse is bounded uniformly for small $b$.

For fixed $b$ the localized untransformed inverse of the connected base converges in operator norm on these collars to the disconnected one as $\eta\downarrow0$. We detail the norm conclusion in addition to the weak convergence in O4. The truncated outgoing inverses are uniformly bounded at fixed $b$ by the same contradiction proof with zero extensions and the segment cutoff of O4: a normalized homogeneous limiting sequence with right sides tending to zero has zero weak limit and then zero norm by the common Gårding bound. For an arbitrary bounded sequence of local input functionals one can pass to a weakly convergent subsequence of them on the unchanged collar. On both geometries the solutions have the same weak limit, using the segment cutoff for test density, weak compactness and limit uniqueness. Their difference solves the homogeneous equation with zero wall traces on the common central tube because the local right sides are identical. Compactness in $L^2$ followed by a cutoff energy estimate gives strong local $H^1$ convergence of the difference on the smaller collar. This proves norm convergence by the sequential criterion.

It follows by taking $\eta$ small depending on $b$ that the normalized local inverse on the connected base is bounded by a common constant. The normalized base fields themselves retain the preceding local energy bounds and (F.3), including an $O(b)$ error, by the same convergence, E and the compact family of rotated incident data. Enlarge the fixed constants if necessary. For fixed $b$ all other inverse blocks between the two end control regions and the central collars in these units are bounded by a constant $C(b)$ independent of small $\eta$ by the truncated inverse bound. These latter constants need not be uniform in $b$.

## F4. Two different exponential rates in the neck

Let $j_0,j_1$ be the first positive zeros of $J_0,J_1$. We need
$$
                    j_1<2j_0 .
$$
For completeness $j_0>2$: for $0\le z\le2$ the series for $J_0$ with $v=z^2/4$ is bounded below by $1-v+v^2/4-v^3/36>0$. At $z=4$ the series for $2J_1(z)/z$ has the strictly negative upper bound $1-4/2+16/12-64/144+256/2880$ by the decreasing tail. Thus $j_1<4$. The usual ordering $j_0<j_1$ also follows by $J_0'=-J_1$ and $(zJ_0')'=-zJ_0$ before the first zero. Choose
$$
                  j_1/2<\alpha<j_0,\qquad j_1<\beta<2\alpha .      \tag{F.4}
$$
The constants below are uniform in sufficiently small $\eta$ for fixed $b$ unless stated otherwise.

Every unit $L^2$ Dirichlet mode at one on the base geometry has physical $H^1$ norm on the central part bounded by
$$
                        C(b)\exp(-\alpha L_b^*/\eta).              \tag{F.5}
$$

For the proof choose $\alpha'$ strictly between $\alpha$ and $j_0$. In the straight tube let $s$ increase from the sphere end toward the central part. Use a multiplier $\phi$ equal to $e^{\alpha's/\eta}$ times a cutoff rising from zero to one in the first $O(\eta)$, constant at its final value from the last straight section throughout the central part. It vanishes upstream. Testing the eigenmode $\psi$ against $\phi^2\psi$ gives
$$
      \int|\nabla(\phi\psi)|^2-\int|\phi\psi|^2
                                     =\int|\nabla\phi|^2|\psi|^2 .
$$
The support has volume $O(b^3+\eta^2)$, so the mass is bounded by $C(b^3+\eta^2)^{2/3}$ times the gradient energy by the whole-space Sobolev inequality after zero extension. Past the initial cutoff the right side costs at most $(\alpha'/j_0)^2$ times the gradient energy by the transverse disk Poincaré inequality. In the initial cutoff it costs at most a fixed constant times the original energy by the same inequality. The disk eigenvalue $j_0^2/\eta^2$ follows from the positive radial Dirichlet ground mode $J_0(j_0\rho/\eta)$. For small $b$ and then $\eta$ absorb these terms to obtain a bounded weighted energy, proving (F.5). The estimate continues to hold under small real changes confined to the central region and the far controls if the eigenvalue remains one and the straight tube stays fixed.

The converse estimate we need concerns just the two base even modes. Write them as $U_0(x,\rho)$ and $U_1(x,\rho)\cos\theta$, with unit three-dimensional $L^2$ norm. Select their signs as below. We claim their leading scaled coefficients in (F.1) are positive constants $a_0,a_1$, with the cosine factored out in the second case, satisfying
$$
             a_i\ge c(b)\exp(-\beta L_b^*/\eta),\qquad i=0,1.       \tag{F.6}
$$
After division by $a_i$, the scaled fields have uniformly bounded local $H^1$ norm on a fixed seam neighborhood, independently of small $b$ and sufficiently small $\eta$.

To see this, use the rotational variable $\rho$ in the meridian, and for order $i$ lift $U_i/\rho^i$ to the rotational domain with $2i+2$ transverse coordinates instead of two. In the interior it solves the ordinary Helmholtz equation in dimension $2i+3$ at wave number one, by the radial identity
$$
  (\partial_\rho^2+\rho^{-1}\partial_\rho-i^2/\rho^2)(\rho^i V)
       =\rho^i\big(\partial_\rho^2+(2i+1)\rho^{-1}\partial_\rho\big)V .
$$
At the axis smoothness of the original solution and its rotation character give the smooth even radial extension for the quotient. This follows also by taking Taylor expansions in the transverse Cartesian variables and using the order-one component or the invariant component at each degree. The same reasoning in smooth invariant charts applies at smooth boundary poles. The letter $i$ in this radial identity is an integer index.

Cut the negative sphere by a fixed plane perpendicular to the axis a small distance inside its pole facing the tube. On this section each lifted eigenmode is positive in the interior and vanishes with a strict inward derivative at the rim after the indicated sign choice. Indeed the limit modes are the first angular modes of the ball pointing along the axial coordinate and the transverse $z$ coordinate. Their radial factors are strictly positive inside and vanish simply on the ball. The axial component has a strict sign on the section and the transverse order-one factor after division by $\rho$ is positive there. On a neighborhood of the section the smooth convergence of the eigenmodes, including up to the unchanged smooth boundary or its small end adjustment, follows from energy convergence and local smooth elliptic estimates. It persists for the divided factor by the above smooth quotient, or by integrating its Cartesian derivative from the axis.

The portion downstream of this section has first Dirichlet eigenvalue greater than one also in the lifted dimensions. Its volume can be made as small as desired by choosing the cap shallow, $b$ small and then $\eta$ small. Use the whole-space Sobolev inequality in the respective dimension on the zero extension. Thus comparison by testing with the negative part and the strong minimum principle for nonnegative solutions give positivity of each lifted mode in the entire downstream portion.

Fix $0<\vartheta<1$ so close to one that $j_1/\vartheta<\beta$. On the transverse disk of radius $\vartheta\eta$ just inside the straight tube at the sphere end, each lifted mode is bounded below by $c(b)\eta^N$ for some finite $N$. Here and at the other end only polynomial losses are required. To justify the estimate, start at a fixed interior point between the cut and the pole where the limiting mode is strictly positive. Along the inward normal axis toward the pole, the unaltered smooth spherical cap contains balls of radius a fixed fraction of the remaining distance to the pole up to distance $C\eta$. The scaled flares between there and the straight tube come from one fixed bend in the smooth transverse charts. After scaling by $1/\eta$ they contain a connected chain of interior balls of radii bounded below leading to the smaller transverse disk, whose distance from the wall in scaled units is positive. The same holds on lifting. A chain with geometrically decreasing sizes thus uses at most $C(b)(1+|\log\eta|)$ overlapping balls with fixed relative overlap. Interior Harnack for positive Helmholtz solutions has a uniform factor on such bounded balls, for instance by lifting with $e^t$ in one extra coordinate to positive harmonic functions. This proves the polynomial bound, also uniformly on that smaller disk. At the other end the same argument in the smooth attachment chart of the central body for fixed $b$ costs only another polynomial factor to reach a fixed interior point of the scaled central meridian. A finite chain within that meridian then reaches an interior point of the seam collar.

For the intervening straight cylinder restrict to transverse radius $\vartheta\eta$. The positive transverse ground mode normalized to maximum one has eigenvalue $j_i^2/(\vartheta\eta)^2$ in the lifted transverse dimension $2i+2$ by radial separation. A lower comparison is that mode times the entrance lower bound times
$$
       \frac{\sinh(\kappa_i(\ell-s))}{\sinh(\kappa_i\ell)},\qquad
       \kappa_i=\sqrt{j_i^2/(\vartheta\eta)^2-1}.
$$
Here $s=0$ is the selected entrance and $\ell=L_b^*+O(\eta)$ is the interval to the selected exit section. Comparison holds by the transverse eigenvalue and the nonnegative true values on the side and exit. At distance $\eta$ before the exit the bound on the axis is at least $c(b)\eta^N\exp(-j_i L_b^*/(\vartheta\eta))$. The other-end chain above, and returning from the lift at positive scaled radius, still give a lower bound by $c(b)\exp(-\beta L_b^*/\eta)$ at the fixed interior point. The strict gap in the exponent absorbs all polynomial losses.

We give local details relating an interior value to the edge coefficient with uniform constants. In the scaled meridian collar, away from the axis, remove the angular factor and multiply by $\sqrt{R_c}$. The positive factor $w_i$ solves a two-dimensional equation $\Delta w_i+V_i w_i=0$ with uniformly bounded $V_i=b^2+(1/4-i^2)/R_c^2$. The two faces are $q=f(p),p=g(q)$ with $f,g=O(s^3)$ uniformly in a smooth chart. On a sufficiently small fixed sector the function
$$
                   (q-f(p))(p-g(q))(1+p+q)
$$
has strictly positive image under $\Delta+V_i$, since the Laplacian is $2(p+q)+O(p^2+q^2)$. On an outer circular arc of the sector, $w_i$ is bounded below by a uniform positive multiple of its value at a fixed interior reference point times the distance to the faces. For the middle part use interior Harnack on fixed compact sets. Near the endpoints use uniform interior tangent disks at the open faces away from the edge. On the smaller concentric disks use Harnack, and on the outer annulus compare with a fixed positive radial solution of $\Delta v-Cv=0$ taking one on the inner circle and zero on the outer one, where $C\ge\sup|V_i|$. The inequality $(\Delta-C)w_i\le0$ gives the claim along the inward normals by the strictly positive inward derivative of that comparison. Thus a uniform multiple of the displayed barrier times the reference value is below $w_i$ by the small-sector comparison principle as in O2. The leading coefficient is at least a fixed multiple of that reference value by evaluating on the bisector. This proves (F.6).

For the reverse bound on a smaller collar one may use the following elementary boundary estimate. Normalize the positive lifted mode by its reference value, working in the scaled lifted domain. Its equation has wave number $b$. Multiply by $e^{bt}$ in one more variable and work in a compact piece of the resulting local cylinder. The positive harmonic function vanishes on the two faces. The chart has a uniform exterior cone and is uniformly bi-Lipschitz to an orthant times a tangential chart. At a point of distance $d$ to these faces in a smaller patch its value is bounded by $C d^{-M}$ for fixed $C,M$ from interior Harnack along a chain of $O(1+|\log d|)$ balls. Such a chain is obtained by doubling the distance to the faces toward the interior in the orthant chart, then joining a fixed interior neighborhood. Use finitely many angular patches on the lifted circle or sphere.

On each ball centered at a face point, contained in the larger patch, zero extension is nonnegative subharmonic. Indeed the positive part above any small positive level extended by zero is locally subharmonic across the faces by continuity and zero trace, and increases to that extension as the positive level $\epsilon$ decreases to zero. The error is between zero and $\epsilon$ everywhere, hence convergence is uniform and passage to the limit in the sub-mean inequality gives the subharmonic extension. Continuity up to the edge for each fixed mode follows from the expansion, or from the zero boundary cone barrier. The mean-value inequality and the uniform exterior volume fraction therefore bound the maximum in a ball of one quarter the radius by a fixed factor less than one times the maximum in the original ball. Iterate a fixed number of times to obtain a factor below $1/3$. If at an interior point of distance $d$ the value were $M_0$ very large, this would supply a point within $C' d$ with value at least $2M_0$. Repetition would stay inside the larger patch because the successive distances sum to at most a constant times $\sum_{j\ge0}(2^jM_0)^{-1/M}$ by the Harnack bound. Unbounded growth on that compact patch is impossible. This gives a uniform bound on the smaller collar. Returning from the lift costs only bounded ratios since $R_c$ stays away from zero there. A cutoff energy estimate gives the local $H^1$ bound after division by the leading coefficient. This completes F4.

## F5. Exact retuning with a uniformly controlled normalized frame

Take three fixed real smooth $L^2$ tests $\ell_j$ supported well inside the negative ball, of the corresponding rotation types, with a uniformly invertible matrix of pairings against the base triplet. One can cut off the limiting triplet radially inside that ball. Write $\ell w=(\int\ell_j w)_j$ and $J_\ell a=\sum\ell_j a_j$. None of the collar or end control motions reaches this support. The following variational system uses the Dirichlet space on the current domain and $L$ denoting energy minus mass, pulled back to the base for variations:
$$
                      Lw-J_\ell t=F,\qquad \ell w=a .              \tag{F.7}
$$
It has a uniformly bounded inverse near the base from the dual energy norm and Euclidean norm into the energy norm and Euclidean norm, in physical units. At the base, testing against the triplet first determines $t$ by the pairing matrix. The orthogonal complement is uniformly invertible by the spectral gaps using the Dirichlet basis as in R4. Its solution and then the triplet component are bounded, the latter from $\ell w=a$. The energy norm uniformly controls the mass by containment in one fixed ball. Under the central perturbations in scaled coordinates and the four far controls $r\in\mathbb R^4$, the variations of the pulled-back forms are small in operator norm uniformly since the physical Lipschitz displacement is small. Thus (F.7) remains invertible, also for small complexified parameters, by the Neumann series. Use complex bilinear continuation for the symmetric forms.

Let $P_j$ solve (F.7) with $F=0$, $a$ the $j$th coordinate vector. Their matrix of coefficients $t$ is
$$
                         M_{ij}=L(P_i,P_j)
$$
by testing against them. It is symmetric, with two-by-two even block and one odd entry for $J$-even motions. Its vanishing gives precisely the full triple at one: (F.7) with $M=0$ gives three independent modes, and any further mode with zero test pairings would violate invertibility. No adjacent spectrum can enter the cluster for small changes by the uniform form bound and min-max, or by the common resolvent contour.

At zero the derivative in the four distant control parameters is uniformly invertible by F2 and the bounded basis change. At arbitrary nearby parameters
$$
                       \dot M_{ij}=\dot L(P_i,P_j)                 \tag{F.8}
$$
since $\ell\dot P_j=0$. For a central graph perturbation $H_1$ alone, the change from the base solution $P_j^0$ in the physical energy norm is bounded by
$$
             C(b)e^{-\alpha L_b^*/\eta}\|H_1\|_{\mathcal X}
$$
by applying (F.7) to the form difference on $P_j^0$, supported centrally, and using (F.5). This argument works on the complex ball as well. Integrating (F.8) gives a bound $C(b)e^{-2\alpha L_b^*/\eta}\|H_1\|_{\mathcal X}$ for the matrix with $r=0$. Uniform bounds on form derivatives and (F.7) give uniform second derivative bounds for $M$, so a small base neighborhood independent of $b,\eta$ suffices for the implicit correction. Equivalently use the contraction in $r$ from the four-by-four derivative at the origin. The resulting analytic retuning satisfies
$$
                  |r(H_1)|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                   \|H_1\|_{\mathcal X}.
                                                                    \tag{F.9}
$$
The bound is understood for small $b$ and then sufficiently small $\eta$ depending on $b$.

Use the even solutions of (F.7) on this restored geometry with the same fixed interior moments as those of the corresponding two base modes divided by $a_i$ from F4. Call this pair $\Psi(H_1)$. Its scaled local field has a uniformly bounded $H^1$ norm. To verify this despite the large global normalization, subtract the base pair in the pullback. The central form change on that pair costs at most $C\sqrt b\,\|H_1\|_{\mathcal X}$ in the physical dual energy norm by F4 and the gradient scaling. For the far part the global norm of a base member is at most $C(b)e^{\beta L_b^*/\eta}$ by (F.6). By (F.9) the far cost is at most
$$
             C(b)e^{-(2\alpha-\beta)L_b^*/\eta}
                                             \|H_1\|_{\mathcal X}.
$$
By (F.4) take $\eta$ sufficiently small that this is bounded by $\sqrt b\,\|H_1\|_{\mathcal X}$. Invert (F.7) and return to the central scaled collar. The factor in the local energy estimate is at most $C b^{-1/2}$, using the zero wall Poincaré bound on the fixed scaled collar, or the whole-space Sobolev inequality for Dirichlet extensions. This proves the claim uniformly, also for the complexified central graph.

We allow a further real invertible two-by-two matrix $B$ near identity acting on $\Psi(H_1)$, writing the resulting real pair as the two functions used in $W_Q$. This is a change of basis within the *true* chamber eigenspace. For the exterior at nonzero $H_1$ the central bounds of F3 also persist after (F.9). Here are details. On the base pulled-back geometry use two component fields normalized by $T_b$. The real local Dirichlet energy and mass variations commute with that constant matrix; the same is true of their complexification. In the central collar those variations have dual-energy norm bounded in scaled units by $C\|H_1\|_{\mathcal X}$ times the scaled local field norm. At the end the bound is $C|r|$ times the physical local norm. Use the base outgoing inverse on these two local form differences. Its central-to-central block is uniformly bounded by F3, and every other block has norm at most $C(b)$ as there. Eliminating the end block by its small self-interaction costs at most $C(b)|r|$ in the remaining central equation and source, with $C(b)$ allowed to increase. This is arbitrarily small by (F.9) for small $\eta$. The central self-interaction is absorbed in a common small graph ball. This proves a uniform central bound for the normalized true field and for the normalized local inverse on the changed geometry. It also bounds responses to distant smooth cap motions in the central collar by $C(b)$ times their size. The argument applies to the complexification of the real pair, using both outgoing and conjugate radiation as determined by the real system. Treating the real and imaginary normalized components as independent outgoing scalar waves would in general be incorrect.

We summarize the choices. There is a common radius $\epsilon_*>0$ and a prescribed fixed finite collar norm $\mathcal X$ such that for arbitrarily small $b>0$ and then sufficiently small $\eta>0$ the following hold.

* For $\|H_1\|_{\mathcal X}+\|B-\operatorname{Id}\|<\epsilon_*$ there are actual $J$-symmetric legal geometries with the indicated fixed interior-moment frame on a complete triple at one. Their central graph is changed by $H_1$ and the two ends by the four-control rule (F.9).
* The normalized scaled fields and free coefficients used in (F.2) have bounded local energy and bounded fixed finite angular norms of the coefficients, respectively. The coefficient maps are analytic on a common complex parameter ball, by E and the bounds above. The local inverse blocks needed for the exterior and for the chamber system (F.7) are uniformly bounded. For the chamber this last assertion follows directly by the two scaling factors $\sqrt b$ and $1/\sqrt b$ for local inputs and outputs.
* At zero perturbation $c_Q=1+i\cos\theta$, while $c_E=1+i\cos\theta+O(b)$ in every prescribed fixed finite angular norm as in (F.3). All later uses need just a fixed finite set of such orders. The small initial size can therefore be chosen *after* the uniform local constants.

## F6. A uniform tail for trigonometric wall inputs

Suppose $H_1$ is a trigonometric polynomial in $\theta$ of bandwidth at most $M\ge2$ for every $u$, still small in $\mathcal X$. Then $c_E,c_Q$ are bounded holomorphic functions on a strip
$$
                              |\Im\theta|<c_*/M                     \tag{F.10}
$$
with $c_*>0$ and a common bound after decreasing the admissible radius if needed. Importantly, no smallness in angular norms of unbounded order is assumed.

For real angular shifts $\zeta$ rotate the whole problem, including the incident pair, the frame test values and the end control patterns. Since the base is rotational and the pullbacks are equivariant, the resulting coefficient functions are the translates by $\zeta$ of the original ones. One need not retune on a translated graph. The selected far controls themselves rotate, with only angular orders zero through two, and obey the small estimate (F.9) also on a fixed complex strip after increasing its constant. The interior test vector for the even basis rotates by mixing its two first angular real directions and leaving the axial test fixed. For complex $\zeta$ these coefficients are still bounded multiples of the respective base normalizations $1/a_0,1/a_1$ on that strip. The two order-one base directions have identical estimates by rotation. The F5 proof of local bounds for (F.7) therefore applies with these prescribed rotated data. The base exterior bound with the rotated incident pair was verified in F3. The same two-block argument gives its local bound for the perturbed problem.

Indeed the rotated central graph on the complex strip $|\Im\zeta|\le c_*/M$ has norm at most $e^{c_*}\|H_1\|_{\mathcal X}$ by the trigonometric polynomial maximum bound applied to each derivative in the norm. This follows by multiplying the Laurent polynomial by the appropriate $M$th power on the interior or exterior of the unit disk. Hence both problems are analytic and uniformly bounded in these parameters as in F5. Extraction by E and evaluation at a real angle give the required holomorphic continuation in that angle, agreeing on real translations by the preceding covariance. Thus the Fourier coefficient tails are exponentially controlled at rate $c_*/M$. This supplies an estimate for the exact fields, without a finite-mode assumption on them.


# Paired annular controls for the true two-phase pressure

## G1. The first new row and its physical feedback

Use the normalized pair, the actual spectral retuning and the scaled coordinates of F. The graph perturbation is always made on the smooth wall of $A$ and reflected to obtain its mirror mate. We write $B$ for the adjustable matrix on the chamber basis as in F5.

Put
$$
       R=c_E-c_Q,\qquad c=(c_E+c_Q)/2,\qquad
                       L_0=b^2+1/4+\partial_\theta^2.
$$
Choose real $\chi_0,\chi_1\in C^\infty_c(1,2)$ with
$$
 \left(\int s^{-2}\chi_0,\ \int\chi_0\right)=(1,0),\qquad
 \left(\int s^{-2}\chi_1,\ \int\chi_1\right)=(0,1).
$$
Two separated radial bumps suffice. For real even functions $X_1,Y_1$ put
$$
    F(s,\theta)=\delta\chi_0(s/\delta)X_1(\theta)
                    +\delta^{-1}\chi_1(s/\delta)Y_1(\theta).
$$
Consider the following derivative in the **physical** scaled graph variable:
$$
              \dot h(-s,\theta)=F(s,\theta),\qquad
              \dot h(s,\theta)=-F(s,\theta),\qquad s>0 .            \tag{G.1}
$$
Thus the chamber is shrunk on *both* sides by the displacement $F$ in its respective graph coordinates, and the common exterior is expanded on both sides. In addition use the actual end correction derivative of F5, keeping the entire triple at one. Allow the real infinitesimal basis displacement $\dot B=i\mu B$, $\mu\in\mathbb R$, where $i$ has the real-pair meaning in F1.

**Lemma G.** In the uniform small neighborhood of F5,
$$
  \dot R=\frac{16}{\pi}
         \left[cX_1+\frac{L_0(cY_1)}4-\frac{Y_1 L_0 c}{12}\right]
                          -i\mu c_Q+\mathcal E .                    \tag{G.2}
$$
There are fixed finite constants $C_0,k_0$ independent of the small $b$ and subsequently small $\eta$ of F such that each Fourier coefficient of the error satisfies
$$
       |\widehat{\mathcal E}(l)|
            \le C_0(1+|l|)^{k_0}\delta^{1/2}
                                      (\|X_1\|_\infty+\|Y_1\|_\infty).
                                                                    \tag{G.3}
$$
All derivatives here act on true outgoing or true spectral solutions. In particular the unknown non-mirrored fourth harmonic of the actual chamber field will cancel between its two faces.

## G2. Bulk bound for a large derivative on a thin annulus

Write $M_0=\|X_1\|_\infty+\|Y_1\|_\infty$. We first take $\mu=0$. The Eulerian derivative of either pair, written in scaled coordinates and multiplied by $\sqrt{R_c}$, will be denoted by $Y$. It solves (F.1) on the unperturbed open collar. On the face represented by a graph $q=f(p,\theta)$ its data are
$$
               Y=\epsilon F\,W_q,\qquad
             \epsilon=+1\ \text{for }E,\quad -1\ \text{for }Q,     \tag{G.4}
$$
and on the other face use the $p$ derivative. These identities follow by differentiating the exact zero traces, using the straight graph displacements. The additional end corrections have disjoint support. The field derivatives exist by analyticity of the pulled-back states in F5 and ordinary interior regularity. At the seam the graph is unchanged on a smaller neighborhood for each fixed $\delta$, so the derivative of the extracted coefficients equals the extraction of the Eulerian derivative there. In the chamber the interior moment constraints on the derivative are zero by F5, with support away from every motion. The derivative is homogeneous in the full chamber since the complete cluster remains exactly at one. The exterior has no additional incident wave.

We claim on a fixed scaled subcollar
$$
                         \|Y\|_{L^2}\le C\delta^{1/2}M_0 .          \tag{G.5}
$$
First bound the end feedback. The unit-test chamber solutions $P_i$ of F5 after retuning have physical $H^1$ norm on the central region at most $C(b)e^{-\alpha L_b^*/\eta}$ by (F.5) and their bounded global mass. By E in its quadrant version their scaled normal derivatives near the seam are bounded by $C(b)e^{-\alpha L_b^*/\eta}s$ on either arm. Formula (F.8), applied on the open arms supporting the pulse, is the Hadamard integral of the two conormals times the normal speed, with a minus sign for outward speed as in O8. The identity on these smooth supports follows by the same differentiation, since the solutions have common eigenvalue one. The physical conversion factors can be absorbed into $C(b)$. The support length is $O(\delta)$, speed bounded by $C\delta^{-1}M_0$ in scaled units and both derivatives have a factor $s$. The inverse four-control derivative is uniformly bounded. Therefore
$$
                   |\dot r|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                    \delta^2 M_0.  \tag{G.6}
$$

This end motion contributes at most $C\delta^2M_0$ to (G.5). For the exterior, the response from the end is bounded by $C(b)|\dot r|$ by F3–F5 and smooth open-face estimates there. For the chamber the normalized global field has energy bounded by $C(b)e^{\beta L_b^*/\eta}$ by F4–F5, with corresponding open-face derivative bounds on the fixed smooth end control patches. Use a lifting of the differentiated boundary data there and (F.7) with zero prescribed interior moments. The resulting central bound is at most $C(b)e^{\beta L_b^*/\eta}|\dot r|$. The equations used to split the central and end data are the bordered equations (F.7), with the extra unknown $t$ allowed in each part. The sum has $t=0$ by the true differentiated equation. The positivity of $2\alpha-\beta$ in (F.4) permits the asserted bound by taking $\eta$ sufficiently small depending on $b$, with no dependence on $\delta$.

For the remaining central data, (G.4) has $L^2$ face norm at most $C\sqrt\delta M_0$ in scaled units by $W_q=O(s)$ and its companion on the other wall. To obtain (G.5) from this estimate use the adjoint of the local inverse. We detail the norm and regularity argument since the $H^1$ norm of the varied field need not have a small bound. Test the scaled field on the collar against any $L^2$ function of norm one with support there. The adjoint zero-wall solution for this test has $H^1$ norm bounded in a larger scaled collar by the transposed local inverse bound in F5. In scaled weak units this means that the test enters the physical form as $b$ times its local pairing, with the resulting physical Green identity divided by $b$. The same factor arises on the central boundary term by the gradient and surface scaling. In the chamber use the adjoint bordered inverse with zero interior moments. Its multipliers are supported on the fixed interior test region, outside the collar. In the exterior the real pair adjoint uses the transpose of the full truncated radiation form. The local inverse estimate applies by duality since the primal bound holds for arbitrary dual-energy data supported in the collar, including the larger collar. In particular the bound is for the transformed operator itself, with no further factor of $\|T_b\|$. The local differential operator on the collar is the same diagonal scalar operator on both components.

This adjoint solution has a uniform local $H^2$ bound up to the two faces. To recall the estimate, in the fixed scaled quadrant multiply by a cutoff inside the larger collar. An angular difference quotient energy test as in (E10) gives one angular derivative in $H^1$ for $L^2$ right sides. For the forcing term the backward quotient on the test is bounded by its angular derivative, so no derivative of the $L^2$ forcing is required. Coefficients of the flattened equation have bounded first derivatives. Thus mixed and pure angular terms may be placed on the right of a transverse Dirichlet equation in $L^2$. On a sufficiently small collar the transverse second-derivative matrix is uniformly close to identity since the angle is fixed and the graph slopes vanish at zero. The shifted flat negative Laplacian on the quadrant maps $L^2$ to zero-trace $H^2$ with a shift-independent Hessian bound by odd reflections on both axes and the Fourier multiplier. The gradient and mass bounds there are $O(\lambda^{-1/2})$ and $O(\lambda^{-1})$ at shift $\lambda$. Extend the coefficient error by cutoff, absorb the small Hessian perturbation and take the shift large for the bounded lower terms. Weak uniqueness of this shifted transverse equation identifies the constructed $H^2$ solution. Integrate the estimate in $\theta$, treating the added shifted multiple of the original field on the right. All constants are uniform in the fixed scaled charts. In particular the scaled conormals are bounded in $L^2$ on the supporting faces of (G.4).

Testing the solution with the adjoint now pairs its inhomogeneous Dirichlet data with these conormals. Formally this is Green's identity. Rigorously lift the central data in the collar, subtract that lifting and use the adjoint variational equation for the zero-trace remainder. The lifting avoids the interior moment tests and the truncation sphere, so the only remaining term is the stated boundary pairing. This proves (G.5) including the end bound.

## G3. The degree-two singular test and the cancellation

In either quadrant let $\varphi=\arg(p+iq)$, $r^2=p^2+q^2$. Both faces have the same cubic graph coefficient $h_*$. It is $1/4$ for the exterior, $-1/4$ for the chamber since the graphs in the latter case are $q=h(-p)$ and $p=-h(q)$. Abbreviate the corresponding leading coefficient by $c_*$ for this paragraph. The actual field has no cubic term and has expansion
$$
 W=c_* r^2\sin(2\varphi)
    +r^4\left(-\frac{L_0c_*}{12}\sin(2\varphi)
               -2h_*c_*\cos(4\varphi)+d_*\sin(4\varphi)\right)
                  +O_{\rm ann}(r^{4+1/2}).                       \tag{G.7}
$$
Indeed the leading term is $2c_*pq$, the walls have no quadratic error and degree three is nonresonant. At degree four the displayed particular solution cancels the leading lower operator, and the two trace errors are both $2h_*c_*$, cancelled by the cosine term. Thus there is no logarithm at this order. One may take the remainder through one further order, giving $O_{\rm ann}(r^5)$ since degree five is nonresonant. In the exterior $d_*=0$ by interchange symmetry, while no such assertion is needed for the chamber. The increasing-coordinate derivatives at the two faces are respectively
$$
     2c_* s+s^3(-L_0c_*/6+4d_*)+O(s^4),\qquad
     2c_* s+s^3(-L_0c_*/6-4d_*)+O(s^4).
                                                                    \tag{G.8}
$$

For a circle test $\psi$ use the singular function
$$
       K=r^{-2}\psi\sin(2\varphi)+
                 L_0\psi\,\sin(2\varphi)/4-2h_*\psi
                  +O_{\rm ann}(r(1+|\log r|)^k) .                  \tag{G.9}
$$
It has zero values on both actual faces and $L^2$ residual for the operator in (F.1). In fact the two terms of degree zero give the correction to the equation and the common trace error from degree $-2$. Continue through degree two with the angular recurrence of P3, now using the full quadrant Dirichlet spectrum and separate endpoint traces. At degree zero the angular operator has no kernel. At degree two use the polynomial-in-log solve if needed. Subtract the remaining exact traces by angular interpolation between the two actual angular endpoints at each $(r,\theta)$, and multiply by a fixed collar cutoff. The lift is $O_{\rm ann}(r^3(1+|\log r|)^k)$ and its residual is integrable in $L^2$. The residual norm and all required bounds of (G.9) are controlled by a uniform constant times a fixed finite $C^{k_0}$ norm of $\psi$, increasing the fixed collar norm in F1 if necessary.

Write $K_{\rm in}$ for the increasing-coordinate derivative on either arm at the point of face parameter $s$. We have
$$
 K_{\rm in}=2s^{-3}\psi+\tfrac12 s^{-1} L_0\psi
                          +O((1+|\log s|)^k\|\psi\|_{C^{k_0}}).
$$
The leading term is odd across each straight face, so evaluating its derivative on the cubic graph costs only relative order four. Each conormal has the graph factor $1+O(s^4)$ as in P3, with the appropriate sign from the outward normal.

In Green's formula on the punctured collar the inner cylinder constant for $K\partial_\nu Y-Y\partial_\nu K$ is $-\pi\int\psi\,\dot c_*$. Indeed the coefficient is $-4\int_0^{\pi/2}\sin^2(2\varphi)\,d\varphi=-\pi$. There are no lower amplitudes at this degree. Moving it to the other side and using (G.5), we obtain
$$
 \int\psi\,\dot c_*=
  \frac1\pi\sum_{\text{two faces}}\int
       Y|_{\rm face}\ K_{\rm in} (1+O(s^4))\,ds\,d\theta
       +O(\|\psi\|_{C^{k_0}}\delta^{1/2}M_0).
$$
Substitute (G.4) and (G.8). The $\pm4d_*$ terms cancel between the two faces due to the same signed graph motion in this quadrant. The moment $s^{-2}$ selects $X_1$ with coefficient $8\epsilon c_*/\pi$. The constant moment selects $Y_1$ with the pairing
$$
        \frac{8\epsilon}{\pi}\int
                Y_1\left(\frac{c_* L_0\psi}{4}
                                      -\frac{\psi L_0 c_*}{12}\right)d\theta .
$$
All higher terms cost at most $C\|\psi\|_{C^{k_0}}\delta(1+|\log\delta|)^k M_0$, absorbed into the displayed error. Integrate $L_0$ by parts and take the exterior derivative minus the chamber derivative, giving the factor $16/\pi$ and the average $c$. Finally the chamber basis motion contributes $-i\mu c_Q$. Testing against the Fourier characters proves (G.2)–(G.3).



# Exact whole-circle matching of the two real leading conormals

## W1. The theorem

**Theorem W.** In the model mirror problem there are genuine finite smooth one-seam pairs $A,MA$ with no hidden common fluid, with both individual exteriors connected, with $JA=A$ and with the fixed five-jet of O1, for which the following assertions hold on the **same** difference chamber and outer envelope.

1. The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5 .
$$
Its even part at one with respect to $J$ has dimension two.
2. The true exterior pressure under the sole unit wave $e^{iz}$ has leading coefficient $G(\theta)$ in $g=sG+O(s^2)$, with two independent directions. Here $s$ is distance on $\Sigma$ from the edge. There are two independent real functions $v_1^*,v_2^*$ from the genuine even part of that complete eigenspace such that
$$
       \partial_{\nu_Q}(v_1^*,v_2^*)^{\mathsf T}|_\Sigma
                              =s G(\theta)+O(s^2)
                  \quad\text{on the entire circle}.                \tag{W.1}
$$
The agreement is exact in every angular frequency at this order, including the constant mode. Neither pure-wave quadrature is replaced by freely chosen exterior data.
3. At the time of the leading-order alignment the graph displacements on the central wall may be taken flat at the seam, including on the buried side. The chamber and the true exterior are recomputed at all steps, including the distant end movements restoring the spectrum.

This statement concerns the first coefficient in the distance variable, not the entire face or infinitely many distance orders. The proof alone does not enforce $T_{10}=0$ or any analytic continuation criterion on the open exposed face. In particular it is distinct from the all-order *exterior-only* theorem. Here we use smooth controls compactly supported on successively smaller annuli. A positive-side analyticity requirement of an exact mirror solution would be a further issue for those controls.

## W2. Solving the principal two-function system with one real basis rotation

Use F and G. We seek $R=c_E-c_Q=0$. Take current even functions $c=(c_E+c_Q)/2$, $c_Q$ close to $1+i\cos\theta$ in $C^2$, as in F5 on a smaller fixed neighborhood. For the estimates first replace $c,c_Q,R$ by trigonometric polynomials $\widetilde c,\widetilde q,\widetilde R$ of bandwidth $N$ by Fourier truncation. We shall control the discarded tails below. The two approximating amplitudes are assumed close in $C^2$ to $1+i\cos\theta$. Write $\omega=\Im(\overline{\widetilde c}\,\widetilde c')$ so that $\omega/\sin\theta$ is strictly negative and bounded away from zero with smooth extension at the endpoints.

We solve the principal equation exactly for these truncated inputs:
$$
 \widetilde c X_1+\frac14 L_0(\widetilde c Y_1)
                 -\frac1{12} Y_1 L_0\widetilde c
              =-\frac{\pi}{16}(\widetilde R-i\mu\widetilde q).      \tag{W.2}
$$
Projecting by the imaginary part against $\overline{\widetilde c}$ gives
$$
      \omega Y_1'+\frac13\omega'Y_1=F,\qquad
 F=-\frac\pi8\left(\Im(\overline{\widetilde c}\,\widetilde R)
                               -\mu\Re(\overline{\widetilde c}\,\widetilde q)\right).
                                                                    \tag{W.3}
$$
On $0<\theta<\pi$ this is equivalent to
$$
          (|\omega|^{1/3}Y_1)'=\frac{F|\omega|^{1/3}}{\omega}.
$$
Thus take
$$
           \mu=
           \frac{\int_0^\pi \Im(\overline{\widetilde c}\,\widetilde R)
                                      |\omega|^{-2/3}\,d\theta}
                {\int_0^\pi \Re(\overline{\widetilde c}\,\widetilde q)
                                      |\omega|^{-2/3}\,d\theta}.
$$
The weight is integrable and the denominator is bounded below since the real product is strictly positive. Integrate from zero and divide by $|\omega|^{1/3}$. The choice of $\mu$ also permits integration from the right endpoint with the reversed sign, so there is a regular solution at both ends. Finally solve for the real $X_1$ by taking the real part of (W.2) against $\overline{\widetilde c}$ and dividing the resulting difference by $|\widetilde c|^2$.

We verify uniform regularity and bandwidth estimates for this solve. Use a complex strip $|\Im\theta|<a/N$ with fixed small $a>0$. Real products with conjugation on the real axis are continued by the polynomial $P^\#(\theta)=\overline{P(\bar\theta)}$. The uniform $C^2$ closeness of $\widetilde c,\widetilde q$ on the real circle persists with a bounded factor on the strip by the trigonometric maximum estimate in F6. In particular their products have the needed nonvanishing and $\omega/\sin\theta$ stays close to $-1$ there. Near either endpoint this last assertion follows by factoring the zero using the integral of the derivative on a straight segment. The zeros at the endpoints hold by evenness. The same analytic bounds give $\|\widetilde R\|_{\rm strip}\le C N E_0$ where $E_0=\|R\|_\infty$.

Near a zero use the signed angular coordinate $x$ centered there and write $\omega=xw(x)$. Then $w$ is even and uniformly close to a nonzero real constant on a fixed small real interval thickened to the strip. Put $W=|w|$ on the real interval, analytically extended with its fixed sign. The regular solution is
$$
       Y_1(x)=W(x)^{-1/3}
               \int_0^1 t^{-2/3}
                      \frac{F(tx)W(tx)^{1/3}}{w(tx)}\,dt .         \tag{W.4}
$$
This is holomorphic, even, and bounded by $C N E_0$. Away from the zeros ordinary integration in a zero-free strip gives the same bound using paths of bounded length and the already bounded endpoint values. The two solutions agree by the compatibility integral and uniqueness of analytic continuation. Thus $Y_1$ is a real even circle function with this strip bound, and the equation for $X_1$ by Cauchy estimates gives
$$
    |\mu|+\|X_1\|_{\rm strip/2}+\|Y_1\|_{\rm strip/2}
                                      \le C N^3 E_0.               \tag{W.5}
$$

## W3. A convergent sequence of actual deformations

Let $N_0$ be large and define integers
$$
         M_j=\lceil N_j(\log N_j)^2\rceil,\qquad
         N_{j+1}=\lceil N_j(\log N_j)^4\rceil .
$$
At step $j$ take $N=N_j$, $M=M_j$, $N'=N_{j+1}$. The accumulated central graph perturbation has angular bandwidth at most $M_{j-1}$ with initial bandwidth zero. While it and the basis displacement remain in a sufficiently small fixed neighborhood, F5–F6 show that the true current $c_E,c_Q$ are uniformly close to $1+i\cos\theta$ in $C^2$ and their tails beyond $N$ are bounded in $C^2$ by
$$
                             C e^{-c_1(\log N)^2}.                 \tag{W.6}
$$
Indeed for a holomorphic bounded function of strip width $\sigma$ the Fourier coefficients are bounded by $C e^{-|l|\sigma/2}$ by shifting the contour. Here $\sigma\ge c_*/M_{j-1}$ for $j>0$, and $N_j/M_{j-1}$ is bounded below by a fixed multiple of $(\log N_j)^2$. The polynomial losses in $N$ in summing the tail with two derivatives are absorbed by decreasing $c_1$. For the initial step use the fixed strip in F6. This proves the assumptions made for the truncated inputs in W2.

Solve (W.2), and truncate its resulting $X_1,Y_1$ at $M$ to get $X_1^\flat,Y_1^\flat$. By (W.5) their discarded tails through two angular derivatives are bounded by
$$
                           C e^{-c_2(\log N)^2}E_0 .               \tag{W.7}
$$
Each retained input has $C^k$ norm at most $C_k N^{2k+5}E_0$ for fixed $k$ by the mode count, enlarging $N_0$ if needed since $M\le N^2$. The choices of the truncations concern only the proposed motions. The actual PDE is never projected onto these modes.

Take $\delta=N^{-D_0}$ with a fixed integer $D_0>4k_0+40$ for the Fourier loss $k_0$ of (G.3). Add the displacement (G.1) built from the retained inputs, update $B$ by adding $i\mu B$, and use the **actual** four-control retuning at the new graph. The $\mathcal X$ norm of the central displacement plus the Euclidean norm of the basis change is bounded by
$$
                              C N^{L} E_0                          \tag{W.8}
$$
for a fixed $L$, for instance $L=D_0(K+1)+2K+6$ with the collar norm order $K$ of F1. In every other fixed $C^r$ norm the same bound holds with $K$ replaced by $r$ and a constant depending on $r$. Each pulse vanishes on an open seam neighborhood.

Let $E_{\rm new}$ be the supremum norm of the new *true* residual. We claim
$$
 E_{\rm new}
      \le C\left(e^{-c_3(\log N)^2}
                        +N^{-4} E_0+N^{2L} E_0^2\right),            \tag{W.9}
$$
with fixed $c_3>0$ and constants independent of the small prototype parameters. Assume the update has norm small enough to stay in a closed smaller neighborhood of F5. Taylor's formula with the uniform analytic bounds there supplies the quadratic remainder $C N^{2L} E_0^2$ in $C^2$, hence in the sum norm of Fourier coefficients by two integrations by parts. Apply (G.2)–(G.3) to the genuine linear term. In frequencies $|l|\le N'$, the sum of the weak errors in (G.3) is bounded by
$$
           C (1+N')^{k_0+1} N^{-D_0/2}N^5 E_0\le C N^{-4} E_0
$$
since $N'\le N^2$. Substituting the truncated amplitude data and the untruncated controls into the principal expression costs at most $C e^{-c_3(\log N)^2}$ on those frequencies in sum norm: use (W.6)–(W.7), the two derivatives in $L_0$, the retained polynomial bounds, and sum at most $2N'+1$ coefficients. The small neighborhood bounds $E_0$ by a constant. With these substitutions the new first-order residual cancels by (W.2), up to the old residual tail in (W.6). This estimates the low part of the updated residual. Its complement beyond $N'$ is estimated directly on the new solution by F6 with bandwidth $M$, giving (W.6) at the next scale. This proves (W.9).

Set $P=2L+8$. Choose $N_0$ sufficiently large in terms of the preceding **uniform** constants that (W.9) maps $E_0\le N^{-P}$ into $E_{\rm new}\le (N')^{-P}$. Indeed $N'/N$ is only a power of $\log N$ up to rounding, whereas the extra powers of $N$ on the right are strict and the exponential is smaller than any fixed power of $N^{-1}$. Also require the series of the bounds (W.8) with $E_0=N^{-P}$ to fit strictly into the chosen small neighborhood. Now choose the small $b$ and subsequently $\eta$ by F2–F5 so the initial mismatch from (F.3) is at most $N_0^{-P}$. These are **fixed positive** parameters from this point on. No limit of vanishing central scale or disconnected bodies is taken in the solution.

Induction proves these bounds at every step. Moreover for every $p\ge P$ the current residual is eventually bounded by $N^{-p}$. Starting from $P$, if the assertion holds for $p$, (W.9) gives it for $p+1$ after increasing the first index, since $(N')^{p+1}$ times the right side tends to zero. This proves the assertion for arbitrarily large integers $p$. Thus (W.8) at every fixed order gives summable changes in that norm. The central graph converges smoothly to a graph flat **relative to the starting one** at the seam. The finite far parameters converge by continuity of the same retuning map, and the basis stays invertible and converges by the total cost. The uniformly gapped cluster remains the complete triplet and all physical solution coefficients converge by F5. In particular the limit has $R=0$ pointwise on the entire circle. The angle between the two leading directions near $\theta=0,\pi$ stays nonzero by $C^2$ closeness of the normalized pair to $1+i\cos\theta$ and the invertibility of $T_b$.

The deformations preserve the single crossing, the tree attachment topology, absence of hidden fluid, positive asymmetric volume and both individual connected exteriors as in O4. They occur only on the chosen fixed scaled central collar and distant end patches, away from the very thin tube. The common smallness radius here is valid even as $\eta$ is initially chosen small: both kinds of patches have uniform clearance in their own units and do not meet the attachment neighborhoods, and the local crossing is protected by its fixed first jet. The opposite arms of $A$ join smoothly, and $J$ is preserved by the even inputs and the parity-preserving full retuning. By F1 the two physical comparison modes are the entries of $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$ after the solved basis change. Converting from the scaled distance to physical distance multiplies both leading coefficients by $b^{-2}$. This proves (W.1).

## W4. The next row

The sign conversion in F1 permits one additional direct check. In chamber coordinates $p=-u$, $q=a$ the necessary continued Taylor polynomial of the *normalized chamber pair* is $-W_E(-p,q)$. In (G.7) the cubic graph coefficient changes sign between the two quadrants and $\sin(2\varphi)$ changes sign under this reflection while $\cos(4\varphi)$ does not. Thus after (F.2) all degree-four terms in (G.7) already agree except the free chamber coefficient
$$
                              d_Q(\theta)=0 .                      \tag{W.10}
$$
This is the next required equation. It contributes at order three of the normal pressure, with no new arbitrary choice of a mode outside the complete triplet. The argument above cancels $d_Q$ in a derivative formula; it does **not** cancel its actual value in the field. No claim of full-face compatibility follows.


# Rotational starting geometry with its fourth chamber row already balanced

## B1. Purpose

In the scaled chamber coordinates of F1, $p=-u$, $q=a$, let $c_Q,d_Q$ denote the two coefficients in (G.7). We strengthen the *starting* geometry of F, before its subsequent paired deformations, so that
$$
                   c_Q=1+i\cos\theta,\qquad d_Q=0.                \tag{B.1}
$$
The outer estimate $c_E=1+i\cos\theta+O(b)$, the full rotational triplet at one and the uniform estimates of F will still hold. There are new fixed positive length ratios in this geometry. They are chosen before $b$ and the final axial tube radius $\eta$, with constants allowed to depend on the new fixed ratios.

The idea is to open a short annular passage in the central crescent. The region near the seam, on an additional scale $\varepsilon$, approaches a rounded quarter disk with access through a small arc at its bisector. Positivity of the two meridian factors from F4 makes the normalized corner data close to those of the Poisson kernel at that arc. Two fixed rotational deformations tune the fourth coefficient at the two different effective potentials. We give the details because a common scalar tuning of the two angular orders would not suffice.

## B2. An invertible two-by-two derivative on a quarter disk

Use planar coordinates $(P,Q)$, $P+iQ=\varrho e^{i\varphi}$, and the unit quarter disk
$$
                D_0=\{0<\varrho<1,\ 0<\varphi<\pi/2\}.
$$
The distinguished point $P_*$ is on the unit arc at $\varphi_*=\pi/4$. For a constant potential $\lambda$ close to zero let $K_\lambda$ be the Dirichlet Poisson kernel of $\Delta+\lambda$ for a unit boundary point mass at $P_*$. Near the vertex the solution has coefficients $c,d$ in
$$
       c\varrho^2\sin(2\varphi)
         +\varrho^4\left(-\lambda c\,\sin(2\varphi)/12+
                                             d\sin(4\varphi)\right)+\cdots.
$$
Here $c>0$ and $d=0$ by symmetry and separation. For a wall displacement at the arc away from $P_*$ write $\mathcal D=d/c$ for the changed ratio.

For a smooth outward normal speed $f$ supported on the interior of the arc away from $P_*$, the variation of $\mathcal D$ is
$$
          D_f\mathcal D(\lambda)
            =-a(\lambda)\int_0^{\pi/2}
                   f(\varphi)\,\sin(4\varphi)\,
                              \partial_\varrho K_\lambda(1,\varphi)\,d\varphi ,
                                                                    \tag{B.2}
$$
where $a(\lambda)$ is analytic and nonzero near zero. In fact the differentiated solution has Dirichlet data $-f\partial_\varrho K_\lambda$ and no variation of the point source, as is shown also by the cutoff construction in B3. For boundary data on the circular arc the fourth coefficient is obtained by projection onto $\sin(4\varphi)$ and multiplication by the leading coefficient of the regular radial order-four solution normalized to one at radius one. The latter factor equals one at $\lambda=0$. The denominator $c$ is nonzero and $d=0$, proving the formula.

The two densities for the value and first $\lambda$ derivative of (B.2) are independent even on the one side of the bisector. To check this, use the angular sine expansion for the Dirichlet data on the arc. For $l=2,4,\ldots$ the radial solution normalized at one has expansion at $\lambda=0$
$$
       \varrho^l\left[1+\lambda(1-\varrho^2)/(4(l+1))+O(\lambda^2)\right]
$$
by substitution in the radial equation. Hence at zero potential the two kernels $\partial_\varrho K_\lambda$ and $\partial_\lambda\partial_\varrho K_\lambda$ on the arc have sine series with respective coefficients
$$
              \frac4\pi \sin(l\varphi_*)\,l,\qquad
               -\frac4\pi\frac{\sin(l\varphi_*)}{2(l+1)} .
$$
These expressions hold distributionally by testing on smooth data supported inside the arc, or by radial limits and separation. Away from the pole they are ordinary smooth kernels by local boundary regularity. Their singularities at $\varphi_*$ are different. For clarity use the product-to-sum identity for the two sines and put $l=2j$. The leading part of the first series there is a nonzero multiple of $\sum_{j\ge1}j\cos(2j(\varphi-\varphi_*))$ in the Abel sense, equal away from zero to $-1/(4\sin^2(\varphi-\varphi_*))$ by the differentiated geometric series. The second has a nonzero logarithmic leading term since replacing $1/(2j+1)$ by $1/(2j)$ costs a bounded remainder and $\sum_{j\ge1}\cos(2jx)/j=-\log(2|\sin x|)$. The terms at $\varphi+\varphi_*$ stay bounded near $\varphi_*$. Thus the two kernels are independent on a punctured interval adjoining the bisector. The common factor $\sin(4\varphi)$ is nonzero there. The derivative of $a$ adds only a multiple of the first density.

Choose two fixed smooth arc speeds $f_1,f_2$ supported in this interval, away from its endpoints, for which these two rows are independent. Let $\xi=(\xi_1,\xi_2)$ denote the two small wall parameters on the arc. Then the map
$$
             \xi\longmapsto
          \big(\mathcal D(\xi,0),\ \partial_\lambda\mathcal D(\xi,0)\big)
                                                                    \tag{B.3}
$$
vanishes at zero and has invertible derivative there.

## B3. Kernel stability, rounding and two angular potentials

Here are the facts about kernels and changes of domain used below. All the planar domains have two right-angle arms at the origin, smooth near the distinguished point, and keep the same circular arc near that point. All are in a fixed bounded set. Consider a smooth real potential $V$ small in supremum norm so the Dirichlet energy minus potential is coercive by the enclosing-set Poincaré bound. Near an interior point $Y$ of the unchanged arc use a smooth localized version $K^0$ of
$$
                        \frac{1-|X|^2}{2\pi |X-Y|^2}
$$
in the unit disk, with the cutoff equal to one in a neighborhood of $Y$ and supported in the circular patch. The interior function $(-\Delta-V)K^0$ is in $L^p$ for $1<p<2$ since its only singular part there is $-V K^0$. It defines an $H^{-1}$ input by two-dimensional Sobolev embedding. Subtract its zero-boundary inverse from $K^0$ to obtain $K_V(\cdot,Y)$. For any compactly supported smooth interior test $f$, the zero-boundary solution $w_f$ of $(-\Delta-V)w_f=f$ satisfies
$$
                       \int K_V(\cdot,Y) f=-\partial_\nu w_f(Y).
$$
Indeed integrate the cutoff disk kernel against $-\Delta w_f$ using the disk Poisson identity applied to the product of $w_f$ and the cutoff. The cutoff commutator and potential terms are precisely the interior forcing subtracted above. This proves the representation and its normalization. Positivity follows by the weak maximum principle and the boundary point lemma for $w_f$ when $f\ge0$ is nonzero, and interior positivity by the strong maximum principle. In particular $c[K_V]>0$ in the vertex charts here by the corner barrier of F4.

These kernels depend continuously on $Y$ on a smaller fixed arc in $H^1$ near the vertex, since their displayed singular parts and interior forcings vary continuously in $L^p$ and they vanish away from their patch before applying the inverse. Varying the potential in smooth bounded families and varying the domains smoothly by charts equal to the identity near the pole gives the same continuity, including first potential derivatives and the first and mixed shape derivatives in the smooth controls of B2. This follows by differentiating the pulled-back coercive form and forcing. Near the corner the coefficients and their derivatives then converge by the local quadrant expansion of E as adapted in F1. For clarity, a differentiating parameter can first be complexified in a small chart neighborhood of a fixed smooth domain. The energy estimates on the inverse and the extraction bounds are uniform there, so Cauchy estimates give convergence also for derivatives under locally uniform convergence in the parameter. Equivalently the linear strip recurrence may be differentiated on the fixed chart. Here the coefficient $d$ is always taken with the free $\sin(4\varphi)$ convention of (G.7).

Round the two arc endpoints of the quarter disk symmetrically on successively smaller neighborhoods, inward, keeping the selected speeds and a neighborhood of the pole unchanged. A smooth bend in endpoint charts, tangent to the original curves at its two ends, suffices. The map (B.3) at the symmetric center still vanishes by the exchange of $P,Q$. Its derivative matrix converges to that of B2. To check convergence on these changing domains, use the localized kernel subtraction just described. For the subtracted zero-trace solve, extend by zero into the quarter disk. Energy bounds, compactness and testing on compact interiors give the unique limiting solve, and convergence of energies gives strong $H^1$. The same argument applies to the differentiated solves since shape changes are supported on fixed patches and potentials and their derivatives are bounded. For example use the fixed small control diffeomorphisms on the original planes and their pullbacks, with the shapes unaltered near the rounded corners. The differentiated forcing consists of derivatives of forms on already converging solutions, plus the differentiated kernel forcing, hence converges in the dual norm. The unchanged vertex then gives convergence of the extracted coefficients. Thus fix a symmetric rounding for which the derivative is still invertible. It can be chosen so that the two sides of the resulting meridian are graphs over $S=(P+Q)/\sqrt2$ off the pole. In the transverse coordinate $T'=(Q-P)/\sqrt2$ the original sides are the two signs of $\min(S,\sqrt{1-S^2})$. Round the bends of these graphs while preserving single-valuedness. The two controls avoid the pole and retain this property when small.

Now place this rounded domain with its controls at the local rim scale
$$
                   p=\varepsilon P,\qquad q=\varepsilon Q .
$$
Near the vertex make the two walls exactly $q=h(-p)$ and $p=-h(q)$ with the five-jet polynomial of F1 used as $h$ on both sides of zero. Use a fixed cutoff in the small variables $P,Q$ on the straight parts of the arms, with both changes $O(\varepsilon^2)$ in any fixed smooth norm. The resulting meridian still has the two graphs in $S$ just described. By (F.1), the two angular sectors $i=0,1$ in this cell use the potentials
$$
          V_i=\varepsilon^2\left(b^2+
                    \frac{1/4-i^2}{(1+\varepsilon T')^2}\right).
$$
In computing the corner ratios $\mathcal D_i$ of the two corresponding kernels at $P_*$ the degree-four basis includes the graph correction in (G.7) with its scaled coefficient. In particular the ratio for these scaled variables equals $\varepsilon^2$ times the ratio in $(p,q)$.

Uniformly for $\xi$ in a sufficiently small compact ball and $b$ in a bounded small interval, we have
$$
       \left(\mathcal D_0,\,
                   \frac{\mathcal D_0-\mathcal D_1}{\varepsilon^2}\right)
            \longrightarrow
       \left(\mathcal D(\xi,0),\,\partial_\lambda\mathcal D(\xi,0)\right)
                   \quad(\varepsilon\downarrow0)                 \tag{B.4}
$$
on the fixed rounded reference. Indeed both sectors have the same varied shape. Integrate the derivative of the coefficient ratio in the potential along the segment from $V_1$ to $V_0$ and use
$(V_0-V_1)/\varepsilon^2=(1+\varepsilon T')^{-2}\to1$.
The convergences and derivative continuities follow from the coercive inverse and the corner estimates above. In particular no division by a small error from changing the domain is used.

## B4. A positive real connecting passage and the physical tuning

In normalized coordinates $(S,T')$ open an arc of size $O(\ell)$ about $P_*=(1,0)$ on the outer boundary of the cell, leading to a straight narrow passage $|T'|<\ell$ in the increasing $S$ direction. Here $\ell>0$ is small, unrelated to the moment tests of F5. For example flatten the circular arc by translating $S$ by $1-\sqrt{1-(T')^2}$, attach a smooth outward quarter bend on scale $\ell$ at each side of the passage, and undo the translation. The bend enlarges the chamber outward. The original open cell lies inside the new chamber, and its boundary agrees with that of the chamber except on the opened arc. The two perturbed branches remain graphs over $S$: on the upper branch the flattened $S$ increases as $T'$ decreases through the bend, and undoing the translation only increases $S$ further as $T'$ approaches zero. On the straight part $T'$ is constant. The lower branch has the reflected property at the passage.

At $S$ between $2$ and $4$ join the two sides smoothly to the old rotational central crescent of F2, which in these coordinates already has upper and lower graphs $T'=\pm S+O(\varepsilon^2)$ on that interval. This can be done by a smooth cutoff between the two respective pairs of graphs, keeping strict ordering. The physical meridian radius there is $R_c=1+\varepsilon T'$ and $-X=\varepsilon S$. Thus the passage is annular around the $x$-axis. It does not introduce a boundary crossing or another fluid component. Indeed near the seam the upper graph is the exposed negative-side wall and the lower graph the buried one. Prescribe these graphs for negative $x$, and use their reflections for the corresponding positive-side walls. The two pieces of the single $A$-wall join by the chosen five-jet polynomial on a full smaller neighborhood. At each nonzero axial location in the modified region the two ordered radii are positive, with the same strict ordering as before. The modification is supported over a small axial interval in the old graph chart. It preserves the two solid cores, the connected meridian of the chamber, the topological ball property of the two materials and union, and the same visible seam. In particular the modification can be interpolated with the old radii while preserving ordering and the transverse first jet.

For each such positive-width assembly restore the exact rotational triplet by the two end controls of F2. The central change leaves all its arguments valid: the central piece is still contained in a ball of radius $O(b)$, the limiting triplet is on the same negative sphere, and the convergences follow by the same compactness proof. Use the small root of the contraction in F2, so the chosen parameters and the normalized real meridian modes depend continuously on $\xi$. The isolated one-dimensional radial sectors can be oriented by the same limiting signs. The lifted positivity in the entire downstream part used in F4 is unchanged, since the cap cut is fixed and the downstream volume still tends to zero with the small parameters. These statements hold uniformly for $\xi$ in the fixed small compact ball. For example any sequence failing the required convergence as $\eta\to0$ at fixed $b$ has a subsequence with $\xi$ converging, and the same limiting spherical mode and control argument then applies.

Restrict each positive meridian factor, conjugated by $\sqrt{R_c}$, to the original unopened cell. It solves $(\Delta+V_i)w=0$ there with zero traces except on the small opened arc, where the real boundary values are nonnegative and positive on an open subarc. Its corner ratio is a positive weighted average of the ratios of the kernels with poles on that arc. To justify the assertion, test with arbitrary smooth compactly supported interior functions. Integration against their zero-boundary inverse gives the representation as an integral of $K_{V_i}(\cdot,Y)$ times the trace in boundary measure by the identity of B3. The inverse is smooth near the arc, so this argument only uses a lifting there and zero traces elsewhere. On the vertex neighborhood the representation is also an energy-space integral by the uniform kernel bounds, and both corner coefficients pass through it by linearity and continuity. Divide by the positive leading coefficient. The weights are the product of the trace with the positive kernel leading coefficient. Consequently the true ratio differs from $\mathcal D_i$ for the centered pole by $o(1)$ as $\ell\downarrow0$, uniformly for the indicated parameters at fixed $\varepsilon$. This comparison needs no lower bound on the data escaping through the passage.

Fix the small parameter ball for (B.3) on the rounded reference so that subtracting the image times the inverse derivative at zero maps it into the concentric ball of half its radius. This is possible since the value at zero is zero and the derivative is invertible. The same map built with any sufficiently uniform approximation maps the closed original ball into itself, giving a zero by Brouwer's theorem. First fix $\varepsilon>0$ sufficiently small in (B.4), then $\ell>0$ sufficiently small for the normalized ratios of the actual modes to make the divided pair in (B.4) such an approximation. The factor $\varepsilon^{-2}$ is now just a fixed number. For each sufficiently small $b$ and then sufficiently small $\eta$ this gives a $\xi$ for which both actual fourth coefficients vanish. There is no need to differentiate the small passage transmission with respect to $\xi$.

For these fixed $\varepsilon,\ell$ all uniform arguments in F apply on the compact family of central shapes. In particular the scaled central domains are smooth away from the seam with fixed local charts and depend smoothly on $b^2$ with a uniform $O(b^2)$ change from their static shapes. The isolated static monopole and first angular response have strictly positive leading coefficients by the maximum principle and the sector barrier of O2, uniformly by compactness. Neither argument requires star-shapedness. The background at the origin from the remote pair alone has not changed. Take the normalizing $T_b$ of F for each such isolated shape, held fixed after its selection. The return estimate and normalized inverse proof of F3 are uniform in these parameters. The Harnack chain of F4 within the central piece may use constants depending on the fixed two small cell parameters but is uniform in the remaining compact family. The required central collar in F can be restricted to lie strictly inside the new polynomial vertex chart. The axial tube away from this chart and the four end controls are unchanged. Thus all estimates of F with fixed finite norms are available, with uniform constants chosen before $b,\eta$, and (B.1) holds exactly. This proves the balanced prototype.


# Matching the fourth chamber coefficient as well as the leading pair

## H1. Statement

**Theorem H.** The whole-circle matching in Theorem W can be arranged with the additional exact condition
$$
                              d_Q(\theta)=0
                       \quad\text{on the entire circle},           \tag{H.1}
$$
in the coordinates of (G.7). Consequently, on the same physical geometry the two real pressure components of the true exterior and the two corresponding Dirichlet conormals from the actual even part of the complete chamber triplet agree through order four in the normal distance to the seam on $\Sigma$. The order-six free field coefficients are not prescribed by this result.

We use the balanced prototype B and the uniform estimates of F, including the uniform angular strip for the extracted coefficients. The local expansion is needed through order six here, so increase the fixed finite $K$ of F once if necessary. All finite norms used in this chapter are fixed before the choices of $b$ and $\eta$. In particular the estimates are uniform even though the chosen normalized chamber modes can be large on the remote ball. We start at (B.1), before the iteration of W, and perform one joint iteration.

## H2. Two independent wall motions and their four moments

Use $s>0$ for the coordinate on each ray in the scaled charts, not physical arclength. In the chamber let the two increasing-coordinate face displacements be
$$
     F_I=P+T,\qquad F_\Sigma=P-T,\qquad
       \dot h(-s)=P+T,\qquad \dot h(s)=-P+T .
$$
Here $P,T$ are real even-in-$\theta$ functions supported at $\delta<s<2\delta$. Thus the exterior has the two identical graph displacements $-P+T$. We continue to use the same full triplet correction and basis increment $\dot B=i\mu B$ as in G.

Write $[F]_j=\int s^{-j}F(s,\theta)\,ds$. We prescribe the following moments:
$$
 \begin{array}{c|cccc}
           &4&2&1&0\\ \hline
     P&0&A&0&B_1\\
     T&X&Y&0&D
 \end{array}
 \qquad A=A_1+Y/2,\qquad B_1=B_2+D/2 .                            \tag{H.2}
$$
The profiles exist as actual smooth radial bumps. The functions $s^{-j}$ for $j=4,2,1,0$ are independent on $(1,2)$, and taking their Gram matrix against a positive interior bump gives smooth dual functions $\chi_j$ there. For a prescribed moment of index $j$ use $\delta^{j-1}\chi_j(s/\delta)$ times its amplitude. The largest radial size is $O(\delta^{-1})$ as in G. Thus (G.5) and (G.6) hold with $M_0$ replaced by the sum $M_*$ of the supremum norms of $A_1,B_2,X,Y,D$. We use separate subscripts to distinguish the angular control $B_1$ from the basis matrix $B$.

Set $d=d_Q$ and
$$
           \mathcal B(C_1,V)=L_0(C_1V)/4-V L_0 C_1/12 .
$$
The degree-two extraction of G3 now gives, modulo errors of the same form as (G.3),
$$
 \begin{split}
   \dot c_E&=\frac8\pi\{c_E(A-Y)+\mathcal B(c_E,B_1-D)\},\\
   \dot c_Q&=-\frac8\pi\{c_Q A+\mathcal B(c_Q,B_1)+2dD\}
                                                    +i\mu c_Q .
 \end{split}
$$
In fact the $d$ terms in (G.8) cancel for the $P$ displacement and add for the $T$ displacement. Consequently
$$
 \dot R=\frac{16}\pi\{c A_1+\mathcal B(c,B_2)\}-i\mu c_Q
       -\frac4\pi\{R Y+\mathcal B(R,D)\}+\frac{16}\pi dD
       +\mathcal E_2 .                                           \tag{H.3}
$$
The last two explicit terms contain current mismatches, to be estimated in the iteration. In particular the leading controls for $d$ do not interfere with the degree-two principal solve.

## H3. The fourth singular test

Use just the chamber for this section, with the letter $k$ denoting its common cubic graph coefficient $-1/4$ in scaled units. Its two quartic graph coefficients are opposite, and the quintic coefficients are equal. In (F.1) the term of degree one in the lower operator is antisymmetric under exchanging $p,q$ while the degree-two term is symmetric. Let $e$ denote the coefficient of $\sin(6\varphi)$ in the ordinary homogeneous degree-six polynomial in $W_Q$, in the angular harmonic decomposition on the unit circle. This is a local normalization, and $e$ is extracted from the true chamber field.

There is no logarithm through order six for **any** current chamber pair. To verify this, the data with leading coefficient $c_Q$ and $d=0$ are realized locally to that order by reflecting and negating the exterior polynomial recursion with arbitrary leading data $c_Q$. The two wall polynomials then agree with the chamber wall jets, by the smooth single graph through degree five, and the exterior sixth obstruction vanishes identically as proved in E and the trace calculation. This concerns polynomial solvability, not actual continuation. The additional mode $d r^4\sin(4\varphi)$ has no degree-five effect, and its degree-six contribution can be taken to be
$$
 r^6\left(-\frac{L_0d}{20}\sin(4\varphi)-4 k d\cos(6\varphi)\right).
                                                                    \tag{H.4}
$$
Indeed the radial divisor is $36-16=20$ and the two wall errors are $\pm4 k d$, cancelled by the displayed cosine. The order-six homogeneous freedom is the indicated $e$. Through degree six the contributions independent of $d$ are symmetric in $p,q$ at even degrees and antisymmetric at degree five. This follows directly from the equal cubic and quintic terms, opposite quartic terms, and the parity of the lower operator coefficients. The first free harmonic at six is symmetric too. There is no claim that the actual choice $e$ equals the choice required by the exterior.

For a periodic test $\psi$ take the singular function starting at degree $-4$:
$$
 \begin{split}
   K_{-4}&=r^{-4}\psi\sin(4\varphi),\qquad K_{-3}=0,\\
   K_{-2}&= r^{-2}\left(\frac{L_0\psi}{12}\sin(4\varphi)
                                      -4 k\psi\cos(2\varphi)\right).
 \end{split}                                                       \tag{H.5}
$$
The harmonic correction cancels the opposite order $-2$ traces from the leading term. No free multiple of $r^{-2}\sin(2\varphi)$ is included. Continue as in G3 and P3 to degree two, with zero actual face traces by lifting the remaining errors and then cutting off radially. At degree $-1$ and zero there is no Dirichlet angular kernel. There is no log through degree zero. Under $p,q$ interchange $K_{-4},K_{-2},K_0$ are antisymmetric and $K_{-1}$ symmetric by the same coefficient parities. At degree zero its part of highest angular differential order is exactly
$$
                    \frac{L_0^2\psi}{192}\sin(4\varphi) .           \tag{H.6}
$$
Indeed the source for this term is $-L_0^2\psi\sin(4\varphi)/12$ and the angular divisor is $-16$. The term itself vanishes on both straight rays. All other terms at degree zero, including the boundary correction, involve at most two angular derivatives of $\psi$ with real coefficients.

As in G3, the test has a residual bounded in $L^2$ by a fixed finite norm of $\psi$. The inner cylinder contributes the constant
$$
                          -2\pi\int\psi\,\dot d .
$$
To verify the absence of lower cross terms, take the shape derivative with the basis held fixed for now. Its degree-two and degree-four terms have the form (G.7) with differentiated amplitudes, since the annulus misses the seam for each fixed $\delta$. The leading product of $K_{-4}$ and the degree-two derivative integrates to zero on the straight angular interval by orthogonality. The shifts of the endpoints of order $r^2$ make a vanishing error after multiplication by $r^{-2}$, since both straight angular factors vanish there. At total degree zero the degree-two field term paired with $K_{-2}$ and the symmetric parts at degree four paired with $K_{-4}$ integrate to zero by opposite interchange parities. The only remaining term uses $\sin^2(4\varphi)$ with factor $-8$, giving the displayed constant.

## H4. Face products through the constant term

Form the face products $M_I,M_\Sigma$ of the increasing-coordinate derivatives of $W_Q$ and $K$, times the conormal factor $1+f_s^2+R_c^{-2} f_\theta^2$ for the appropriate graph $f$. Write
$$
                         M_2=\frac23(c_Q L_0\psi-\psi L_0c_Q).
$$
The face expansions are
$$
 \begin{split}
 M_I &=8c_Q\psi\,s^{-4}+(M_2+16d\psi)s^{-2}
                  +A_{-1}s^{-1}+H+J_d+O(s^{1/2}),\\
 M_\Sigma &=-8c_Q\psi\,s^{-4}+(-M_2+16d\psi)s^{-2}
                  +B_{-1}s^{-1}-H+J_d+O(s^{1/2}),\\
 J_d&=\frac43 d L_0\psi-\frac45\psi L_0d .
 \end{split}                                                       \tag{H.7}
$$
The errors use a fixed finite norm of $\psi$. The two terms of order $s^{-1}$ will not be used by (H.2). There is no order $s^{-3}$ since the cubic solution term and the relative first singular correction both vanish and the graph starts at cubic order.

Here $H$ is completely specified as the constant coefficient in $M_I$ using $d=0$ at fixed $c_Q,e$. For explicit computation take $W_Q$ through degree six by the recursive wall trace and equation with those coefficients, and $K$ through degree zero by (H.5) and the same singular recursion. Multiply their $q$ derivatives at $q=h(-p)$, $p=s$, by the metric factor and retain degree zero. To check (H.7), the two leading test derivatives on the first face are $4\psi s^{-5}$ and $(L_0\psi)s^{-3}/3$. They change sign on the second face. Combine with (G.8) and (H.4), using the fact that the derivative of the $\cos(6\varphi)$ term in (H.4) vanishes on both straight rays. This gives the displayed $s^{-4},s^{-2}$ and $J_d$ terms. Corrections from evaluating the derivative of the $d$ harmonic at the cubic graph have relative order four by oddness across the straight face, so do not enter $J_d$. The other degree-zero terms in the two products have opposite signs. Indeed through relative order four an odd change of graph or operator coefficient occurs first at relative order three and cannot pair with an order-one change. The remaining coefficients, including the leading order-four metric correction, preserve the even-degree interchange parities of H3. The angular term of $e$ is symmetric, so it too enters with opposite signs. The remainder bound follows from the degree-six field expansion with remainder of order $6+1/2$ and the singular expansion through zero with all subsequent terms bounded by $O_{\rm ann}(r^{1/2})$.

Define the differential expression $\mathcal H(D;c_Q,e)$ by
$$
                     \int\psi\,\mathcal H(D;c_Q,e)
                                    =\int D H .
$$
This is a finite differential expression obtained by integration by parts on the circle. We need its endpoint behavior. The part of $H$ containing four angular differentiations distributed over $c_Q,\psi$, keeping the indicated $L_0$ operators, is
$$
      \frac{c_Q L_0^2\psi}{24}
               -\frac{(L_0 c_Q)(L_0\psi)}{18}
               +\frac{\psi L_0^2 c_Q}{48}.                         \tag{H.8}
$$

In fact the first term comes from (H.6), the second from the product of the two order-two relative corrections, and the third from the particular degree-six field contribution $r^6 (L_0^2 c_Q)\sin(2\varphi)/(12\cdot32)$. Its radial divisor is $36-4=32$. These particular terms already vanish on the straight rays, so the trace adjustments cost at most two angular derivatives. The remaining degree-zero terms consist of $24e\psi$ and expressions using $c_Q,\psi$ with at most two total angular derivatives and real coefficients. This also follows from the recursion, since using a nonconstant term of the lower operator or a geometry correction consumes additional radial degree without adding angular order.

Let $\omega_Q=\Im(\bar c_Q c_Q')$. At $\theta_*=0,\pi$ and for even $D$ with $D(\theta_*)=0$, we have
$$
       \Im\big(\bar c_Q\,\mathcal H(D;c_Q,e)\big)(\theta_*)
                  =\frac7{36}\,\omega_Q'(\theta_*)D''(\theta_*).
                                                                    \tag{H.9}
$$
Indeed $D'=0$ and $c_Q'=0$ there by parity. In the lower part only a real multiple of $c_Q D''$ may survive, with zero transverse projection. In (H.8) integration by parts yields the terms
$$
       L_0^2(c_QD)/24-L_0(DL_0 c_Q)/18+D L_0^2c_Q/48 .
$$
The terms with $c_Q D^{(4)}$ or constant multiples of $c_QD''$ are again parallel. The coefficient of $c_Q''D''$ is $6/24-1/18=7/36$, proving (H.9). The term with the unknown actual $e$ does not enter that endpoint coefficient.

Use the Green formula with $K$, remembering that the chamber boundary derivative trace of a positive graph displacement is minus that displacement times the increasing-coordinate derivative. The $-2\pi$ normalization above and the two signed products in (H.7) give
$$
 \begin{split}
 \dot d={}&-\frac1\pi\left[
        8c_Q X+\frac23\{L_0(c_QY)-Y L_0c_Q\}
                       +\mathcal H(D;c_Q,e)\right]\\
 &-\frac1\pi\left[16d A+\frac43 L_0(dB_1)-\frac45 B_1 L_0d\right]
                              +i\mu d+\mathcal E_4 .               \tag{H.10}
 \end{split}
$$
The bulk error uses (G.5), the wall error uses the support and size in (H.2), and the order $s^{-1}$ terms have zero moments. Thus both $\mathcal E_2$ and $\mathcal E_4$ satisfy (G.3) with $M_*$ and possibly a larger fixed finite $k_0$. The last basis term in (H.10) has now been included.

## H5. Joint exact iteration

Take the same angular sequence of W3 with $N=N_j$, $M=M_j$, $N'=N_{j+1}$. Put
$$
                             E_*=\|R\|_\infty+\|d\|_\infty .
$$
Truncate all current coefficient data $c_E,c_Q,d,e$ at order $N$. Their tails satisfy (W.6) through every required fixed finite angular order by F6, increasing the fixed extraction order and decreasing the exponential constant if necessary. Use tildes for the truncated quantities. Products, conjugation and real or imaginary parts are continued to the complex angular strip as in W2.

First solve (W.2) for $A_1,B_2,\mu$ instead of $X_1,Y_1,\mu$, with exactly the same right side. This removes $\widetilde R$ in the first two principal terms of (H.3). Next solve
$$
        8\widetilde q X+\frac23\{L_0(\widetilde qY)-Y L_0\widetilde q\}
              +\mathcal H(D;\widetilde q,\widetilde e)
                        =\pi\widetilde d,\qquad
                          \widetilde q=\widetilde c_Q .             \tag{H.11}
$$
For $D$ take $\sin^2\theta(a_*+b_*\cos\theta)$. Its second derivatives at $0,\pi$ are $2(a_*+b_*)$ and $2(a_*-b_*)$, so by (H.9) choose $a_*,b_*$ to solve the two transverse endpoint equations exactly. The coefficients $\widetilde\omega_Q'(\theta_*)$ are bounded away from zero by $C^2$ closeness to $1+i\cos\theta$.

Now solve
$$
        \frac43\widetilde\omega_Q Y'
             =\Im\left(\overline{\widetilde q}
                        [\pi\widetilde d-\mathcal H(D;\widetilde q,\widetilde e)]\right).
$$
The right side vanishes at both endpoints and is even. The Wronskian has only these simple zeros and is odd. The quotient is regular, odd and periodic, hence has zero circle integral and a periodic even primitive. Use $Y(0)=0$. The real part against $\overline{\widetilde q}$ now gives $X$ by division by $8|\widetilde q|^2$. This supplies a real even solution of (H.11), including its endpoints.

All these solved controls are bounded by $C N^{L_0'}E_*$ on a strip of width $a'/N$ for fixed constants $a'>0,L_0'<\infty$. For the first two functions and the scalar this follows from (W.5). For the others all coefficients on the starting strip have at most polynomial bounds in $N$ by their finite bandwidth and the common bounds of F. The truncated $\widetilde d$ has strip bound $C N E_*$. Operations producing $\mathcal H$ are a fixed number of differentiations and products. Division by $\widetilde\omega_Q$ uses the same endpoint factorization as in W2; for the numerator vanishing at an endpoint, factoring out the endpoint variable costs at most a constant times $N$ on a smaller strip by Cauchy's estimate. Integration for $Y$ costs only a bounded length. Subsequent differentiations on smaller strips cost further fixed powers of $N$. This proves the bound and gives (W.7) with $E_*$ and the required finite derivatives for the truncation of all five functions at $M$.

Implement the truncated controls (H.2) with $\delta=N^{-D_0}$, the same basis update and the same actual end retuning as in W3. Their cost in the fixed graph norm and basis norm is at most $C N^L E_*$ for some fixed finite $L$ after fixing $D_0$. Their cost in any fixed $C^r$ norm is bounded by the analogous estimate with a possibly larger finite exponent depending on $r$. The finitely many powers in $N$ for the *angular amplitudes* are independent of $D_0$. Thus $D_0$ can be chosen first to make the sum of both (G.3) errors through frequency $N'$ at most $C N^{-4} E_*$. The terms involving $R,d$ explicitly in (H.3) and on the second line of (H.10) cost at most
$$
                       C N^{L'} E_*^2+C e^{-c_4(\log N)^2}
$$
in that finite sum for some fixed $L',c_4>0$. Indeed the truncated discrepancies with any required derivatives have bounds by fixed powers of $N$ times $E_*$, and the discarded tails are exponentially small in $(\log N)^2$. Each of these explicit terms multiplies a discrepancy or its derivative by a control or its derivative. The same tail estimates justify using the truncated coefficient data to solve the principal equations.

All remaining estimates of W3 now apply to the pair of discrepancies. Specifically the uniform analytic dependence of F provides the genuine quadratic Taylor remainder also for $d$ via E in the chamber. The rotated exact fields in F6 give the new tail beyond $N'$ on both components. Increasing $L$ if necessary gives
$$
           E_{\rm new}\le C\left(e^{-c_5(\log N)^2}
                         +N^{-4}E_*+N^{2L}E_*^2\right).
$$
As in W3 choose the initial $N_0$ and smallness threshold with the fixed uniform constants, then choose $b,\eta$ and the actual balanced reference of B. Its initial $E_*$ is $O(b)$ because (B.1) holds exactly. The iteration remains small, crosses every fixed polynomial decay rate in $N_j$, and converges with summable costs in every fixed smooth norm. Both discrepancies vanish in the same limit by continuity. The physical and full spectral assertions of W persist.

Finally at exact $R=d=0$ the two normalized polynomials related by $W_Q(p,q)=-W_E(-p,q)$ agree through degree four by (G.7). They also agree at degree five since the two boundary traces and differential equations are then the same through this order and there is no degree-five Dirichlet harmonic. Both have no logarithm through degree six by H3. Differentiating and returning to the common physical normal and geodesic distance shows agreement through order four in the two pressures, with remainder $O(s^5)$. This proves H. The next equation concerns the actual free $\sin(6\varphi)$ coefficient in the continued polynomial. Neither its equality nor the degree-ten exterior log equation is imposed by H.


## C2. A real transport equation with one scalar compatibility condition

Let $m=6,10,14,\ldots$, $n=m+4$, $\gamma=m/6$. We use even circle functions for the $J$-symmetric geometry. Put $\omega=\Im(\bar c c')$. This is odd under $\theta\mapsto-\theta$ and by (C.1) has just two zeros, simple at $0,\pi$. For even $F$ define
$$
 \ell_\omega(F)=\operatorname{FP}\int_0^\pi
                           \frac{F}{\omega|\omega|^\gamma}\,d\theta .
                                                                    \tag{C.2}
$$
The finite part subtracts the diverging powers at the two endpoints, using the ordinary distance to each endpoint. An integral value by this convention is equivalent to the constant term after separate cutoffs tend to zero. There are no logarithmic endpoint integrals because $\gamma=1+2j/3$ for $j\in\mathbb N_0$, and an integral $\gamma$ is always odd, while the Taylor indices of the smooth factors at the endpoints are even.

For integer $q>\gamma$ the equation
$$
                      \omega f'-\gamma\omega'f=F                   \tag{C.3}
$$
has an even $C^q$ solution exactly when $\ell_\omega(F)=0$, for $F\in C^q$ even and $\omega\in C^{q+1}$ odd as above. The solution is unique. Indeed on the open interval $(f/|\omega|^\gamma)'=F/(\omega|\omega|^\gamma)$. At the left endpoint $x=\theta$ write $|\omega|=x w(x)$ with $w>0$ even, and $B=F/(\operatorname{sign}(\omega)w^{1+\gamma})$. The unique branch with even regularity there is
$$
 f(x)=w(x)^\gamma\left[
          \sum_{0\le j<q,\ j\ {\rm even}}\frac{B_j x^j}{j-\gamma}
          +\int_0^1 t^{-1-\gamma}\big(B(tx)-P_{q-1}B(tx)\big)\,dt
                              \right] .                             \tag{C.4}
$$
Here $P_{q-1}B$ is the Taylor polynomial and $B_j$ its coefficients. After $l\le q$ derivatives the differentiated remainder is bounded by a constant times $\|B\|_{C^q} t^q x^{q-l}$ before multiplication by $t^{-1-\gamma}$. Thus the solution is bounded in $C^q$. The other homogeneous branch, a nonzero multiple of $|\omega|^\gamma$, has no even $C^q$ extension. At the right endpoint use $x=\pi-\theta$ and a reversed sign for $B$. Agreement of the two primitives is exactly (C.2) equal to zero.

These operations are real analytic in the stated norms locally, by the formulas, bounded division of odd functions by the endpoint variable with loss of one derivative, and smooth pointwise powers of positive functions. To define an analytic solution map for general right sides, choose a smooth nonnegative nonzero $\eta$ compactly supported in $(0,\pi)$, extended evenly to the circle. Apply (C.4) and the interior primitive to
$$
                F-\eta\,\ell_\omega(F)/\ell_\omega(\eta) .
$$
Denote the result by $\mathcal S_\omega F$. This map is consistent as $q$ increases, by uniqueness of the even solution for the corrected right side.

# Starting the sixth-degree comparison and the degree-ten exterior test

## J1. Normalizations and the small-frequency limit

Use the scaled variables of F, the fourth coefficient of G, and the harmonic coefficient of H3 at degree six. Write $e_E,e_Q$ for the coefficients of $r^6\sin(6\varphi)$ in the respective normalized fields, taking the other particular terms with no such harmonic. They are defined independently of whether the two amplitudes $c_E,c_Q$ agree. If $c_E=c_Q$ and $d_Q=0$, continuation of the ordinary polynomials at degree six requires $e_E=e_Q$. Indeed negating and reflecting as in W4 preserves the sign of this sine harmonic.

Let $T$ denote the degree-ten exterior obstruction, taking the coefficient in the **scaled** positive coordinate $u$ of F and using the normalized real pair. By real linearity $T=0$ is precisely the physical exterior test. Write $h_j$ for the coefficients in this scaled graph. In the present proof $h_6=0$ and we vary $h_7,h_9$, with $h_8$ immaterial. The trace calculation gives the direct variation
$$
      2c_E g+\Lambda(f;c_E),\qquad
      \Lambda(f;c_E)=L_0(c_E f)/18-f L_0c_E/6,
      \quad L_0=b^2+1/4+\partial_\theta^2,                         \tag{J.1}
$$
for $\Delta h_7=f,\Delta h_9=g$ at fixed actual free data. In terms of the two amplitudes $c_E,e_E$, $T$ is a linear differential expression in these data for fixed graph. In the trace calculation the scaled free center coefficient at degree six equals $-e_E$ plus a fixed differential expression in $c_E$ since $\sin(6\pi/4)=-1$. Its multiplier in $T$ is $-4b^2/105$ by (T3) after rescaling. In particular this multiplier vanishes at $b=0$.

At $b=0$ with **constant** $h_7=f_0,h_9=g_0$, one has
$$
            T=C_4\, c_E^{(4)}+C_2(f_0)c_E''+C_0(f_0,g_0)c_E ,
              \qquad C_4=1/(32\cdot405)\ne0.                     \tag{J.2}
$$
Here the value of $C_4$ is the coefficient in the trace formula with $32T$ and $H_j=(\sqrt2)^{j-1} h_j$ in model-scaled variables. Formula (J.1) shows the slope of $C_2$ in $f_0$ is $-1/9$ and that of $C_0$ in $g_0$ is $2$. Fix $f_0,g_0$ by $C_2=C_4$ and $C_0=0$. Then
$$
        T=C_4(\partial_\theta^4+\partial_\theta^2)c_E               \tag{J.3}
$$
at this static reference, annihilating $1+i\cos\theta$. We use (J.3) for a derivative at the reference, without setting the wave number to zero in the final exterior problem.

We record a refinement of F3 for a compact smooth rotational family of scaled central bodies, with the same end construction. On the isolated scaled central body at $b=0$ let $E_i$ be the ratio of the degree-six harmonic to the leading coefficient of the two positive meridian factors of the static constant and transverse dipole solutions of O2, $i=0,1$. The cosine factor is removed in order one. Then, with the same normalization by the disconnected mean and first cosine as in F3,
$$
         c_E=1+i\cos\theta+O(b),\qquad
         e_E=E_0+i E_1\cos\theta+O(b).                            \tag{J.4}
$$
The estimates are in every prescribed fixed finite angular norm, first on the disconnected configuration and then on the actual base for sufficiently small $\eta$ depending on $b$. Here the static body is taken at the limiting scaled shape at $b=0$. In the families used below the chart change is $O(b^2)$ in each fixed norm, including the small change in the quintic coefficient.

To prove the second formula, work in fixed charts at $b=0$, absorbing this $O(b^2)$ change by the local analytic estimates, and examine the entire outgoing response on the scaled central collar through first order before normalization. The physical incident from the remote two-ball background has the form $C+bD_z Z_*+O(b^2)$ there, $Z_*$ the scaled axial coordinate of incidence. By O3 the return contributes an $O(b)$ constant and an $O(b^2)$ variation. At fixed scaled shape the interior equation has no first derivative in $b$ at zero. The spherical radiation multiplier derivative at zero is supported on the constant spherical harmonic: in O2 the linear coefficient of $P_l$ for $l\ge1$ is $-i$, cancelling the derivative of the exponential factor. Thus the derivative of the constant-input solution has constant right side on that sphere in the truncated boundary condition and zero wall trace. It is a scalar multiple of the static constant-input field by uniqueness, since the static input constant has nonzero constant forcing there. Accordingly the total through order one is a scalar multiple $C+O(b)$ of the static monopole solution plus $bD_z$ times the static transverse dipole solution, with $O(b^2)$ remainder in local energy and the extracted fixed orders by E. This applies with bounded regular incident returns by the same linear estimates. Using the mean and first cosine to define $T_b$ and $\|T_b\|=O(1/b)$ gives (J.4). At fixed $b$ use the convergence on unchanged central collars in F3 to pass to the connected base within the stated error. This proof uses the whole pure-wave background, including its return.

## J2. A symmetric radial pulse inside the balanced prototype

Keep the meridian construction of B on the fixed small cell scale $\varepsilon$, with the two arc controls $\xi$ in their small compact ball. The meridian passage width $\ell$ will be taken small later. Inside a still smaller scaled collar of the vertex, use the rotational displacement
$$
 \Delta h(-s)=F(s),\qquad \Delta h(s)=-F(s),\qquad
 F(s)=\sigma^5\chi_6(s/\sigma)X+\sigma^3\chi_4(s/\sigma)Y,
                       \quad s>0 .                               \tag{J.5}
$$
Here $X,Y$ are real scalars in a fixed bounded set, and the two smooth profiles supported in $(1,2)$ are dual to $s^{-6},s^{-4}$ in that order. Thus $\int s^{-6}F=X$ and $\int s^{-4}F=Y$. Use $\sigma$ small compared to the fixed cell size. The chamber is shrunk equally in both transverse graph coordinates and the exterior expanded equally.

We compare two pairs of normalized scalar problems separately for $i=0,1$.

* The exterior factors are those defining $E_i$ in J1 in the isolated scaled static domain.
* The interior factors are the Poisson kernels on the **unopened** cell of B at $b=0$, at the centered pole, with their scaled potentials $(1/4-i^2)/R_c^2$ in $(p,q)$ units. All ratios in J2 use the $(p,q)$ units, so a fourth ratio computed in B3 variables is divided by $\varepsilon^2$ and a sixth ratio by $\varepsilon^4$.

In each case divide the original factor by its positive leading coefficient. In the newly perturbed solution divide again by its own new leading coefficient. In these conventions (J.5) has the following effects on the sixth ratios, with $L_i=1/4-i^2$:
$$
 \begin{split}
    \Delta E_i&= \frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1),\\
    \Delta e_{Q,i}^{\rm cell}
             &=-\frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1).
 \end{split}                                                       \tag{J.6}
$$
The constant $\kappa_*$ is real and the same in both lines and both orders. Each fourth ratio changes by $o(1)$. Both comparison problems here use the limiting shape at $b=0$, including its vanishing quintic coefficient.

To prove (J.6), first note that the unperturbed normalized local norms in a fixed vertex neighborhood are uniformly bounded, even as $\ell$ decreases. For the cell this follows from B3 at fixed $\varepsilon$ by compactness. For the exterior the static monopole and transverse dipole factors are positive by O2. One can use the proof in the final three paragraphs of F4 locally. For the dipole divide by the scaled cylindrical radius before lifting, which is harmless on this patch. The collar and a smaller reference point for this estimate can be chosen independently of the passage width, as can the local sector barrier giving the lower bound on the leading coefficient in terms of the reference value. Thus E bounds the needed coefficients, including $E_i$, uniformly. The cutoff near the vertex will be chosen inside the fixed polynomial arm portions before the deformations (J.5).

The inverse for a compactly supported perturbation of the exterior static problem has uniform local energy bounds as well. For the difference field use the whole-space Dirichlet integral and the closure of smooth compactly supported exterior functions, extending by zero for the Sobolev bound of the local $L^2$ norm. The form is coercive with this norm regardless of the outer shape, and the data from the graph variation are supported in the fixed patch. This works for each angular factor by rotational invariance. For the cell use the coercive inverse of B3 after subtracting the singular part supported away from the perturbation, with fixed nonzero kernel normalization. Hence the estimates (P.5)–(P.7) apply with $m=6$, $\delta=\sigma$ and with constants uniform in the parameters just discussed. For precision, the norm of the local graph derivative is $O(\sigma^2)$, so on the complex disk of radius $c\sigma^{-2}$ the pulled-back operator difference is small in the energy form norm, and the changed form on the unperturbed normalized field has dual norm $O(\sigma^2)$. The substitution and scaled regularity proof of P2 is unchanged, with the separate two quadrant walls in the cell. No angular estimates are needed beyond the fixed two sectors. The inner expansions through degree six are ordinary polynomials by H3. It follows that at field degree $l=2,4,6$ the Taylor coefficients of order $j\ge1$ in a scalar parameter multiplying (J.5) are bounded by
$$
                          C\sigma^{2-l}(C'\sigma^2)^j .
$$
In particular the new leading coefficient is $1+O(\sigma^2)$. At degree four it remains to show that the linear term tends to zero. Use (H.5) and its face formula, with $\psi=1$ after removing each fixed angular factor, using the corresponding scalar $L_i$. The leading singular densities are opposite, so cancel on the equally displaced faces. All remaining densities are $O(s^{-2})$ on the support, and their integrals against $F$ are $O(\sigma^2)$. The bulk term is $O(\sigma^4)$ by the Eulerian form of (P.5). The same proof applies with the exterior wall coefficient or one can use the exact symmetry there.

For $e$ use the singular test beginning
$$
   r^{-6}\sin(6\varphi)+
    r^{-4}\left(\frac{L_i}{20}\sin(6\varphi)-6k\cos(4\varphi)\right),
$$
where $k$ denotes the common cubic coefficient in the relevant quadrant. Continue by P3 with separate wall corrections, lifting and cutting off as in G3. Indeed the order $-4$ trace error of the first term is $6k$ on each ray, cancelled by the displayed cosine. Both leading derivatives are $6s^{-7}$. As in (P.9) the inner constant from $e$ is $-3\pi$ times its change. The other constants pair only lower changes, already $o(1)$. On multiplying the increasing-coordinate derivatives with the conormal graph factor on each arm, the leading density is $12s^{-6}$, followed by zero at $s^{-5}$ and by
$$
                          (3L_i/5-L_i\ \pm24d)s^{-4}
$$
at the next order by (G.8). The $d$ terms cancel. The remaining densities are $O(s^{-3}(1+|\log s|)^k)$ for some fixed power here. With the two opposite domain signs of (J.5), Green's formula gives exactly the two linear terms in (J.6), up to $o(1)$.

The only other nonvanishing term can be the quadratic one at degree six. As in P4, in the meridian scaled by $\sigma$ the first Eulerian variation divided by $\sigma^4$ converges on the annulus to $\pm Y$ times the unique finite-energy harmonic function on the quadrant with traces $-2s\chi_4(s)$ on both rays, the sign being that of the graph motion. The $X$ term is smaller by $\sigma^2$. For any sequence of parameters compactness on scaled annuli follows by the same energy and smooth estimates, with uniqueness by the logarithmic strip argument, so convergence is uniform. Formula (P.6) for the second coefficient now gives the same limiting scaled trace on both domains and in both orders, since the sign occurs twice. The term containing the second field derivative is smaller because the order-two field is $2pq$ and has zero second derivative in the displacement coordinate. Only the $6s^{-7}$ leading singular test derivative survives. This proves the common real multiple $\kappa_*Y^2$. Terms of order at least three vanish by the coefficient bound above, and division by the slightly altered leading coefficients changes the bounded resulting ratios by $o(1)$. This proves (J.6).

## J3. Simultaneous initial smallness, with exact triplet

Also add the rotational displacement
$$
              \zeta(u/\tau)(f_0u^7+g_0u^9)
$$
on both signs of the graph variable, with $\zeta$ smooth, supported on $(-1,1)$ and equal to one near zero. This gives the desired exact jets of J1. The change of all ratios through degree six is $o(1)$ for fixed $\sigma$ as $\tau\downarrow0$, uniformly on the same families. Indeed the graph change has $C^6$ norm $O(\tau)$ and the local chart and energy estimates used above, followed by E with $N=6$, give the claimed continuity. One can keep the annulus (J.5) outside this new collar. The comparison in the exterior remains uniform as $\ell$ decreases by the same local estimates and static coercivity. With $\sigma,\tau$ sufficiently small the displacements preserve the graph properties of B4. Their sizes divided by the distance to the seam and their first derivatives are uniformly small. Each is rotational. Retain the identical formulas at positive $b$, with the original polynomial through degree five from F1.

Here are the simultaneous parameter choices. Use the pair of divided fourth ratios in (B.4) for the **true** two chamber sectors. Use as the other pair the difference of the two **static** exterior ratios $E_i$ on the perturbed limiting shapes and the corresponding **actual** chamber ratios $e_{Q,i}$ in $(p,q)$ units. In all four entries the chamber sectors are on the triplet corrected by the two end controls, and the ratios are continuous in $(\xi,X,Y)$ by F2, F4 and B4. The static shaped exterior used in these entries need not include the corrected far ends. Their physical effect on the normalization has already been taken into account in (J.4).

Choose the compact ball of $\xi$ and then $\varepsilon>0$ as in B4, allowing strict margins for the self-map there. At fixed $\varepsilon$ the unperturbed centered kernel ratios and the unperturbed static exterior ratios are uniformly bounded by J2 independently of $\ell$. Put
$$
                    \mathcal L(X,Y)_i=\frac{16}{\pi}(X-L_iY/30).
$$
This map is invertible since $L_0-L_1=1$ in the scalar notation of J2. Choose the closed ball for $(X,Y)$ large enough that applying $\mathcal L^{-1}$ to the unperturbed ratio differences plus any error of size at most one lands strictly inside it. Next choose $\sigma$ and then $\tau$ small. By (J.6) and its fourth-order estimate, the pair of centered fourth data stays within the strict error margin of B4 and the static exterior minus centered kernel sixth difference differs from its unperturbed value plus $\mathcal L(X,Y)$ by less than $1/3$. Here the unperturbed values are evaluated at the same $\xi,\ell$, and the fixed powers of $\varepsilon$ in the fourth pair do not affect the choices.

Fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and finally $\eta>0$ sufficiently small depending on $b$. The actual chamber ratios approximate those of the comparison kernels uniformly on the two compact balls. Indeed on the unopened cell B4 expresses **both** ratios as weighted averages over the small arc, and B3 gives uniform continuity in the pole for the compact family with $\varepsilon,\sigma,\tau$ fixed. The change of the centered kernel ratios from $b=0$ is uniformly small by continuity in shape and potential. The physical inputs are positive on the passage by F4 with the small cap cut as before. Hence the two prescribed error margins hold with the true chamber ratios. Subtract from $(\xi,X,Y)$ the two actual residual pairs multiplied respectively by the inverse derivative of (B.3) and by $\mathcal L^{-1}$. This continuous map takes the product of closed balls into itself. A fixed point gives
$$
             d_Q=0,\qquad c_Q=1+i\cos\theta,\qquad
                          e_Q=E_0+iE_1\cos\theta .                \tag{J.7}
$$
The two sector amplitudes here are normalized afresh as in F4 before freezing the reference moments and choosing the initial identity basis.

All newly selected shape parameters other than $b,\eta$ lie in compact sets, with the three additional scales fixed strictly positive. Consequently all estimates of F hold uniformly in the same sense as in the last paragraph of B4. In particular for each prescribed finite set of angular orders we obtain on these starting configurations
$$
      \|c_E-c_Q\|+\|d_Q\|+\|e_E-e_Q\|+\|T\|=O(b) .                \tag{J.8}
$$
This uses (J.4), (J.7) and (J.3), with the remaining coefficients in the tenth trace bounded and smooth in $b^2$. The small-frequency comparison establishes a uniform starting estimate for actual **positive** $b$ with the original physical wave number one. The desired zeros of the four entries require a further nonrotational, physical iteration.


# Actual pressure alignment through degree six and simultaneous vanishing of the tenth exterior obstruction

## J4. Claim and the enlarged moment table

**Theorem J.** One can obtain the physical assertions of Theorem H on one and the same finite $J$-symmetric geometry, together with
$$
                  e_E=e_Q,\qquad T=0
                             \quad\text{on }S^1.                   \tag{J.9}
$$
Use the precise normalization in J1. The two physical conormals in each phase then agree through degree six in the distance to the seam, and the true exterior expansion has no logarithm through degree ten. The graph has the same five-jet as in F1, with possibly changed seventh and ninth jets. This statement does not impose the next free chamber harmonic, or the interior-face conditions needed for a zero of the Robin loss.

We give the proof as a single iteration starting with J3. In F1 take the norm order $K$ sufficiently large for the fixed extractions and formulas below. In the space $\mathcal X$ allow changes with zero jets through **six** instead of $K$, keeping the same $C^K$ norm. The graph pullbacks, smallness estimates and the rotated analytic bounds of F5–F6 hold without the extra vanishing conditions. Indeed their form estimates use only the small first derivatives and the fixed leading geometry. For coefficient estimates we use E in the quadrant formulation of F1 through degree eight, permitting logs, with a fixed finite number of angular derivatives. The trace formula J1 is then an analytic function of these data and two additional graph jets. The usual basis and end correction will be made for every graph change. Retain $h_6=0$ throughout, with all functions even in $\theta$.

Use $R=c_E-c_Q,\ d=d_Q,\ S=e_E-e_Q$ and the actual $T$ of J1. The symbol $T_{\rm a}$ below denotes the antisymmetric displacement called $T$ in H2. Introduce the enlarged table with $P,T_{\rm a}$ having exactly the displacement meanings in H2:
$$
 \begin{array}{c|rrrrrr}
              j&6&4&3&2&1&0\\ \hline
        [P]_j      &X_6&Y_6&0&A&0&B_1\\
        [T_{\rm a}]_j&0&X&0&Y&t_1\cos(3\theta)&D .
 \end{array}                                                       \tag{J.10}
$$
Here $A=A_1+Y/2,\ B_1=B_2+D/2$. In addition the moments against $\log s$ are set to zero. Smooth dual profiles on $(1,2)$ exist by linear independence of the listed powers and the logarithm. Use the construction in H2 and add a multiple of the log dual, scaled by $\delta^{-1}$, of amplitude $-(\log\delta)$ times the prescribed zeroth moment. This realizes the absolute log moment exactly on $(\delta,2\delta)$. The maximal size is now at most $C\delta^{-1}(1+|\log\delta|)M_*$, where $M_*$ is the sum of the amplitude supremum norms, including the scalar $|t_1|$.

In what follows a weak error means a quantity bounded on Fourier character $l$ by
$$
                   C (1+|l|)^k\delta^{1/3}M_*                    \tag{J.11}
$$
for some fixed finite $k$. It includes errors multiplied by fixed-order differential operators with uniformly bounded sufficiently smooth coefficients, by testing on the adjoint applied to the character. Estimates G2 and H4 apply with the additional logarithmic factor, absorbed into (J.11). In using the face expansions one may first take one extra radial degree if necessary, so all terms of positive degree with fixed log powers are $O(s^{1/2})$.

The individual $c$ equations preceding (H.3), (H.3) itself and (H.10) hold with weak errors also for (J.10). The additional index $6$ is absent from those products. Index $4$ for $P$ cancels by the opposite coefficients in (H.7). At index $1$ in (H.7) one has $A_{-1}=B_{-1}$. Indeed this uses only the degree-five field against the leading test, the degree-two field against the degree $-1$ test, and possible face evaluation corrections. Under exchange of the two arms the degree-five field is antisymmetric, the leading test antisymmetric, the degree-two field symmetric and the degree $-1$ test symmetric. The asymmetry of the weight at this order is already included in those recursions. The graph correction to an increasing-coordinate derivative of a leading harmonic starts at relative order four, and there is no relative first correction to pair with a second one. The conormal factor likewise starts changing at relative order four. Thus opposite displacements at index $1$ cancel from $d$. These facts justify the two earlier solves without assuming that $d$ is zero in the iteration.

## J5. The sixth extraction on both sides

We specify a finite linear expression for the individual changes of $e_E,e_Q$, modulo (J.11). This also specifies the terms of these responses used in the tenth exterior equation. In each quadrant take the singular function
$$
 K_6=r^{-6}\psi\sin(6\varphi)+r^{-4}
       \left((L_0\psi)\sin(6\varphi)/20-6k\psi\cos(4\varphi)\right)+\cdots ,
                                                                    \tag{J.12}
$$
where $k$ is the common cubic graph coefficient in this quadrant. Continue through degree two by the separate-trace recursion of G3, setting the free sine harmonic at each later resonance equal to zero, using the angular harmonic convention for trigonometric polynomials. More generally if a particular solution is not trigonometric, one can use zero orthogonal projection on the angular kernel after subtracting a fixed endpoint lift. Use the polynomial convention whenever trigonometric. In the applications through degree zero one may equivalently use the construction below. Subtract the exact residual face traces as in G3 and cut off. The $L^2$ residual estimate is uniform with finitely many derivatives of $\psi$.

There is no logarithm through degree zero in (J.12). The cubic graph gives the displayed $-4$ term and there is no $-5$ term. The only remaining possible resonance through zero is at $-2$. Its possible log is a multiple of $r^{-2}\log r\sin(2\varphi)$. Pair the test by Green's identity with a local field polynomial through degree six having arbitrary smooth leading datum $c$, constructed as in H3. Its equation error is $O(r^5)$ and its two traces are $O(r^7)$, so all bulk and side integrals have limits at the vertex. The only log at power zero in the inner cylinder pairing is then a nonzero constant times the integral of $c$ against this multiple. Hence the multiple vanishes identically.

For clarity one can make a fixed smooth linear choice at all these orders without any piecewise convention. The negative orders in the **exterior** are Laurent polynomials in $z=p+iq,\bar z$ with coefficients differential in $\theta$. To see this start with pure powers $z^{-6},\bar z^{-6}$ and invert monomials by raising both exponents by one and dividing by their product times four. Through relative degree five, each term starting from a pure negative power at a lower step keeps its negative exponent strictly negative after these operations. In fact a starting total degree $-a$ has at most $a-1$ degrees left to add, and all exponent increments are nonnegative. The argument includes pure negative harmonic corrections. The particular terms therefore exist, and are symmetric under $p,q$ interchange. The trace corrections use symmetric homogeneous harmonics of each degree with equal traces, except when the residual is already zero at a resonance. Choose no free sine at such a resonance. Through degree $-1$ the chamber test can be chosen by negating and reflecting this exterior Laurent polynomial in $p$. The wall jets on its two sides give the reflected equations through those degrees. This prescription gives (J.12) in the chamber and fixes the lower resonant choices smoothly. At degree zero and beyond use the linear angular solve with endpoint lifts and a fixed kernel convention. We use these choices below.

Here is the precise response algorithm. Set the basis speed to zero during the following Green pairing.

1. Form the face products of the increasing-coordinate derivatives of $W$ and $K_6$, times $1+f_s^2+R_c^{-2}f_\theta^2$ on the corresponding graph. Denote them by $M_i^E,M_i^Q$, with the two faces indexed by $i$. Use the field data through degree eight, test data through degree zero, and all current graph coefficients contributing through the constant product term. Retain every nonpositive power of $s$, including its logarithmic part. The possible field log at degree eight is at most first power by H3 and the next simple resonance. Thus these are only the moments listed in (J.10), including $\log s$. There is no $s^{-5}$ term.
2. For each quadrant sum the two integrated products against the following displacements with the indicated signs:
$$
     E:\ (P-T_{\rm a}, P-T_{\rm a}),\qquad
     Q:\ (-P-T_{\rm a},-P+T_{\rm a})\quad (I,\Sigma).
$$
Here the signs include the Dirichlet differentiation. Integrate by parts in $\theta$ to pair against $\psi$.
3. Add the constant term of the inner cylinder integral
$$
        \int\!\int (Y\,\partial_r K_6-K_6\,\partial_r Y)\,r\,d\varphi\,d\theta
$$
using the two actual angular endpoints expanded at small $r$. In this instruction $Y$ denotes the differentiated **field**, computed through degree six by (G.7) and H3, with differentiated $c,d$ taken from the individual H2 formulas and (H.10) at $\mu=0$, omitting weak errors. Set its free sixth harmonic to zero for this calculation. Only graph jets through degree five are needed in this instruction, since the most singular product has power $-4$. The $c,d$ data enter by finite differential expressions.
4. Divide the resulting function paired against $\psi$ by $3\pi$. Finally add $i\mu e_Q$ to the chamber response only.

Indeed the omitted inner harmonic contributes exactly $-3\pi\int\psi\,\dot e$. The lower changes used in step 3 differ from the actual ones by weak errors, giving weak errors again. The bulk is bounded by G2 and the residual estimate, and the omitted positive-power terms on the annulus contribute at most (J.11). All endpoint and trace expansions here use bounded finite derivatives by F1. This proves the algorithm on actual varied fields including end retuning, without an unknown matching term at the current sixth order.

In particular the additional moments $X_6,Y_6$ enter the derivative of $S$ by
$$
    \frac4{3\pi}\left(12c X_6+\frac35 L_0(cY_6)-Y_6 L_0c\right),
                    \qquad c=(c_E+c_Q)/2 .                       \tag{J.13}
$$
They do not affect the inner lower terms. The face calculation is exactly that of J2 with $c$ restored, taking $\psi$ arbitrary and averaging over the two quadrants with opposite domain signs. The $d$ terms cancel. Projecting the expression in parentheses against $\bar c$ by imaginary part gives
$$
          \frac65(\omega Y_6'-\omega'Y_6/3),\qquad
                          \omega=\Im(\bar c c').
$$
The range on real even functions therefore has one scalar condition, (C.2) with $\gamma=1/3$, by the proof of C2 verbatim for this nonintegral exponent. We next show that the $t_1$ direction supplies the missing scalar.

## J6. A scalar missed by the principal sixth transport

Compute at the reference data $b=0,\ c_E=c_Q=1+i\cos\theta,\ d=0$. These are reference *coefficients* of the linear response, to be used by continuity on the actual configurations. No restriction on $e_E,e_Q$ is needed for this calculation. The $s^{-1}$ product, at relative order five in J5, is independent of the sixth free field harmonic, since the relative first corrections are zero and the homogeneous sixth harmonic creates no degree-seven term. It uses only the graph through degree six, with $h_6=0$.

Denote the relative order five exterior density by $M_5^E$, common to its two faces. On $\Sigma$ the chamber density at this order is $M_5^E$ and on $I$ it is $-M_5^E$. Indeed we can use zero sixth free harmonic on both sides for this coefficient. Then the field polynomials through degree seven are negatives of one another after $p$ reflection, by H3 and the nonresonant seventh equation. The tests are so related through degree $-1$ by J5. On $\Sigma$ reflection leaves the face parameter unchanged. On $I$ it evaluates the exterior Laurent density at $-s$, changing the sign of the $s^{-1}$ coefficient. Thus the $t_1$ derivative of $S$ paired against $\psi$ is
$$
                       -\frac4{3\pi}\int\cos(3\theta) M_5^E .
                                                                    \tag{J.14}
$$
There is no inner lower change for this control by J4.

We give reproducible exact arithmetic for (J.14). Use $P=p/\sqrt2,\ Q=q/\sqrt2,\ z=P+iQ$, and in these coordinates start the regular field and singular test with respective coefficient one at degrees $2,-6$ for their positive angular sines. The scaled graph divided by $P$ is
$$
                          H=P^2/2-P^3/48+O(P^6)
$$
at this reference. For angular Fourier order $j$ the lower operator is $2(1/4-j^2)(1+P+Q)^{-2}$. For either starting degree $a=2,-6$, form each homogeneous term $V_n$ up to $a+5$ as follows.

* Invert the source
$$
       -\sum_{r=0}^{n-a-2}2(1/4-j^2)(-1)^r(r+1)
                                          (P+Q)^r V_{n-2-r}
$$
by replacing $z^d\bar z^e$ with $z^{d+1}\bar z^{e+1}/(4(d+1)(e+1))$. At these degrees the denominators are nonzero as in J5.
* Subtract the order $n$ trace coefficient of the partial sum at $Q=PH$ times
$$
               \frac{\Re z^n+\Re(i\bar z)^n}{1+\cos(n\pi/2)}
$$
when the denominator is nonzero. When it is zero the trace vanishes, and use zero additional harmonic.

For input order $j$ and test order $l$ write $a_{j,l}$ for the coefficient at relative order five of the resulting product of $Q$ derivatives on the graph times $1+((PH)')^2$. This convention removes a common factor $2^{-5/2}$ from the corresponding physical scaled coefficient. Indeed the two fields contribute factors $2$ and $2^{-3}$ from their respective leading homogeneous normalizations, the two derivatives another $2^{-1}$, and $P^{-1}=\sqrt2\,s^{-1}$. The recurrence yields
$$
                    a_{1,2}-a_{0,3}=14/15,\qquad
                    a_{1,4}-a_{0,3}=-472/15.                       \tag{J.15}
$$
The accompanying standard-library script [outer-rim-lattice.py](outer-rim-lattice.py) implements these finite sums with rational pairs for Gaussian rationals. To reproduce its trace operation by hand, use $z^d\bar z^e=P^{d+e}(1+iH)^d(1-iH)^e$ and retain the binomial factors only through $H^2$ at relative order five.

In the imaginary projection against $1-i\cos\theta$, omitting the common factors $-4/(3\pi)$ and $2^{-5/2}$, the result is
$$
     \tfrac12[(a_{1,2}-a_{0,3})\cos(2\theta)
                       +(a_{1,4}-a_{0,3})\cos(4\theta)] .
$$
Indeed the imaginary input is $\cos\theta$ and the real input one, with the test-side derivatives transferred onto the products. Here $\omega=-\sin\theta$. Let $\ell$ denote the functional (C.2) for $\gamma=1/3$. Applying it to the transport of $\cos(n\theta)$ for $n=1,3$ shows
$$
       \ell(\cos 2\theta)=2\ell(1),\qquad
       \ell(\cos4\theta)=\tfrac54\ell(\cos2\theta).
$$
In fact the transport gives $(n+\gamma)\cos((n-1)\theta)/2-(n-\gamma)\cos((n+1)\theta)/2$. Also $\ell(1)\ne0$ since $\ell(\sin^2\theta)$ is an ordinary nonzero integral. Thus the displayed projected density has period $-(192/5)\ell(1)\ne0$. The choice $\cos\theta$ in place of $\cos 3\theta$ would fail this test.

The nonzero scalar persists under small perturbations in sufficiently high fixed angular norms of the lower data and for small positive $b$. This follows directly from J5 and (C.4) with $\gamma=1/3$, which also gives continuity of the finite part by subtracting the constant terms of the integrand after factoring out the endpoint singularities. At general current data the $t_1$ response is computed by the full J5 prescription. In particular no rotational or artificial standing-wave hypothesis is made on that data.

## J7. Supplying the missing scalar of the tenth test uniformly

The eighth and higher true coefficients are not external knobs in computing $T$. A direct jet control will change $T$ via (J.1), and the annular controls via the actual changes of $c_E,e_E$. Write this latter derivative as
$$
                   T_{\rm a}'=T_c\dot c_E+T_e\dot e_E ,
$$
using the individual H2 and J5 formulas with weak errors suppressed. Here $T_c,T_e$ are exactly the linear operators specified in J1 for fixed current graph coefficients. The direct transverse variation is $(\omega_E f'-\omega_E'f)/9$, where $\omega_E=\Im(\bar c_E c_E')$. Thus (C.2) with exponent one leaves one scalar again. Using $T_e$ alone would lose uniformity since it vanishes as $b\to0$. We instead use a free direction of the earlier $D$ control.

Work at the same reference as J6 with
$$
 c=1+i u,\quad u=\cos\theta,\quad \omega=u'=-\sin\theta,\quad
            e_Q=E_0+i E_1 u
$$
for arbitrary bounded real $E_0,E_1$, and take $h_7=f_0,h_9=g_0$ as in J1. We calculate a homogeneous direction of the principal solves of W2, H5 and J5–J6. Choose $A_1=B_2=\mu=0$. First take an arbitrary real smooth $D$ compactly supported inside $(0,\pi)$ and extend evenly. It contributes nothing at the two endpoints in (H.9). Choose $Y(0)=0$ and $X,Y$ from (H.11) with zero right side. Thus
$$
  Y'=-\tfrac18D'''-\tfrac7{48}\cot\theta\,D''
                               +aD'+b_*\cot\theta\,D                \tag{J.16}
$$
with bounded real constants $a,b_*$. Indeed (H.8) gives
$$
 \Im(\bar c\,\mathcal H)=\omega D'''/6+(7/36)\omega'D''
                                +a_1\omega D'+a_2\omega'D .
$$
The first two terms follow by differentiating the three products following (H.9). Every remaining term has the indicated lower form: the other operators have constant real coefficients in this angular model and use even total angular derivative order at most two, except for the multiple $24e_QD$ whose transverse part is a constant times $uD$. Solving $(4/3)\omega Y'+\Im(\bar c\,\mathcal H)=0$ yields (J.16). Use $t_1,X_6,Y_6$ from J6 and (J.13) to restore the sixth response to zero. This last operation leaves the earlier $c_E$ response unchanged.

Now $\dot c_E=-4(cY+\mathcal B(c,D))/\pi$. Apart from the factor $-4/\pi$ this is the pair
$$
                   F+i(uF+\omega D'/2-uD/6),\qquad
                    F=Y+D''/4+D/24.
$$
At this reference the tenth response is $C_4 L\dot c_E$, $L=\partial_\theta^4+\partial_\theta^2$ by J1. Its transverse period up to a nonzero fixed factor is
$$
 \int_0^\pi\frac{[L,u]F+L(\omega D'/2-uD/6)}{\sin^2\theta}\,d\theta,
 \qquad [L,u]F=4\omega F'''+6\omega'F''-2\omega F'.                 \tag{J.17}
$$
This is an ordinary integral because $F$ is constant near either endpoint and $L$ kills both $u$ and constants.

We check nonvanishing by integration by parts against $D$. At $x=\theta\downarrow0$ the leading coefficient on $D$ in (J.17) is
$$
                         -\frac{1235}{3}x^{-6}+O(x^{-4}).
$$
Indeed the first term of (J.17), after transferring derivatives to leave $F'$, has coefficient $-20x^{-3}+O(x^{-1})$. The two most singular contributions use $F'=D'''/8-7\cot\theta\,D''/48+\cdots$, giving $-150+175/3$ at $x^{-6}$. The second term uses $L(\sin^{-2}\theta)=120x^{-6}+O(x^{-4})$ and $-xD'/2-D/6$ at leading order, giving $-300-20$. The lower terms are uniformly bounded at the stated order for bounded $E_0,E_1$, by the convergent endpoint Laurent expansions. There is no cancellation. Choose a fixed nonnegative nonzero $D$ supported in a sufficiently small interval just inside zero to make this scalar bounded away from zero uniformly on the compact range needed in J3.

For the iteration take instead a fixed even trigonometric polynomial $D_*$ with $D_*=D_*''=0$ at both endpoints, retaining this nonzero scalar. To obtain it approximate the even smooth quotient of the chosen compact function by $\sin^4\theta$ by its Fourier polynomials in a sufficiently high fixed norm and multiply back by $\sin^4\theta$. Continuity here follows by the endpoint quotient in H5, by (J.17) understood as finite part for general even smooth inputs, and by C2. All coefficients used in these steps are bounded in the required norms uniformly in the compact range of the parameters. Thus the same scalar pivot persists for nearby data, with $b>0$ small. More explicitly for such data solve the earlier homogeneous principal equations with $D=D_*$, including the sixth solve of J6. Form the actual principal $T_{\rm a}'$ and take (C.2) of $\Im(\bar c_E T_{\rm a}')$ at $\omega_E,\gamma=1$. This scalar depends continuously on the input data in fixed finite norms, since all operations are finite differentiations, endpoint quotients, integrations, the finite-part operations of C2, and divisions by quantities bounded away from zero. Its value at the reference is the nonzero test just proved. In particular the higher current coefficients in J5 may be arbitrary in bounded sets: their contribution to the tenth pivot is multiplied by $T_e=4b^2/105$. There are no growing $\log\delta$ coefficients in these solves by the last moment condition in J4.

## J8. The simultaneous physical iteration

Here we describe the exact order of one linear solve, the tail estimates and the actual common update. Choose data as in J3 and restrict to a common small graph and frame neighborhood as in F5. In addition to the uniform fixed finite bounds, require the closeness conditions of W2, H5 and J6–J7 for all the pivots. This can be done uniformly. The reference values $(E_0,E_1)$ range over a fixed compact set by J3. All needed closeness apart from the bounded higher coefficients follows at the start from J1–J3, including the jets $h_7,h_9$. All maps of these data have uniform derivative bounds by F5, E, and the finite graph-jet evaluations. Even if an enlarged fixed norm raises the constants, these choices precede the final choice of $b,\eta$.

Use W3's $N,M,N'$, and define
$$
        E_*=\|R\|_\infty+\|d\|_\infty+\|S\|_\infty+\|T\|_\infty .
$$
Truncate current true data at $N$, including the four discrepancies separately. All input coefficients through degree eight, the needed graph jets and the data of $T$ have discarded tails bounded by $C e^{-a(\log N)^2}$ in any of the required fixed finite norms. In fact F6 and the same E estimate extend to all these inputs, and the graph itself has bandwidth bounded by the previous $M$, with trigonometric end motions as there. At the initial rotational graph the incident wave is still the prescribed one, and F6 gives a fixed-width strip. Products used in computing $T$ require only a fixed number of derivatives; either retain these derivatives in the uniform strip estimates or shrink the strip by a fixed factor, at polynomial cost in its inverse width. In particular the pivots stay away from zero on the truncated real data for all large $N$. In the following solve all coefficient data and discrepancies mean these truncations. The solve itself operates on whole angular functions.

1. Use (W.2) for $A_1,B_2,\mu$ as in H5. In $\dot R$ omit terms involving the products of $R,d$ with controls, and in $\dot d$ omit the terms involving $d$ times controls, as in H5. Take
$$
               D=\sin^2\theta(a_*+b_*\cos\theta)+t_*D_* .
$$
Choose $a_*,b_*$ by H5 to solve both transverse endpoint conditions. The scalar $t_*$ is free by the endpoint vanishing of $D_*$ and (H.9). Solve for $X,Y$ by (H.11) with this $D$.
2. Compute the full J5 response to the controls so far. Determine $t_1$ by compatibility of $\dot S=-S$ after transverse projection of (J.13), using J6. Solve for $Y_6$ by (C.4) at $\gamma=1/3$, then $X_6$ by real projection. These variables leave the preceding two solves unchanged. The individual change $\dot e_E$ used next includes all contributions, even from the earlier controls.
3. Determine $t_*$ by imposing (C.2) with $\gamma=1$ on
$$
                   \Im(\bar c_E[-T-T_{\rm a}']) .
$$
All previous answers are affine in $t_*$ and the coefficient here is bounded away from zero by J7. Substitute this scalar into **all** earlier answers. Solve (J.1) with right side $-T-T_{\rm a}'$ by (C.4) with $\gamma=1$ on its transverse equation, then use the real part to determine $g$. In forming the two individual responses in $T_{\rm a}'$ retain the H2 and J5 expressions before taking any differences.
4. Use the annular motions (J.10) and add on the full signed graph
$$
                \zeta(u/\delta)(u^7 f(\theta)+u^9 g(\theta)),
                                                                    \tag{J.18}
$$
with the cutoff from J3. This last motion implements the direct jets exactly. Its other linear responses in $c_E,c_Q,d,e_E,e_Q$ are bounded in any requisite fixed angular norm $C^j$ by
$$
                   C\delta(\|f\|_{C^{j+18}}+\|g\|_{C^{j+18}}).
$$
Indeed the graph in (J.18) has that bound in the mixed $C^6_u C^{j+18}_\theta$ norm. The proof of F5 for the variation of the local fields and retuning uses only first graph derivatives, and E in the version for the low mixed norm applies to the derivatives of the pulled-back fields. More explicitly the analytic form and coefficient estimates hold on a common ball in that mixed norm with these six fixed jets, so Cauchy's estimate gives the derivative bound. Thus the contribution of (J.18) to $T$ through the lower responses, beyond its direct jet term, has the same small factor with a fixed extra angular loss.

Each angular control above has norm at most $C N^{L_1}E_*$ on a strip of width $a_1/N$, for fixed $L_1,a_1>0$. The finite-dimensional scalars have the same bound. Indeed W2 and H5 apply, and all smooth input data have polynomial bounds on the initial strip, the discrepancies bounded by $CN E_*$ there. For (C.2) and (C.4), factor the endpoint zero of the odd Wronskian as in W2. On each endpoint rectangle use the Taylor subtraction in (C.4), taking a fixed integer $q>\gamma$. The differentiated remainder estimate there also holds on complex segments in the rectangle and costs at most a fixed power of $N$ by Cauchy's estimates on slightly smaller rectangles. For the finite part integrate the subtracted expression over the real interval, including the explicit finite parts of the subtracted powers. Away from the endpoints the primitive uses bounded paths on a zero-free strip, with the same real-sign choice of powers of the Wronskian analytically continued as in W2. The pieces agree by the scalar compatibility. These estimates and a fixed number of products, differentiations and nonvanishing divisions prove the claimed strip bounds. The homogeneous coefficient for $t_*$ can be computed separately with unit scalar and zero discrepancies, with polynomial bounds and the uniform inverse bound already proved. The radial factor $\log\delta$ in realizing (J.10) enters none of the principal equations.

Truncate the **solved controls** at $M$, including $f,g$, with the corresponding tail estimate (W.7) through all fixed derivatives used. Take $\delta=N^{-D_0}$ and implement one actual graph update, one basis update as in W3 and one retuning by the full four-dimensional map of F5 on this total graph. Recompute the true exterior and interior data. The combined graph and frame cost in the working norm is bounded by $C N^L E_*$ for a finite $L$ after fixing $D_0$, since all radial derivatives cost fixed powers of $\delta^{-1}$ and the log costs at most one extra such power. In any other fixed smooth norm the analogous bound has an exponent depending on the norm.

We detail how the estimates close on this **single new geometry**. In the low frequencies $|l|\le N'$ all weak errors (J.11) sum to at most $C N^{-4}E_*$ for sufficiently large $D_0$. Indeed their exponent $k$ and all angular polynomial losses are fixed independently of $D_0$, and $N'\le N^2$. The same estimate applies to the indirect linear error from (J.18), including the finite derivatives used in $T_c$. Truncation of input data or of solved controls in the principal formulas costs $C e^{-a_2(\log N)^2}$ after decreasing $a_2$, since the formulas use only fixed finite derivatives and products once the controls have been solved. The discarded discrepancy products from H5 cost $CN^{L_2}E_*^2+C e^{-a_2(\log N)^2}$ by its proof. The uniform analytic estimates of F5 and E in the working norm bound the true nonlinear Taylor remainder by $C N^{2L}E_*^2$ in $C^2$ for all four residuals, increasing $L$ if needed. Beyond $N'$ use F6 on the actual new fields with angular bandwidth parameter $M$ for the graph, and on the new jets and their finite differential expressions. Summing the tails gives a further $C e^{-a_3(\log N)^2}$ as in W3. Hence
$$
          E_{\rm new}\le C(e^{-a_4(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2)
                                                                    \tag{J.19}
$$
with common constants for the starting family. In particular no uniform relative bound of the Fourier tails by their current discrepancy was needed.

Choose $N_0$ as in W3 with these constants, then choose $b,\eta$ and the starting member of J3 giving $E_*\le N_0^{-2L-8}$. The induction of W3 using (J.19) yields superpolynomial decay in the current $N$ and summable costs in every fixed smooth norm. All four discrepancies tend to zero on a common limiting graph. The sum can be made arbitrarily small in the working norm by increasing $N_0$ first. The actual triplet, exact normalization and physical hypotheses persist as in W3. The signed jets (J.18) and the smooth limit preserve the single smooth wall on both sides of zero.

The order-six and order-seven normalized chamber polynomials now agree with the negatives of the corresponding exterior polynomials after $p$ reflection. At degree six this uses $S=0$ and H3. At degree seven there is no angular kernel, the reflected equations and traces agree, and the lower data have already matched. Through degree seven there is no logarithm, and (J.9) also rules out the tenth-order exterior logarithm. Returning to physical units and differentiating in the common direction on $\Sigma$ gives agreement of the conormals through order six, with an $o(s^6)$ remainder. The first further free harmonic in the chamber occurs at degree eight. No equality of that coefficient or of the full pressures on the open face follows here. This proves Theorem J.


### Exact finite-sum check

```python
"""Exact Laurent check for the paired sixth-order transport.
Coordinates P=p/sqrt(2), Q=q/sqrt(2), z=P+iQ.
All values are fractions over the rational Gaussian field.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

def z(a=0,b=0): return F(a),F(b)
Z=z(); O=z(1); I=z(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def powi(e):return (O,I,z(-1),z(0,-1))[e%4]
def put(L,key,val):L[key]=add(L.get(key,Z),val)
def sumz(it):
    a=Z
    for t in it:a=add(a,t)
    return a
def genbin(e,n):
    if n<0:return 0
    t=1
    for j in range(n):t=t*(e-j)//(j+1)
    return t
def extend(A,B):return {k:A.get(k,F(0))+B.get(k,F(0)) for k in set(A)|set(B)}
def times(A,B,bound=5):
    H={}
    for k,x in A.items():
        for l,y in B.items():
            if k+l<=bound:H[k+l]=H.get(k+l,F(0))+x*y
    return H

# Five-jet in scaled variables at zero wave number.
h={2:F(1,2),3:F(-1,48)}
hprime={k:(k+1)*v for k,v in h.items()}
metric=extend({0:F(1)},times(hprime,hprime))
hpows=[{0:F(1)}]
for _ in range(3):hpows.append(times(hpows[-1],h))

@lru_cache(None)
def trace_monomial(a,b,j):
    if j<0:return Z
    assert j<=5
    return sumz(mul(powi(n),z(H.get(j,0)*sum(
         (-1)**(n-l)*genbin(a,l)*genbin(b,n-l) for l in range(n+1))))
        for n,H in enumerate(hpows))

def trace(A,n):
    v=sumz(mul(val,trace_monomial(a,b,n-a-b)) for (a,b),val in A.items() if n>=a+b)
    assert v[1]==0
    return v[0]

def diffQ(A):
    B={}
    for (a,b),v in A.items():
        if a:put(B,(a-1,b),mul(v,z(0,a)))
        if b:put(B,(a,b-1),mul(v,z(0,-b)))
    return B

@lru_cache(None)
def tl(j):
    if j==0:return {(0,0):O}
    B={}
    for (a,b),v in tl(j-1).items():
        put(B,(a+1,b),mul(v,z(F(1,2),F(-1,2))))
        put(B,(a,b+1),mul(v,z(F(1,2),F(1,2))))
    return B

def even_harmonic(n):
    if n%4==2:return {}
    # Re z^n + Re(i bar z)^n has equal traces on axes.
    a=add(O,powi(-n));b=add(O,powi(n))
    d=2 if n%4==0 else 1
    return {(n,0):mul(z(F(1,2*d)),a),(0,n):mul(z(F(1,2*d)),b)}

@lru_cache(None)
def derivative(k,n0):
    A={}
    m=abs(n0)
    A[n0]={(n0,0):z(0,F(-n0,2*m)),(0,n0):z(0,F(n0,2*m))}
    for n in range(n0+1,n0+6):
        T={}
        for j in range(n-n0-1):
            ell=2*(F(1,4)-k*k)*(-1)**j*(j+1)
            for (a,b),v in A[n-2-j].items():
                for (p,q),w in tl(j).items():
                    aa=a+p+1;bb=b+q+1
                    assert aa*bb!=0
                    put(T,(aa,bb),mul(mul(v,w),z(-ell/(4*aa*bb))))
        A[n]=T
        s=sum(trace(B,n) for B in A.values())
        if n%4==2:assert s==0,(k,n0,n,s)
        else:
            for key,v in even_harmonic(n).items():put(T,key,mul(v,z(-s)))
    return {j:sum(trace(diffQ(B),n0-1+j) for B in A.values()) for j in range(6)}

def density(k,l):
    return times(metric,times(derivative(k,2),derivative(l,-6)))

def projected(j,n):
    assert n%2==1
    return [density(1,l).get(j,0)-density(0,n).get(j,0) for l in [n-1,n+1]]

if __name__=='__main__':
    for k,l in [(0,1),(1,0),(1,2)]:print(k,l,density(k,l))
    for j in (2,3,5):
        for n in (1,3,5):
            a,b=projected(j,n)
            print('order',j,'frequency',n,'pair',a,b,'weighted',a+(F(n)+F(1,3))/(F(n)-F(1,3))*b)

```


# Finite rows of the actual two-sided pressure problem

## K1. Data and graded equations

This chapter and the next ones extend the rim construction through higher distance orders. We use the scaled geometry, coordinate $p+iq=r e^{i\varphi}$, frame, retuning and unit-wave normalization in F. In particular the real pair is written as a complex function in these coordinates. The chamber has the **full** corrected triplet at eigenvalue one throughout. The actual comparison pair in the original real coordinates is $-T_b^{-1}$ times the chosen even frame, as in F1. The $J$ symmetry, smooth graph through zero, fixed five-jet and $h_6=0$ are retained.

For even $l\ge2$ denote by $y_l$ the coefficient of the harmonic $r^l\sin(l\varphi)$ in the quadrant expansion of the field. At an ordinary homogeneous polynomial use its full trigonometric harmonic decomposition. To make this a fixed linear convention even when there are logarithms, use the degree-zero log coefficient at order $l$ and apply to it the linear functional dual to $\sin(l\varphi)$ in the Gram matrix of the independent trigonometric functions
$$
                 1,\ \cos(j\varphi),\ \sin(j\varphi),
                              \quad j=2,4,\ldots,l
$$
on $[0,\pi/2]$. This convention agrees on ordinary homogeneous polynomials. There is a simple sine kernel for the quadrant at each such degree, so prescribing $y_l$ defines the free coefficient. In the exterior $y_l^E$ vanishes for $l=0\bmod4$ by interchange symmetry. In particular $y_2=c$, $y_4^Q=d$, $y_6=e$ in each corresponding quadrant.

Put
$$
       R_l=y_l^E-y_l^Q\quad(l=2\bmod4),\qquad
       D_l=y_l^Q\quad(l=0\bmod4).
$$
For $l=6,10,\ldots$ include also the row $T_{l+4}$ at grade $l$. This is the polynomial trace obstruction (E4) in scaled $u$, using (F.1), actual free exterior data through $l$ in the just defined convention and current graph jets. For a provisional calculation when a lower obstruction is nonzero, omit the logarithmic addition in computing subsequent polynomials as in C3, always setting each free sine coefficient to the actual $y_j^E$. This defines smooth differential polynomials even at intermediate geometries. When the previous exterior rows vanish, these are the actual obstructions by E. At grades through six the four rows are just the four equations of J.

Write $\mathcal F_n$ for all rows through even grade $n$. If all these rows vanish, then in the two quadrants the actual weighted field polynomials through degree $n+1$ agree by
$$
                           W_Q(p,q)=-W_E(-p,q)                     \tag{K.1}
$$
at the level of these polynomials. Indeed there is no exterior log at these orders by the included trace equations and the fixed automatic low rows. The reflected exterior polynomials satisfy the chamber equations and traces degree by degree by the single smooth graph through the seam. The indicated negation and reflection preserve the $\sin(l\varphi)$ coefficient at even $l$, and these are exactly the chamber coefficients. Polynomial solvability rules out an additional logarithm at each resonance by the angular recurrence. The odd equations have no kernel. This proves (K.1) to the asserted finite order, without continuing an actual solution across the open face.

In this convention, with other inputs fixed, the coefficient of $y_l^E$ in $T_{l+4}$ is
$$
                 \beta_l=\frac{b^2l(l-2)(l+6)}{120(l+1)(l+3)}
                       \ne0\qquad(l=6,10,\ldots) .                 \tag{K.2}
$$
Indeed the center amplitude has the extra factor $\sin(l\pi/4)$ multiplying $y_l^E$ plus terms of lower order, and (T3) has the same sign factor. The scaling multiplies the physical coefficient by $b^4$. Higher direct jets $h_{l+1},h_{l+3}$ enter with the exact change
$$
       \Lambda_l(f;c_E)+2c_E g,\qquad
       \Lambda_l(f;c)=\frac{L_0(cf)}{2(l+3)}-\frac{fL_0c}{6},
                 \qquad L_0=b^2+1/4+\partial_\theta^2 .            \tag{K.3}
$$
This is the scaled (T6). Both assertions concern the actual test whenever lower tests vanish. For provisional calculations one can use the same polynomial identities by linearity, since the part affected by the last free harmonic or by those high jets has no lower obstruction of its own.

## K2. A finite system of real graph directions

Fix $n$ throughout this chapter. Work in the actual neighborhood of F5 as enlarged in J4, with graph fixed through order six. Use $s>0$ as in H2. The two independent functions $P,U$ represent the variations
$$
             \dot h(-s)=P+U,\qquad \dot h(s)=-P+U.
$$
Thus $U$ is the displacement called $T_{\rm a}$ in J4. Denote the prescribed moment values by $P_j,U_j$, using $j=0,\dots,n$. For the annular part require
$$
            \int s^{-j}(P,U)\,ds=(P_j,U_j),
       \qquad \int s^{-j}(\log s)^k(P,U)\,ds=0,\quad 1\le k\le k_n .
                                                                    \tag{K.4}
$$
Here $k_n$ is a fixed sufficiently large integer covering all products in the Green procedure below. All moment amplitudes are real, even in $\theta$. All use the same support $\delta<s<2\delta$.

We also implement signed graph-jet changes $v_j u^j$ on both sides of zero, $7\le j\le n+3$, equal to these polynomials near zero. For these controls require **zero** finite parts for all the moments in (K.4), including those at $k=0$. Unless explicitly noted the finite part means the constant term when the integral from a small positive cutoff to infinity is expanded in powers of the cutoff and its logarithm.

All these requirements are compatible. The functions $t^{-j}(\log t)^k$ for $0\le j\le n,\ 0\le k\le k_n$ are independent on $(1,2)$ by putting $x=\log t$ and using independence of the exponential polynomials. For example successively applying the factors $(\partial_x+j)^{k_n+1}$ except one proves this. Thus dual smooth compactly supported functions exist as in H2. After scaling $t=s/\delta$ the log powers transform by an invertible triangular matrix polynomial in $\log\delta$ with polynomial inverse. A single prescribed moment at index $j$ uses profiles of size $O(\delta^{j-1}(1+|\log\delta|)^C)$ times its amplitude. For a jet of degree $j$ start with $u^j\zeta(u/\delta)$ as in J3. Its finite moment at index $l$ is $\delta^{j+1-l}$ times a polynomial in $\log\delta$, by direct integration including $l=j+1$. Correct these moments by the same dual profiles. This uses size $O(\delta^j(1+|\log\delta|)^C)$ times the amplitude and leaves the jet unchanged. In both statements the estimates persist under every fixed number of scaled derivatives $\delta\partial_s$, and the profiles are angularly independent. The constants and fixed log powers can depend on $n$. These are genuine smooth motions, with both arms of $A$ joined at the original circle.

Allow also the basis direction $i\mu B$ and always include the actual four-parameter end correction of F5 for the total graph change. Write $\mathcal V$ for the finite list of angular amplitudes and the real scalar, $\|\mathcal V\|_j$ for the sum of their $C^j$ norms and absolute scalar value, and $\mathcal P_\delta\mathcal V$ for the graph motion. In uses where the scalar is held separate, take zero scalar in $\mathcal P_\delta$.

## K3. The physical derivative and its finite leading expression

For each fixed $n$ there is a finite linear differential expression $\mathcal A_n(\mathcal V)$ giving the derivative of $\mathcal F_n$ under these physical graph and basis directions, up to errors $\mathcal E$ satisfying
$$
          |\widehat{\mathcal E}(l)|\le
               C(1+|l|)^k\delta^{1/3}\|\mathcal V\|_0 .            \tag{K.5}
$$
The expression is independent of $\delta$. It uses the actual paired field data through degree $n+2$, a fixed finite number of graph jets, and a fixed finite number of angular derivatives. We detail its construction to include all effects of moving the jets. At first take $\mu=0$.

For either quadrant and even $m\le n$, take the singular test beginning with $r^{-m}\psi(\theta)\sin(m\varphi)$, for a smooth periodic $\psi$. Use the actual operator of (F.1) and graph, continue to degree two by the recurrence of P3 and G3 and lift the final separate face errors with an angular interpolation. Use fixed linear inversion conventions for the regular angular parts at resonances, setting the free sine to zero. For the first negative corrections one may use the Laurent convention of J5 whenever the displayed recursions below give such polynomials. Choose the conventions to commute with exchange of the two sides whenever there is symmetry, by taking the symmetric or antisymmetric component. In particular use exactly G3, H3 and J5 at the first three grades. The test, cut off in a fixed subcollar, has zero face traces and $L^2$ residual. All computations use only finite expansions. The resulting actual derivative is independent of the intermediate conventions.

Write $Y$ for the Eulerian field variation at fixed coordinates, including the end restoration. It has zero incoming data in the exterior. It obeys the homogeneous equation in the unchanged interior of each quadrant and its traces are obtained by differentiating the Dirichlet condition. In the singular Green pairing $K\partial_\nu Y-Y\partial_\nu K$, each arm therefore contributes the increasing-coordinate derivative product of $W$ with $K$, times the conormal graph factor of J5, integrated against the following signed velocities:
$$
             E:\ (P-U,P-U),\qquad
             Q:\ (-P-U,-P+U) \quad (I,\Sigma) .                    \tag{K.6}
$$
All motion, including the jet profiles, is included in these velocities. In the graph $q=f(p,\theta)$ the conormal factor is $1+f_s^2+R_c^{-2} f_\theta^2$, and likewise on the other graph. Retain the products through $s^0$ including all log powers. There is no power below $s^{-m}$ because the regular field starts at degree two. Use (K.4), including its finite-part prescription for the jets, for the resulting integrals with a cutoff in the arm variable $s$. For a jet there may be an additional constant for the actual cylinder cutoff $r=\epsilon$. **Include** the constant term of the integral from $s=s_i(\epsilon)$ to $s=\epsilon$ of each such product times its velocity jet, where $s_i$ solves
$$
                 s_i^2+f(s_i,\theta)^2=\epsilon^2 .
$$
This is a finite local expression by $s_i=\epsilon+O(\epsilon^5)$. For a jet of order $m-1$ or higher it vanishes even with log factors.

Add the constant of the inner cylinder integral as in J5, using the two actual angular endpoints expanded at fixed $r=\epsilon$. Use the expansion for $Y$ through degree $m$ by formally differentiating the expansion of the actual field in **fixed** $p,q$ coordinates. This includes the differentiated graph jets and the differentiated free data at lower orders. In computing this constant set $\dot y_m=0$. To justify the differentiated expansion, for each fixed positive $\delta$ first use the exact moving quadrant chart as in F1, with local analytic dependence of the pulled-back field and finite expansions by E. The derivative at fixed coordinates subtracts the chart velocity dotted with the field gradient. The velocity vanishes to order at least seven at the seam. Thus the differentiated remainder still suffices for the constant extraction, and the result on the angular functions of the expansion is precisely the formal derivative at fixed coordinates. Equivalently differentiate the composed finite expansion in the exact chart and cancel its derivative from the coordinate change. Removing the free $\dot y_m$ term omits exactly $-(m\pi/2)\int\psi\dot y_m$ in this pairing.

The rest of the cylinder pairing uses lower responses, computed inductively by the same rules. Divergent terms do not enter the resulting equality of constants. Indeed the exact Green identity holds at every positive cutoff and the bulk integral has a finite limit. Transfer all derivatives of $\psi$ by integration by parts and multiply the total retained constant by $2/(m\pi)$. This specifies the individual response of $y_m$ with the claimed error. Restore the basis velocity by adding $i\mu y_m^Q$ to each individual chamber response. Form differences and differentiate the formal exterior trace polynomials with the corresponding actual graph-jet labels. This is $\mathcal A_n$.

Here are the error bounds. The total arm speed has size bounded by $C\delta^{-1}(1+|\log\delta|)^C\|\mathcal V\|_0$, supported in $0\le s<2\delta$. Consequently G2 gives an $L^2$ bound for $Y$ on the local subcollar of size $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$. This use of G2 allows the jets to reach the edge. For each fixed $\delta$ the proof by approximation is direct: delete the velocity inside $s<\epsilon$ by a scaled cutoff, then let $\epsilon\downarrow0$. The speeds converge in $C^1$ since all new jets start at order seven. The retuning derivatives, pulled-back solutions in energy and Eulerian derivatives in $L^2$ converge by F5, so the same G2 bound holds. The constants of the cutoff-velocity estimates depend only on the velocity size, support and G2 geometry bounds. This proves the bound for the omitted bulk term. On the arms the discarded product is $O(s^{1/2})$ using E through order $m+2$ and the singular construction with its two further orders. Its integral costs at most $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$ times a fixed finite norm of $\psi$. The same weak bounds apply in the induction over the inner lower responses, by taking the finite differential adjoints on the test. Absorbing the fixed logarithms into the small power and using Fourier characters proves (K.5).

We note a strong version on a bounded smooth baseline for the restricted high-grade motions specified below, with a fixed finite loss for each chosen output index $j$:
$$
               \|\mathcal E\|_{C^j}\le C\delta^{1/3}
                                                \|\mathcal V\|_{K_j}. \tag{K.7}
$$
For the later use of (K.7) it suffices to consider indices of moments at least $m-5$ at a top grade $m\ge14$, jets of order at least $m-1$, and zero basis variation. In this version a simpler proof gives the strong bulk estimate. The largest profile and first derivatives in the physical scaled chart cost $C\delta^{m-7}(1+|\log\delta|)^C$ times the corresponding amplitude norm, and their fixed angular derivatives have the same bound with a finite angular loss. The proof of F5 applied to the derivative gives this bound in local energy for the material variation, as the differentiated form uses only first derivatives. Angular difference quotients on nested collars give it with any prescribed finite number of angular derivatives. Indeed the forcing is a form derivative on the baseline field, and the angular derivatives of both factors have these bounds in the coefficient and energy norms, respectively, by the same induction as (E10). Taking the Eulerian variation gives at least the same $L^2$ bounds. In the integrated bulk term pull back to the fixed quadrant and transfer all angular derivatives of the test to the residual coefficients and the varied field. The coefficients, with these derivatives, have the same $L^2$ estimates by the finite construction. Cauchy–Schwarz in transverse variables and Sobolev embedding in the angle give the required strong bounds. The arm remainders also have strong estimates by the differentiated E estimates and integration by parts as in P3. Induct through the lower responses to give (K.7) in this version. No general strong estimate for unbounded-speed variations is needed below.

## K4. Dependence on finite regularity bounds

The preceding estimates are uniform on the compact starting families in bounded fixed graph norms as in J8. We record an extension for one already fixed physical pair, with $b,\eta$ fixed and with a possibly large upper bound $D\ge2$ for the required high graph norms. Work inside a common small $C^2$ neighborhood in the central graph and frame, so the two physical solution inverses, the complete cluster retuning and the $H^2$ estimate in G2 stay bounded. The support stays inside the original fixed central collar. For each fixed truncation order and finite set of required angular derivatives one can use bounds polynomial in $D$ for the following:

* the field coefficients, the necessary finite derivatives of the trace polynomials, the analytic bounds for the nonlinear quadratic error, and the constants of the weak estimate (K.5),
* the strip bounds from F6 for all these coefficient data on trigonometric inputs, with the same inverse-bandwidth strip width up to a fixed constant.

For (K.5) in this statement take the support scale $\delta<c D^{-C}$ with suitable fixed $c,C>0$. We provide the details since constants depending arbitrarily on a thin annulus would not serve in the higher-order step.

Use first the true local energy estimates in F5. On the fixed scaled collar the quadrant coefficients have finite derivatives bounded by powers of $D$ by the graph substitutions, with the Jacobian bounded away from zero. In the estimates by angular difference quotients as in (E10), the constants are sums of products of those bounds, the fixed local coercivity constants and the norms for earlier angular derivatives on slightly larger collars. This is polynomial at each fixed finite order. Real solutions and their pulled-back complexified families near admissible graphs obey the same estimates. Shrink the transverse radius to $r_0=c D^{-C}$, taking for instance $C\ge2$ large enough. In the coordinates divided by $r_0$, the graph $f(r_0 s,\theta)/r_0$ is uniformly bounded in every required fixed derivative norm, since the zeroth and first graph jets are zero and all high derivatives were included in $D$. For zero and first radial derivatives use Taylor with two radial derivatives, also after tangential differentiation. The angular part of the differential operator is now suppressed by $r_0^2$. Use the scaled version of the E argument exactly as in (P.7), with angular energy estimates already supplied. Transverse gradient energy in two dimensions is scale invariant, and the scaled $L^2$ bound follows by Poincaré since the material fields have zero traces. The strip recurrence uses only upper bounds on the suppressed angular coefficients. It gives bounds by powers of $D$ on the scaled coefficients and remainders. Returning to the original units at finite orders costs powers of $1/r_0$ and $1+|\log r_0|$, also polynomial. This works for the separate quadrant walls and all required remainder derivatives. The coefficients through degree $n+2$ therefore have the asserted bounds. The singular tests on the same small radius have bounds polynomial in $D$ as well, by their finite recurrence, the exact lift and the scaled cutoff costs. Their bulk residual norms and the constants on the two arms obey the same rule. This proves the polynomial claim for (K.5).

For the nonlinear remainder, use the field and graph-jet estimates on a common small complex ball in the requisite high norm about the graph in question. The form inverses require small perturbations only in Lipschitz norm and the scaled regularity reasoning just given applies to the pulled-back expansions as in E. The analytic estimates on the ball are therefore polynomial, and Cauchy's estimate gives the same for the first two derivatives. Alternatively a radius bounded below by a fixed inverse power of $D$ suffices. For a graph of angular bandwidth $M$, the smallness in the low norm and the bound $D$ in the high norm both persist with fixed factors on the complex rotations in F6 by the polynomial maximum estimate. The high derivative argument applies to the rotated solutions there. This gives the asserted strip statement, in which smallness of the central perturbation in the fixed low norm suffices, independently of $D$. The end changes are treated exactly as in F6, with the moments rotated together with the physical solution data. The rotation identity need only be applied to coefficients evaluated at real angles in fixed charts and then analytically continued in the shift.


# Higher rows, transverse equations and their scalar compatibility tests

## L1. The relevant face coefficients

Use the finite physical leading expression $\mathcal A_n$ of K3. For solving the principal system only, make the replacement
$$
                     c_Q\ \mapsto\ c_E=c,\qquad d_Q\ \mapsto\ 0
                                                                    \tag{L.1}
$$
in its coefficient data, recomputing all polynomials from the free data. All other true free data can be retained. We call the resulting linear map the principal system. On a matched configuration it gives the same result. More generally the replacement costs a finite differential expression bounded by the low discrepancies and their derivatives times the controls and their derivatives, with polynomially bounded coefficients on bounded sets by K4. This is a quadratic error when applying the system to solve for corrections, as in H5. The use of (L.1) never changes the fields in an actual residual evaluation.

Fix even $m\ge 6$ and use the **positive** quadrant $(p,q)=(u,a)$ for the following calculation, even when considering a test of an order absent from the symmetric exterior. Use the regular exterior polynomial through degree seven and the singular test starting at degree $-m$. Both walls have the same graph in this quadrant. The test has exchange parity
$$
                              \tau_m=(-1)^{m/2+1}.
$$
Define $M_j(V)$ by pairing against $\psi$, using the coefficient of relative order $j$ in the product of increasing derivatives on $q=h(p)$ times the conormal graph factor, integrated against $V$ on the circle. The leading power of the product is $s^{-m}$, so the moment for $M_j$ is of index $m-j$. Here we use $j=0,2,3,5$, for which no logarithm enters. As in J5 the test may be constructed by homogeneous Laurent polynomials through relative degree three. At degree four a log is allowed. The relative fifth source uses only the coefficients up to relative order three by the equation and by the cubic start of the wall, hence it contains no log. At this odd correction order there is no angular resonance. When $m\ge8$ the Laurent inversion of J5 still applies at relative order five. A degree-four correction of the test cannot contribute to the relative fifth product because the first regular correction is zero, and shifting from a straight ray starts at relative degree two. For the same reason the regular sixth free harmonic has no effect on $M_5$. The case $m=6$ at order five was used in J6.

In the chamber take the formal negated $p$ reflection of these test coefficients through relative order three and for the order-five term. This choice obeys the chamber equations and traces at those orders. At relative order four use the chamber angular recursion with possible logarithms, preserving exchange parity $\tau_m$ in the chamber at that relative order. This is possible because the operator and graph corrections of even relative order through four are symmetric under exchange and those of odd relative order through three are antisymmetric. In particular the quartic wall coefficients are opposite. For the regular field use H3 and (L.1), with negated reflection through the relevant terms. It need not have the same sixth coefficient as the exterior, since the separate harmonic does not enter these four products.

Consequently the individual **face** contributions to $(m\pi/2)\dot y_m$ for $l=m-j$ are
$$
 \begin{split}
     E &: \quad 2M_j(P_l-U_l) \qquad (m=2\bmod4),\\
     Q &: \quad -(-1)^j M_j(P_l+U_l)-\tau_m M_j(P_l-U_l).
 \end{split}                                                       \tag{L.2}
$$
Indeed the product on $I$ is the positive quadrant product at $-s$ and the one on $\Sigma$ uses exchange parity, as in J6. In addition the relative-four product on the two chamber sides has ratio $\tau_m$, even including its possible log terms, since the regular polynomial through relative order four has the parity in H3 at $d=0$. The relative-one products vanish.

Two cylinder observations will be useful. When the only lower free changes occur at degree $m-2$, their contribution to the inner pairing at grade $m$ is zero. The leading degree $m-2$ harmonic has parity $-\tau_m$, and its degree $m$ particular term determined by the order-two relative correction has that same opposite parity. The order-two test correction has parity $\tau_m$, so the cross integrals at total degree zero vanish. Changing the angular endpoints by $O(r^2)$ in the product of the two straight Dirichlet harmonics costs $o(1)$ after multiplication by $r^{-2}$. This uses the zero free convention at the current grade, and holds also for a chamber in which the lower harmonic is not symmetric. Second, when $m=0\bmod4$, changing the single signed jet $h_{m-1}$ directly has no such inner contribution to $\dot y_m^Q$. Its two graph variations in the chamber are identical, so the induced degree-$m$ trace corrections to the leading regular term are symmetric. A symmetric cosine solves this trace change with zero free sine. It pairs to zero against the antisymmetric leading test. The arm cutoff correction in K3 also vanishes for this jet. Higher jets have no direct inner effect at grade $m$. Thus these observations cover all the inner terms of the new directions used in L3–L4 below, while general earlier controls acting on higher grades must still use K3 in full.

## L2. A universal third-derivative term

Put $\omega=\Im(\bar c c')$ and write $M_j^\perp(V)=\Im(\bar c M_j(V))$. The following identities hold, with $m$ implicit in $M_j$:
$$
 \begin{split}
  M_0(V)&=2m c V,\\
  M_2(V)&=\frac{m}{2(m-1)}L_0(cV)-\frac m6 V L_0c,\\
  M_3(V)&=-\sqrt2\,M_2(V)+\kappa_m cV,\\
  M_2^\perp(V)&=\frac m{m-1}
            (\omega V'-\gamma_m\omega' V),\qquad \gamma_m=(m-4)/6 .
 \end{split}                                                       \tag{L.3}
$$
The constant $\kappa_m$ is real, smooth in $b^2$. The needed part of $M_5$ for $m\ge8$ is
$$
 M_5^\perp(V)
     =2^{-5/2}a_m[4\omega V'''+(6+b_m/a_m)\omega' V'']
                              +\alpha V'+\beta V ,
 \qquad
 a_m=-\frac{m}{(m-3)(m-1)},\quad b_m=\frac{2m}{3(m-1)} .             \tag{L.4}
$$
Here $\alpha,\beta$ are smooth, $\alpha$ odd and $\beta$ even. All unshown terms are fixed by the finite product rule in K3. Crucially
$$
                      4\gamma_m+6+b_m/a_m=16/3.                   \tag{L.5}
$$

The first two formulas are the leading product and the order-two computation of P3 or J5, using the sine normalization. The projection uses $\Im(\bar c c'')=\omega'$. To verify the higher constants, temporarily write $P=p/\sqrt2$, $Q=q/\sqrt2$ as in J6, with $\varphi=\arg(P+iQ)$. In these coordinates give the two leading harmonics coefficient one and use $P$ as the face parameter. The coefficient at relative order $j$ so computed must be multiplied by $2^{-j/2}$, by homogeneity including the two derivatives. The lower angular operator is now $2b^2+2(1+P+Q)^{-2}(\partial_\theta^2+1/4)$. Denote a highest angular derivative pair by $D=\partial_\theta^2$ in this calculation only.

For the regular field the coefficients of $D$ in the increasing derivative at relative orders two and three are $-1/3$ and $2/3$. The first follows from (G.7), the second by solving the degree-five equation with highest angular source $8(P^2Q+PQ^2)$ and zero ray values, giving $2(P^4Q+PQ^4)/3$. For the singular test the corresponding coefficients are $m/(2(m-1))$ and $-m/(m-1)$. Here are the details including the next iteration of the same calculation. The order-two relative term for $D$ is the sine harmonic of angular frequency $m$ times radial power $2-m$ divided by $2(m-1)$. At relative order three, omit the common radial power and use the angular functions
$$
 \begin{split}
   B_+ &=\sin((m+1)\varphi)-\cos((m+1)\varphi),\\
   B_- &=\sin((m-1)\varphi)+\cos((m-1)\varphi),\\
   B_3 &=\cos((m-3)\varphi)-\sin((m-3)\varphi).
 \end{split}
$$
The coefficients are
$$
       -1/[4(m-1)],\qquad -1/[2(m-2)],\qquad m/[4(m-2)(m-1)] .
$$
Indeed the source is $4(\cos\varphi+\sin\varphi)\sin(m\varphi)$, the first two terms use the divisors $(m-3)^2-(m\pm1)^2$, and the last term kills the ray traces. Differentiating at zero gives the asserted order-three coefficient. This proves the third formula of (L.3), since the angular derivative terms at this order have the common ratio $-2$ before the $2^{-j/2}$ conversion. All remaining terms there are real scalar multiples of the product of undifferentiated data.

At relative order five the $D^2$ source is $-2$ times the just computed order-three term plus $4(\cos\varphi+\sin\varphi)$ times the order-two term. Thus the three coefficients after dividing by the new angular divisors are
$$
     E_+=-\frac1{8(m-2)(m-1)},\qquad
     E_-=-\frac{2m-3}{8(m-3)(m-2)(m-1)},\qquad
     E_3=\frac m{8(m-4)(m-2)(m-1)} .
$$
Add $(E_+-E_--E_3)(\cos((m-5)\varphi)+\sin((m-5)\varphi))$ for the two ray values. Differentiation at zero gives
$$
        2(m-2)E_++4E_--2(m-4)E_3=-m/[2(m-3)(m-1)].
$$
This is multiplied by the regular leading derivative coefficient two, giving $a_m$. The two order-two times order-three products give $b_m$. There are no wall corrections to the highest angular terms at these orders. Every geometry substitution costs at least two relative degrees and no angular differentiation, and the graph is rotational through the relevant jets. For example a fifth-order term with four angular derivatives already uses two operator insertions of relative orders two and three. A term using four derivatives on the regular factor alone supplies no derivative on the control $V$. Hence the terms of total angular order four in the adjoint product are $a_m(cV)^{(4)}+b_m(Vc'')''$ and a multiple of $V c^{(4)}$, before scaling. Of the lower terms the only ones with $V''$ are parallel to $c$. This proves (L.4) and (L.5).

## L3. Scalar tests for the higher equations

The functions $c$ are even, with $|c|$ and $|\omega/\sin\theta|$ bounded away from zero as in W2. For $\gamma>0$ write
$$
                 \mathcal L_\gamma V=\omega V'-\gamma\omega'V .
$$
If $\gamma$ is not an even integer, use the scalar functional $\ell_\gamma$ of (C.2), with this exponent. The proof of C2 applies verbatim. The even solution is unique if the scalar vanishes.

If $\gamma$ is a positive even integer there are instead two endpoint tests. In the notation of (C.4) require the coefficient of $x^\gamma$ in the even Taylor expansion of $B$ to vanish at each endpoint. Indeed the integral for the local primitive has a logarithm precisely from that coefficient. If it vanishes, the same (C.4) with this summand omitted gives a regular solution near each end for $q>\gamma$. One may add any multiple of $|\omega|^\gamma$ there. This homogeneous term is smooth and even in the present case. On $(0,\pi)$ choose the primitive with $V(\pi/2)=0$, matching the two regular endpoint solutions by addition of the appropriate homogeneous multiples. Reflection gives a regular even periodic solution. This fixes a linear bounded choice with the same finite derivative and strip estimates as in J8. One can also compute the two constants by matching at fixed interior points, where the homogeneous solutions are bounded away from zero.

Composition of these tests with $M_5^\perp(D)$ gives independent real scalar directions in $D$ for every $m\ge8$. In the nonresonant case of one scalar, integrate by parts on smooth functions supported compactly in $(0,\pi)$. With $x=\theta$ near zero and $\omega=w x+O(x^3)$, $w\ne0$, the resulting density is
$$
  2^{-5/2} a_m |w|^{-\gamma_m}
      (\gamma_m+1)(\gamma_m+2)
               (4\gamma_m+6+b_m/a_m)x^{-3-\gamma_m}
                             +O(x^{-1-\gamma_m}) .                \tag{L.6}
$$
The coefficient follows by transferring the derivatives in (L.4) to the weights. The lower terms have the lower order indicated since $\alpha$ is odd. This is nonzero by (L.5). In the resonant case the coefficient of the freely prescribed $x^{\gamma_m+2}$ term of even $D$ in the endpoint test is a nonzero factor times
$$
          (\gamma_m+2)(\gamma_m+1)(4\gamma_m+6+b_m/a_m).
$$
This follows by applying (L.4) to $x^{\gamma_m+2}$ near the endpoint. At the right endpoint the possible sign reversal does not affect nonvanishing. Values of those jets can be assigned independently at the two endpoints.

For $m=0\bmod4$, let $k=m-2$ and $\lambda=k/6$. We can impose **in addition**
$$
                          \ell_\lambda(M_2^{k,\perp}(D))=0,         \tag{L.7}
$$
where a superscript $k$ means use order $k$ instead of $m$ in (L.3). In fact $\lambda$ is not an even integer. On compactly supported $D$ the left side is
$$
      \frac{k}{k-1}(\lambda-\gamma_k)
              \int_0^\pi D\,\frac{\omega'}{\omega}|\omega|^{-\lambda}
                                                       \,d\theta  \tag{L.8}
$$
by integration by parts. Its nonzero leading singular power $x^{-1-\lambda}$ is different from (L.6). This proves independence for one scalar, and in the resonant case it is independent of the endpoint tests since a compact interior function changes neither of them. The resulting finite-dimensional choices can always be made in the space of real even trigonometric polynomials. Approximate the finitely many smooth functions giving an invertible matrix in high enough angular norms. All the tests are continuous in such fixed norms by the Taylor-subtraction argument of C2, including for nearby $\omega$. In particular the chosen matrices remain invertible on a neighborhood of any given admissible $c$. For a uniform family with $c$ sufficiently close to $1+i\cos\theta$ in the relevant finite norms the same choices work. The finite-part test at exponent $\lambda$ here has deliberately been imposed without multiplication by $b^2$.

## L4. Adding a grade divisible by four

Let $m=8,12,\ldots$, $k=m-2$, and suppose the principal equations through $k$, including $T_{m+2}$, have been solved for a desired infinitesimal correction. Compute their response on $D_m$ by K3 in full. We describe adjustments leaving those earlier answers unchanged and solving for any required extra response on $D_m$. In the formulas set all unlisted directions to zero, taking superposition with earlier directions if some indices coincide. Use
$$
 \begin{array}{c|rrrr}
          j&m-5&m-4&m-2&m\\ \hline
         P_j&D&D/\sqrt2&Y/2-\kappa_k D/(4k)&0\\
         U_j&0&0&Y&X .
 \end{array}                                                       \tag{L.9}
$$
Here $D$ satisfies (L.7). At grades below $m-4$ only the index $m-5$ could enter, but it exceeds the last such even field degree. The grade $m-4$ is unchanged by the missing relative first term and by cancellation of $P_{m-4}$ on its two sides. The exterior rows through the one involving $y_{m-6}^E$ do not change either. At $k$ the relative third, second and zeroth terms of (L.2)–(L.3) show
$$
       \dot R_k=0,\qquad
       \frac{k\pi}{2}\dot y_k^E=
                    -\sqrt2 M_2^k(D)+\kappa_k cD-2k cY .          \tag{L.10}
$$
Indeed the difference response multiplied by $k\pi/2$ is
$$
     2M_3^k(D)+4M_2^k(D/\sqrt2)
                  +4M_0^k(Y/2-\kappa_kD/(4k))-2M_0^k(Y)=0 .
$$
There is no inner change at this grade. Equation (L.7) is exactly the transverse condition for compensating $\beta_k\dot y_k^E$ in $T_{m+2}$ by (K.3) using jets $h_{m-1},h_{m+1}$. Indeed
$$
        \Im(\bar c\Lambda_k(f;c))=\mathcal L_{k/6}f/(k+3).
$$
Solve for $f$ by C2, and for the real $g$ by projection onto $c$ and division by $2|c|^2$. These two compensating jet changes are bounded by a fixed multiple of $b^2$ times the size of (L.10) with a finite angular loss. They preserve the earlier exterior rows.

At grade $m$ the cylinder observations of L1 show that neither the common lower free change at $k$ nor the jet compensation contributes to the current inner term. The relative-four product on the two chamber sides is antisymmetric, so $P_{m-4}$ cancels even at that order. The resulting extra response is
$$
                 \frac{m\pi}{2}\dot D_m
                      =2M_5(D)-2M_2(Y)-2M_0(X).                  \tag{L.11}
$$
For any desired right side choose $D$ by the one or two scalar tests of L3 to make the transverse equation solvable, imposing (L.7) simultaneously. Solve for $Y$ by L3 and (L.3), then for $X$ by real projection. Use these results also in (L.10) and the compensating jet equations. This supplies all new rows without an inverse power of $b$.

## L5. Adding a grade equal to two modulo four

Let $m=10,14,\ldots$. After solving the preceding grades take the additional directions
$$
 \begin{array}{c|rrrr}
          j&m-5&m-3&m-2&m\\ \hline
         P_j&0&V&Y&X\\
         U_j&D&0&0&0 .
 \end{array}                                                       \tag{L.12}
$$
All earlier rows are unchanged. At $m-4$ the only possible term has relative order one. At $m-2$ the term at relative order three cancels for $U_{m-5}$, the order one is absent, and $P_{m-2}$ cancels by antisymmetry. The earlier exterior rows use only data through $m-4$. By (L.2) the additional response is
$$
                  \frac{m\pi}{2}\dot R_m
                =4M_0(X)+4M_2(Y)+2M_3(V)-4M_5(D).                \tag{L.13}
$$
First take $V=0$ and solve for $D,Y,X$ by the $M_5$ tests in L3, the transport and real projection. On adding a free $V$, change $Y$ by $V/\sqrt2$ and $X$ by $-\kappa_m V/(4m)$. This leaves (L.13) unchanged and changes the individual exterior response by
$$
              \frac{m\pi}{2}\Delta\dot y_m^E
                              =-\sqrt2 M_2(V)+\kappa_m cV .        \tag{L.14}
$$
For fixed $b>0$, use (K.2) and (L.8) with $k=m$ to choose this $V$ as a scalar times a fixed polynomial supplying the compatibility of the desired $T_{m+4}$ response. Then take the two direct jet changes of (K.3), now at orders $m+1,m+3$, to obtain that response. The prescribed lower grades and (L.13) are unaffected. This solves the new grade. The direct use of (L.14) costs an inverse power of $b^2$. For the uniform small-$b$ starting theorem below only $m=10$ needs a different construction, supplied in the next chapter.

## L6. Quantitative use of the principal solve

At each fixed final grade $n$, use J8 for the rows through six under (L.1), then L4 or L5 for each successive grade. At every step all effects of the earlier controls on the new rows are computed by K3. The special tables only prescribe how to add the missing responses, and do not discard the earlier effects. These tables and their compensating jets give a linear right inverse of the principal system. All orders in this assertion are finite, and for now the constants may depend on $b>0$. It is sufficient that the low data lie in the pivot neighborhoods of J and that the transport tests chosen in L3 remain invertible.

The angular estimates used in J8 continue to hold. For input trigonometric polynomials of bandwidth $N$, bounded in low norms as required for the Wronskian and scalar pivots, with all other required fixed norms bounded by powers of $N$, the answer has norm at most $C N^L$ times the size of the prescribed trigonometric residuals on a strip of width $a/N$. This follows successively from J8, the real scalar inverses, the endpoint and primitive formulas of L3 and fixed finite differential operations. For clarity, finite-data factors in the latter may cost powers of $N$, while nonvanishing divisions by $|c|^2$ and the signed endpoint factors of $\omega$ use the uniform closeness in $C^2$ and the holomorphic trigonometric estimate of W2. High derivatives needed for finite-part tests cost only fixed powers by Cauchy estimates. The input residual size may be measured on the real axis, since extending a bandwidth $N$ residual costs a bounded factor on the indicated strip. Truncating functions individually rather than preserving products is justified exactly as in J8 by using the exact low derivatives of the truncated data and estimating the differences by tails. For the scalar tests depending on derivatives of $c$ of high but fixed order, we will keep closeness in that order to the chosen reference in each application. These estimates concern right inverses of the finite principal expressions. An actual solution with the physical fields also requires controlling (K.5), the true high frequencies and the nonlinear errors.


# Uniform small-frequency construction through grade twelve

## M1. The additional uniform scalar at grade ten

We prove that the solution method of J can be started with all grades through twelve, on the same true fields. By L6 there is one potentially nonuniform scalar here, the compatibility of $T_{14}$ at grade ten. We first give a uniform substitute for (L.14). The data for the pivot calculation are
$$
           b=0,\qquad c=1+i u,\quad u=\cos\theta,\quad \omega=u',
$$
with the constant seventh and ninth graph coefficients of J1 and zero eighth coefficient. The scaled notation of the trace calculation gives $H_7=119/2880,\ H_9=127/69120$ since $H_j=(\sqrt2)^{j-1}h_j$. At this reference the part of $128 T_{14}$ due to a change $V$ of the center coefficient at grade six, the earlier grade-two data held fixed, is
$$
                 \frac{64}{9009}V+\frac{244}{45045}V''
                                           -\frac4{1287}V^{(4)}.   \tag{M.1}
$$
Here is a finite recurrence for the constants, implemented with exact fractions in [outer-rim-fourteen.py](outer-rim-fourteen.py). Write $X=\partial_\theta^2$, $a_{rj}$ for the polynomial in $X+1/4$ multiplying $t^{r-j}x^j$ for the variation at center degree six. For total degrees $r=6,\ldots,14$ start the $j=0$ entry at zero and use
$$
  j(j-1)a_{rj}=-(r-j+2)(r-j+1)a_{r,j-2}
       -(X+1/4)\sum_{q=0}^{r-j}(-1)^q(q+1)a_{r-2-q,j-2}
$$
for positive even $j\le r$, with missing entries zero. Substitute $t=y+H(y),x=y-H(y)$ with $y=u_{\rm graph}/\sqrt2$ and the coefficients above together with $H_3=1/2,H_4=-1/48$, other required coefficients zero. At each $r<14$ subtract the resulting trace coefficient of order $r$ divided by $\Re(1+i)^r$ times the homogeneous harmonic $\Re(t+ix)^r$ when the denominator is nonzero. At the resonances use the center values one at six and zero at ten. Both intervening resonant traces vanish, and the degree fourteen result is (M.1). Higher wall jets above degree nine cannot contribute here. At $b=0$ there is no contribution from changing the actual tenth free amplitude by (K.2), and a change of $e_E$ alone at grade six changes this $V$ by its negative.

Take the homogeneous direction (L.9) at $m=8$, so $D$ must satisfy both
$$
            \ell_{2/3}(M_5^{8,\perp}(D))=0,\qquad
            \ell_1(M_2^{6,\perp}(D))=0 .                           \tag{M.2}
$$
Solve (L.11) with zero right side. The compensation of $T_{10}$ is zero at $b=0$ by (K.2); for small positive $b$ it is $O(b^2)$ for bounded data. The earlier changes in $c,d$ vanish. This direction leaves free the issue of the grade-ten **difference**, which can always be compensated by (L.12)–(L.13) with $V=0$ without changing the grade-six value or the lower jets. At $b=0$ that compensation has zero effect on $T_{14}$. The following calculation proves that the direction of (M.2) can change its transverse period.

Let $a=\sqrt2/20$. By (L.3)–(L.4), the $Y$ in (L.9) obeys
$$
      Y'-\tfrac23\cot\theta\,Y
          =-2a\left(D'''+\tfrac23\cot\theta\,D''+
                                                A D'+B D\right), \tag{M.3}
$$
where $A$ is smooth bounded and $B=O(1/x)$ at an endpoint of distance $x$, smooth in the interior with a smooth numerator divided by $\sin\theta$. The leading coefficient follows from $4\cdot2^{-5/2}a_8\cdot7/8=-2a$. By (L.10), apart from the common nonzero scalar $-12/(3\pi)$, the variation of $e_E$ is
$$
              F+i\big(uF+2a\omega D'-\tfrac23 a\omega'D\big),
                      \qquad F=Y+aD''+a_0D,                       \tag{M.4}
$$
where $a_0$ is a real constant.

For compactly supported $D$ satisfying (M.2) inside a short interval near $\theta=0$, the solution $Y$ in (M.3) is supported inside the same interval since the regular homogeneous solutions at the endpoints are zero. The transverse period at exponent $10/6$ is, up to a nonzero factor,
$$
   \int \sin^{-h}\theta\,\left\{
         [L,u]F+L(2a\omega D'-\tfrac23a\omega'D)\right\}d\theta ,
       \quad h=8/3,\quad L=\partial_\theta^4+\alpha\partial_\theta^2+\beta ,
                                                                    \tag{M.5}
$$
where the constants in $L$ come from making (M.1) monic. We show (M.5) does not vanish identically subject to (M.2).

Rescale $\theta=\xi t$ with $1<t<2$ and small $\xi>0$, and use $D(\theta)=d(t)$ with $d$ in a fixed finite-dimensional smooth compactly supported space. The rescaled two tests (M.2), after multiplication by $\xi^{11/3-1}$ and $\xi^{2-1}$, respectively, converge to nonzero multiples of the integrals of $d$ against $t^{-11/3},t^{-2}$ by (L.6), (L.8). For a family in their common kernel with $d$ converging to $d_0$, the functions $\xi^2 Y(\xi t)$ converge smoothly on this interval to the solution $Y_0$ with zero initial data of
$$
        Y_0'-\tfrac23 t^{-1}Y_0
                              =-2a\left(d_0'''+\tfrac23 t^{-1}d_0''\right).
$$
This follows directly from (M.3) and the scaled lower bounds there. The solutions vanish off a common compact subinterval. The rescaled period (M.5) multiplied by $\xi^{h+3}$ tends to
$$
            \frac{358}{27}\,a\,h(h+1)(h+2)(h+3)
                                  \int t^{-h-4}d_0(t)\,dt .        \tag{M.6}
$$
For verification, the principal commutator is $-4t\partial_t^3-6\partial_t^2$, whose adjoint on $t^{-h}$ gives $-(4h+2)h(h+1)t^{-h-2}$. Multiplying the $Y_0$ equation by $t^{-h-1}$ and integrating by parts yields
$$
 \int t^{-h-2}Y_0=-2a\frac{h+1+2/3}{h+1-2/3}(h+2)(h+3)
                                                    \int t^{-h-4}d_0 .
$$
Adding $a d_0''$ leaves the factor $-17a/9$ times $(h+2)(h+3)$ in this integral. The other term in (M.5) uses $\partial_t^4 t^{-h}$ against $-2at d_0'+(2/3)a d_0$. The remaining factor is therefore $(4h+2)17/9-2(h+3)+2/3=358/27$, proving (M.6).

The three functions $t^{-11/3},t^{-2},t^{-h-4}$ are independent on $(1,2)$. Choose three smooth compactly supported tests dual to them. Keep the third with coefficient one and adjust the first two to satisfy the two actual conditions (M.2) after rescaling. The two coefficients converge to zero, and (M.6) is nonzero in the limit. Fix such a positive $\xi$. Approximate these three angular inputs by even trigonometric polynomials after even extension, re-solving the two linear conditions with the same normalization. Continuity in fixed finite norms of the tests and of the solution in L3 keeps the desired last scalar nonzero. This gives a fixed finite-dimensional choice, adjustable at the nearby current $c$.

We have obtained a direction preserving all principal rows through eight which, after restoring $R_{10}$, supplies the scalar for $T_{14}$ uniformly near this reference. At nearby data, use (M.2) with current coefficients, perform all compensations including (K.3) at $k=6$ and the new $R_{10}$ response, then compute the resulting $T_{14}$ derivative by K3. The changes in the two low jets are $O(b^2)$, and changes in $y_{10}^E$ carry the factor $\beta_{10}$, again $O(b^2)$. All unused higher data may lie in a bounded set. Thus the pivot remains uniformly nonzero for sufficiently small positive $b$ with the low data sufficiently close. Choose the scalar in this direction and the direct eleventh and thirteenth jets for $T_{14}$, now without any inverse small-frequency loss. This is the only change needed to L6 through grade twelve.

## M2. More rotational controls at the initial finite scales

Use the comparison problems of J2 on the $b=0$ limiting shapes. Both centered kernel and static exterior factors are always divided by their own leading coefficient for each meridian order $i=0,1$. For the exterior take the constant and transverse dipole factors. The quantities $y_l$ are now ratios in each sector. The two values of the static scalar potential on the seam are $L_i=1/4-i^2$. The fixed small cell scale is as in B3.

Add a new rotational annulus at a still smaller scale $\sigma$ for each $m=8,10,12$, with real scalar controls $X,Y$ specific to the grade. For $m=8,12$ use
$$
       U_m=X,\quad U_{m-2}=Y,\quad P_{m-2}=Y/2,\quad P_m=0,
                                                                    \tag{M.7}
$$
and for $m=10$ use $P_m=X,\ P_{m-2}=Y,\ U_m=U_{m-2}=0$. Here use just dual profiles for $s^{-m},s^{2-m}$ as in J2, scaled as in H2. No other moment cancellation is needed. In particular the size of this graph change is $O(\sigma^{m-3})$ in the zeroth norm for bounded controls. The lower free data through grade $m-4$ change by $o(1)$ as $\sigma\downarrow0$. At grade $m-2$ the two individual changes are both $-4Y/\pi+o(1)$ for $m=8,12$, and the chamber change is $o(1)$ for $m=10$. The exterior vanishes at that latter grade. At the new grade put $a_m^*=(m-4)/(12(m-1))$. Then
$$
  \begin{split}
    \Delta D_{m,i}
       &=-\tfrac8\pi\big(X-a_m^*L_iY+d_iY\big)+o(1),
                                                    &&m=8,12,\\
    \Delta R_{m,i}
       &=\tfrac{16}\pi\big(X-a_m^*L_iY\big)+o(1),
                                                    &&m=10 .
 \end{split}                                                       \tag{M.8}
$$
Here $d_i$ is the prior fourth chamber ratio. These estimates are uniform for the compact previously chosen controls and scales, also as the width $\ell$ of the future passage decreases.

To justify (M.8), the proof of J2 applies on the new fixed vertex patch remaining after all previous changes, with the growth estimate for Taylor coefficients of degree $l$ in the graph amplitude of index $j\ge1$ now given by
$$
                  C\sigma^{2-l}(C'\sigma^{m-4})^j
                                      (1+|\log\sigma|)^k .
$$
This follows by the same energy inverse, with complex disk of radius $c\sigma^{4-m}$ and the scaled extraction (P.7) retaining possible logs. Subsequent normalized exterior ratios remain bounded before each new pulse. For each fixed set of earlier scales the local positivity and collar bounds of J2 or F4 apply on a smaller sector independently of $\ell$, and the fixed cell kernel estimates of B3 are unchanged. Terms of second order and higher at the new grade are $O(\sigma^{m-6}(1+|\log\sigma|)^k)=o(1)$. All lower changes through $m-4$ vanish by the same bounds. At $m-2$ only the leading test densities matter, giving the two changes just stated. At $m$ the cylinder cross pairing with those changes vanishes as in L1, and only the leading and relative-second densities matter. The remaining terms on the annulus cost $O(\sigma(1+|\log\sigma|)^k)$ and the bulk tends to zero by the energy estimate. Use (L.2)–(L.3) on each fixed sector with $c=1$ after angular separation. The scalar value of $M_2(Y)$ is $m(4-m)L_iY/(6(m-1))$. At $d_i\ne0$ the additional relative-second densities on the two chamber sides are $4m d_i$ and $-4m\tau_m d_i$ by (G.8). These cancel for the equal displacements at $m=10$ and give $-4m d_iY$ in the response multiplied by $m\pi/2$ for $m=8,12$. This proves (M.8) even before the lower controls are balanced. Renormalization by the slightly changed leading coefficients affects only the vanishing errors. The comparison involves real sectors only at this preliminary step and never replaces the incident wave.

To accommodate $T_{14}$ also add direct rotational jets of orders eleven and thirteen with a common small radial cutoff as in J3, after the annulus at $m=10$ and before the one at $m=12$. For bounded jet controls $f,g$, the effects on all ratios through degree ten tend to zero with the cutoff width. This follows from E in the $C_u^{10}$ version for extraction through degree ten, with fixed meridian sectors and the local energy estimates of J2. At frozen normalized input data the direct changes of the two static rows at fourteen are
$$
                             -\tfrac5{39}L_i f+2g
$$
by (K.3) with $l=10$. This matrix is invertible. On the actual static shaped exteriors one must include their change of the lower data as well, which is $o(1)$ by the preceding cutoff estimate. At $b=0$ the tenth exterior free value does not enter by (K.2).

We make precise the joint selection in the enlarged product of parameter balls. Preserve the divided fourth rows of B and the sixth comparison of J3. For grades eight and twelve use the centered comparison rows
$$
                         D_{m,i}+\tfrac8\pi\,d_iY_m
$$
with $d_i$ evaluated on the final shape, $Y_m$ the parameter at that grade. This operation eliminates the bounded $d_iY_m$ contamination of (M.8) and does not change the requested simultaneous zeros. Include the two comparison differences at grade ten and the two static test values at fourteen. At this point all comparisons are made on the static exterior and the centered kernels of the unopened cell. Use the following order of choices.

* First fix the control balls and scales through J3 except for $\ell,b,\eta$, retaining strict margins in the Brouwer self-map conditions there, with enough margin for further small errors. The static tenth test is identically zero in these two sectors by J1 and the seventh and ninth jets.
* For each of grades eight and ten in order, use the respective matrix in (M.8) after the fourth-row elimination. It is invertible since $a_m^*\ne0$ and $L_0\ne L_1$ in the scalar notation of this section. All earlier parameters lie in compact sets and the new unperturbed comparison rows are uniformly bounded. Thus choose a large ball for the new pair to contain the negatives of the inverse matrix times those unperturbed values plus a fixed bounded error, strictly inside. Then choose the new scale so small that (M.8) gives that margin and the previous rows keep their self-map margins. At grade eight the change of both sixth ratios is the same up to $o(1)$, so their difference remains within its margin.
* Use the direct pair for fourteen by the same ball and small-width choice. Now choose the last pair and annular scale at twelve. The grade-ten difference is unchanged up to $o(1)$, and the static test at fourteen changes by $o(1)$ because it is independent of the tenth free value. The lower margins persist. With only finitely many choices the allotted errors may always be taken less than half of the currently remaining margins at each choice.

All unperturbed bounds invoked in these choices are uniform before fixing $\ell$ by the argument after (M.8), using successively smaller unchanged sectors. The graph sectors preserve ordering because each change has arbitrarily small first derivative and vanishes at the vertex. Finally fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and then $\eta>0$ as in J3. Replace the centered kernel ratios in the equations by the **actual** normalized chamber coefficients on the corrected rotational triplet. Use the static isolated exterior on the limiting shape for the exterior comparison terms at this selection step only. All self-map conditions still hold. For the chamber replacement use the positive weighted averages of B4 at all the finitely many orders. This representation for the linear coefficient functionals at finite grades includes the cases with lower logs by the fixed convention of K1 and the local estimates of E. For the passage from $b=0$ to small positive $b$ in the centered kernels use continuity as in B3. Compactness holds with all extra scales now fixed. There is no estimate here dividing a small field by a lower bound at the exit of the narrow passage.

Subtract from each parameter pair its residual multiplied by the corresponding inverse matrix, using the original B4 map for the divided fourth pair. The product of the closed balls maps into itself by construction. Brouwer gives a simultaneous zero. Thus all three actual chamber coefficients at grades four, eight and twelve vanish, and both actual chamber coefficients at grades six and ten equal the corresponding normalized static exterior ratios. The normalized static test at fourteen vanishes for both angular orders. The normalized leading coefficient of the chamber is as in (B.1).

The physical exterior comparison of J1 applies without change through all these fixed finite orders. Indeed the same two-term local energy expansion, with the graph varying by $O(b^2)$, gives the expansion of each linear extracted coefficient by E and K1. The normalized errors are $O(b)$ after applying $T_b$, first on the disconnected rotational reference and then on the connected base by the convergence in F3. The formal test rows use only finite differential polynomials and the graph jets are those of the chosen limiting shape up to $O(b^2)$. Therefore the starting error $\|\mathcal F_{12}\|$ is $O(b)$ in every required fixed angular norm. The static values of $e_Q$ and the static comparison data for (M.1) lie in bounded sets as required. All constants are chosen before the final small $b,\eta$ by the compact-family argument of J3.

## M3. The actual grade-twelve limit

**Theorem M.** On one finite legal geometry satisfying the physical and full spectral properties of W1, with the same five-jet and $h_6=0$, one can achieve
$$
                             \mathcal F_{12}=0
                            \quad\text{on }S^1 .                  \tag{M.9}
$$
Thus both conormals of that physical chamber frame and of the true exterior agree through order twelve, and the exterior test rows through fourteen vanish.

Indeed use the single iteration of J8, now on all rows through grade twelve, starting with M2. All moment and direct-jet profiles can be replaced by K2. For the grade-six and lower solves the K3 expressions are exactly those in J4–J8. The extra zero moments against powers of logs cause no change in the principal answers there. In particular the direct jets of J8 are higher than six and their effects on the earlier free responses are zero in K3, since there is no finite part or cylinder term for them at those grades. The required near-reference hypotheses for all the new scalar matrices hold by M1–M2 and L3. The altered constants $E_0,E_1$ in J7 are still uniformly bounded, as required there. The full principal solve uses L6 with the substitution of M1 at grade ten. This solve is uniform for small $b,\eta$.

We give the recurrence explicitly so the estimates can also be used at later fixed grades. At bandwidth $N$ truncate the current actual data and residuals separately. Solve the principal system with right side minus the truncated residual, and truncate the solved controls at $M=\lceil N(\log N)^2\rceil$. Use all K2 profiles at $\delta=N^{-D_0}$ and the basis increment from the solved system. On the new graph retune the four end parameters by the actual map in F5. Let $N'=\lceil N(\log N)^4\rceil$ and let $E_*$ denote the sum of the supremum norms of the current true discrepancies. The cost in each fixed norm is at most $C N^L E_*$ with a finite exponent depending on that norm. The angular costs before radial implementation are bounded by fixed powers independent of $D_0$ by L6. The additional radial log powers of K2 enter only the costs and K3 errors, not the principal solve.

For $|l|\le N'$ the sum of errors from (K.5) is at most $C N^{-4}E_*$ by choosing $D_0$ large enough, since $N'\le N^2$. Replacement (L.1) costs at most $C N^{L'}E_*^2$ after truncating the data, as each discrepancy and its fixed derivatives have truncated norms bounded by powers of $N$ times $E_*$. All other substitutions by truncations have tails $C\exp[-c(\log N)^2]$ by L6, F6 and the proof of (W.6)–(W.7). The true nonlinear Taylor error is bounded in $C^2$ by $C N^{2L}E_*^2$ by F5 and K4, increasing $L$ if necessary. For $|l|>N'$ the new tail uses F6 on the true new fields at graph bandwidth $M$. We obtain (J.19) for this $E_*$ after enlarging $L$. The uniform constants allow the threshold choice of W3 **before** the final $b,\eta$ of M2. The same induction gives superpolynomial decay and summable costs in every fixed norm. The frame, graph and physical states converge with all the properties of W. Applying (K.1) and differentiating in the common physical normal gives the assertion on the pressure orders. This proves M.

We also record the following version of the iteration. Suppose $b,\eta$ and the finite final grade $n\ge12$ are now fixed. Assume a starting graph of angular bandwidth $M_{\rm in}$ and starting index $N_{\rm in}$ with
$$
       N_{\rm in}/\max(2,M_{\rm in})\ \ge c_0(\log N_{\rm in})^2 .
$$
Assume membership in the small low-norm neighborhood of K4, the low data in the fixed J, M1 and L3 pivot neighborhoods required through grade $n$, and bounds by a fixed power of $N_{\rm in}$ in all other finite working norms. Assume strict uniform room for the low and pivot conditions. All these assumptions may be made for a sequence $N_{\rm in}\to\infty$. If the initial $\|\mathcal F_n\|_\infty$ is smaller than every fixed power of $N_{\rm in}^{-1}$ along this sequence, the same iteration for large indices gives exact $\mathcal F_n=0$, with changes tending to zero in any prescribed finite norm.

To verify the last assertion, choose the finite working norm to contain the required extractions and the quantities controlling the pivot neighborhoods, and if desired any additional prescribed finite norm. K4 supplies polynomial bounds at the starting graph and on a working-norm ball of a fixed inverse-polynomial radius about it. For the pivot neighborhoods this follows by continuity with a polynomial derivative bound for the required finite data. The initial strip tails and the rotated high bounds have only polynomial prefactors by K4, absorbed in (W.6). L6 gives polynomial angular control costs, and the constants in (K.5) now cost fixed powers of $N_{\rm in}\le N$. Choose $D_0$ large enough for the support restriction in K4 as well as the $N^{-4}$ error. The same proof gives (J.19) with fixed larger exponents, all polynomial factors absorbed. Take the induction exponent as large as needed to fit the inverse-polynomial radius, using the assumed initial smallness. All updates remain in this ball. The resulting smooth change costs less than any prescribed fixed inverse power of $N_{\rm in}$ in the selected working norm, if the initial threshold is made correspondingly strict. This finite-grade version will be used after an intermediate angular correction to reach its initial smallness requirement.


# All seam orders for the same actual exterior and actual chamber modes

## N1. The conclusion and the need for two scales

**Theorem N.** There are finite smooth legal one-seam mirror pairs in the model problem with $JA=A$, no hidden common fluid, both individual exteriors connected, positive asymmetric volume, and all the following properties on the **same pair**.

* The chamber is connected, with $\lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5$. The even part under $J$ at one is two-dimensional.
* The exterior problem uses precisely the unit pure incident wave $e^{iz}$. Its two real pressure components have nonparallel leading directions on the circle, and its full corner expansion is log-free.
* There is a fixed real basis of that even chamber eigenspace whose two conormals agree with the two true exterior pressures **to every order along the entire circle**. In physical coordinates with $s$ distance to the seam on $\Sigma$ and $g=(\Re q,\Im q)$ in the direction from $Q$ into $E$, the difference
$$
                  \partial_{\nu_Q}(v_1^*,v_2^*)|_\Sigma-g
$$
is smooth up to the seam and vanishes there with all derivatives. In particular all equations $\mathcal F_n=0$ of K1 hold, with the same physical fields used in them.

This is a smooth seam result. It does **not** assert that the full conormal difference vanishes in the open face, or give $\Phi=0$. In particular the proof uses smooth cutoffs on both arms, and does not infer analyticity at the edge or on the entire positive arm. No assertion of far-field equality is part of the theorem.

We prove an extension step for each fixed even $m\ge14$. Start with the finite solution through $m-2$, using Theorem M first. From now on $b,\eta>0$ and the base in F5 are fixed. The angles and data in the earlier scalar tests lie strictly within their invertibility neighborhoods. At each further grade the new tests in L3 can be chosen at the current smooth data. We may choose new finite neighborhoods and constants at each fixed step. The aim is an exact solution through $m$ by a change arbitrarily small in $C^{m-7}$ of the graph and in any prescribed finite angular norms of the already needed low coefficients $c_E,c_Q,d,e_E,e_Q$ and the degree-eight field data. We require only changes of the existing low jets to be small. Higher new jet controls need not be small in higher norms.

There is a scale issue here. A high-grade pulse with moment $m-5$ has size of order $\epsilon^{m-6}$ at radius $\epsilon$, small enough for the low norms. Its high derivatives can be large powers of $\epsilon^{-1}$. Merely obtaining a small residual of order $\epsilon^{1/3}$ after such a pulse is insufficient to invoke the final paragraph of M3 on that graph. We first work with the background and the amplitudes of this pulse as **separate** variables. On a range of angular bandwidths the derivative at fixed background and pulse variables has a uniform limiting description. This produces a superpolynomially small residual at a bandwidth that is a positive power of $\epsilon^{-1}$. Only then do we use the finite physical iteration on the full altered graph.

## N2. The high pulse as a family of actual solutions

Write $B_0$ for the initial background, meaning the graph perturbation relative to F together with the chosen frame matrix. We use $\mathfrak b$ for a nearby background with these same kinds of variables. Evaluation of a background always includes the actual physical retuning by F5. Use a list $V$ of independent controls at grade $m$ only, as follows.

* For $m=0\bmod4$ take $D,Y,X$ in (L.9) and independent two jet labels at $m-1,m+1$. In this definition do not impose (L.7) or solve for compensating jets yet.
* For $m=2\bmod4$ take $D,V_{\rm a},Y,X$ in (L.12), with $V_{\rm a}$ denoting the entry called $V$ there, and independent jet labels at $m+1,m+3$.

Let $\mathcal V(V)$ denote the resulting moment and jet list with zero basis velocity. Put $P_\epsilon(V)=\mathcal P_\epsilon\mathcal V(V)$ using K2 at grade $m$. Use the following two maps into the complete finite list of rows:
$$
 \begin{split}
      \mathcal G_\epsilon(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b+P_\epsilon(V)),\\
      \mathcal G_0(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b)+\mathcal B_m(\mathfrak b)V,\qquad
       \mathcal B_m(\mathfrak b)V
                 =\mathcal A_m(\mathfrak b;\mathcal V(V)).
 \end{split}                                                       \tag{N.1}
$$
Here addition of a graph leaves the basis matrix fixed and uses the newly retuned geometry for all fields. The K3 expression in the second line uses the actual background data **before** (L.1).

We record two features of $\mathcal B_m$.

1. Its only rows that can change are those at grade $m$ and, if $m=0\bmod4$, those at grade $m-2$. To see this before (L.1), at $m-4$ there is at most a relative-first term and, in (L.9), a common leading displacement on the two sides of an antisymmetric chamber harmonic. Both give zero. Lower grades have no moment. In (L.12) at $m-2$ the common leading displacement cancels, the relative-first term vanishes, and the relative third product has equal signs on the two sides for this chamber order. Indeed the degree-five regular field is independent of $d$, just as in J4. That product cancels for $U_{m-5}$. There are no lower jet changes. In particular the exterior test at $m$ if present has unchanged inputs through $m-4$. For (L.9) the individual $y_{m-2}$ changes are retained without imposing that they agree.
2. This restricted expression depends on the background through field data of degrees at most seven and the fixed graph jets through six. Indeed only the first five relative orders of face products can be used in K3. The highest possible lower response in the inner pairing comes from $y_{m-2}$, and the only affected direct inner jet can be of order $m-1$, handled in L1. In the affected trace equations the last free coefficient enters with constant factor (K.2) and the new direct jets by (K.3). Thus differentiating $\mathcal B_m$ requires only the **individual** low responses through degree six, including the actual basis variation, since degree seven has no new free amplitude. The other inputs just listed are fixed. This dependence is by finite differential polynomials with fixed coefficients.

At $B_0$ the lower rows vanish exactly. Use L4 or L5 to choose smooth controls $V_0$ so
$$
                            \mathcal G_0(B_0,V_0)=0 .              \tag{N.2}
$$
No smallness of the size of the new row is needed. In the divisible-by-four case impose (L.7) and use the compensating direct jets, since the earlier exterior equation must be preserved. In the other case use a nonzero response from (L.14), permissible now that $b>0$ is fixed. The exact scalar equations use the full angular data, without Fourier truncation in (N.2).

## N3. Uniform estimates in the background and pulse variables

Choose any fixed finite angular output norm $C^j$, including at least two derivatives. Take a high enough finite $C^K$ background norm and angular $C^K$ pulse norm. On a fixed real ball about $(B_0,V_0)$ in those norms one has
$$
       \|\mathcal G_\epsilon-\mathcal G_0\|_{C^j}
                                      \le C\epsilon^{1/3}.         \tag{N.3}
$$
On a slightly smaller ball the first and second derivatives of the difference have bounds $C\epsilon^{1/6}$ in the induced operator norms. We prove these assertions, also justifying their use for additional fixed low-order field outputs.

The movements have size $O(\epsilon^{m-6}(1+|\log\epsilon|)^C)$ and first derivative size $O(\epsilon^{m-7}(1+|\log\epsilon|)^C)$ by K2. These estimates persist under fixed angular derivatives if controlled in the input norms. Use a complex parameter $z$ multiplying the graph motion, with
$$
             |z|\le c\epsilon^{7-m}(1+|\log\epsilon|)^{-C}
                                                                    \tag{N.4}
$$
for small $c$, increasing the fixed log exponent sufficiently. The pullback in the local sector can use the exact quadrant graph substitution for $r<c_1\epsilon$, cut off transversely inside $r<C_1\epsilon$ with graph displacement realized on the full support on each face. For example use the two separate graph displacements of the flattened coordinates, each multiplied by a cutoff of the other coordinate divided by $\epsilon$, equal to one on the required inner interval. The changes in the metric are small in the form norm on (N.4), and the scaled derivatives in the coordinates divided by $\epsilon$ are uniformly bounded to any prescribed finite orders within the chosen input bounds. Real parameters there represent the actual varied graph.

On this disk the central material field changes have energy norm $O(\epsilon^2)$ on a fixed collar, with the same bound after the fixed angular differentiations needed for extraction. To see the initial energy estimate use the actual F5 inverses. The changed local form is supported in $r<C_1'\epsilon$; each original field or original test-normalized mode has energy norm $O(\epsilon^2)$ there by its degree-two start. Applying the physical inverse to the changed form on these fields first gives an $O(\epsilon^2)$ change with the end parameters fixed. In the bordered equations this bounds the change of their finite matrix too. The uniformly invertible end correction therefore changes by $O(\epsilon^2)$ by the implicit map, and the energy estimate persists after that correction. More explicitly use the contraction in the end variables at the background, since the central form norm on (N.4) is small and the inverse and its derivatives are bounded in that norm. This argument allows constants depending on the fixed $b,\eta$ and the frame normalization. Angular difference quotients as in P2 now yield the same energy order on nested collars: angular derivatives of the coefficients stay bounded, and the differentiated forcing from the annulus on the original fields costs $O(\epsilon^2)$ as well. The moving material fields vanish on the flattened walls. Including the original fields, the total material energy on the inner tube is $O(\epsilon^2)$.

Scale this tube by $1/\epsilon$. The rescaled graphs are uniformly bounded in all the prescribed finite norms on (N.4), including at zero where the high jet changes are supported. The estimate of (P.7) applies to the total pulled-back field on the smaller tube by the supplied angular energies, rescaled wall charts and zero-trace Poincaré inequality. As in K4 only upper bounds of the scaled angular coefficients are needed. Therefore every individual free coefficient of degree $l\le m$ on (N.4) is bounded in the chosen angular norms by
$$
                         C\epsilon^{2-l}(1+|\log\epsilon|)^C .
$$
Here and below choose auxiliary angular norms as high as required by the trace polynomials in addition to the displayed output norm. Cauchy's formula in $z$ gives a bound for the part of order at least two at $z=1$ of
$$
                 C\epsilon^{2m-12-l}(1+|\log\epsilon|)^C
                         \le C\epsilon^{m-12}(1+|\log\epsilon|)^C .
$$
For $m\ge14$ this tends to zero with a strictly higher power than needed. At first order use (K.7), valid here by the restricted moment and jet indices. This proves the individual limiting affine formulas for the free coefficients with errors $O(\epsilon^{1/3})$. The jet labels are exactly the implemented ones by K2. When passing to $\mathcal F_m$ there is no product of two nonzero limiting changes. Indeed by N2 only $y_{m-2}$ and $y_m$ could have changed, and in the case $m=2\bmod4$ the former does not change. The one affected exterior row in each case uses just its last exterior amplitude changed, and the two high jets enter by (K.3) with unchanged leading coefficient. This proves (N.3). The same argument gives $O(\epsilon^{1/3})$ changes of the individual low coefficients through degree eight with any required fixed angular derivatives, since the corresponding principal changes vanish.

To pass to derivatives in both variables, on a fixed complex input ball in the chosen finite norms both maps have norm at most $C\epsilon^{-Q}$ in the angular output norm for some fixed finite $Q$. In fact the profiles at $z=1$ stay small in $C^2$, the F5 inverses are analytic there, and their requisite high norms grow by at most fixed powers of $\epsilon^{-1}$, so K4 applies. One can also use (N.4) and the inner scaling argument with complex nearby backgrounds. We give the interpolation detail to avoid differentiating a real finite-part limit. For a real unit direction in the two input spaces restrict the difference to a line on the smaller ball and Taylor expand through fixed order $L$ on that line, with complex Cauchy bound $C_L\epsilon^{-Q}$ for the remainder constant. Evaluate at $L+1$ fixed distinct multiples of $\epsilon^{1/12}$ and interpolate the polynomial. Take $L$ so large that $(L+1)/12-Q\ge1/3$. By (N.3) each coefficient of the polynomial in the rescaled line variable is $O(\epsilon^{1/3})$. Thus the first and second directional derivatives in the original variable cost at most $C\epsilon^{1/6}$. Polarization gives the full second derivative bound. This also gives uniform quadratic Taylor estimates for $\mathcal G_\epsilon$ on a fixed smaller ball. All derivative statements refer to the real variables for the physical problems.

For finite angular bandwidth $M$ in the two inputs the true output has the strip of F6 with bound $C\epsilon^{-Q'}$ for some fixed $Q'$. The graph is the sum of the background and the high pulse with the same bandwidth bound, and is uniformly small in the requisite low norm relative to the F5 reference. Its higher fixed norms are polynomial in $\epsilon^{-1}$, so the last assertion of K4 applies. The corresponding background-only data have common strip bounds independent of $\epsilon$ in the fixed finite norms used in the next solve. This follows from boundedness of the background in its high working norm.

## N4. The intermediate angular iteration

We now construct trigonometric backgrounds and pulse amplitudes with residual smaller than every fixed power at the required transition. Use the W3 scales $N,M,N'$ as in M3. Choose the starting index $N_0$ large and put
$$
                \epsilon=N_0^{-A},\qquad
                N_{\rm stop}=\epsilon^{-\sigma},
                                                                    \tag{N.5}
$$
with fixed $\sigma>0$ small and fixed $A$ large chosen in that order below. The intermediate iteration uses indices $N<N_{\rm stop}$ and the actual functional $\mathcal G_\epsilon$. The fixed high working norms of N3 are chosen large enough for all the finite formulas, strip bounds and the low pivot neighborhoods. Start by trigonometric truncation of the graph perturbation in $B_0$ and the controls $V_0$ at bandwidth $\lfloor\sqrt{N_0}\rfloor$. The whole graph perturbation is taken relative to the rotational F reference, so this preserves the six fixed graph jets. The graph and controls are smooth, hence the truncation errors in each fixed norm are less than any prescribed power of $N_0^{-1}$ for large $N_0$. By (N.2)–(N.3) the initial true error in supremum norm satisfies
$$
                   E_0\le C\epsilon^{1/3}+O_p(N_0^{-p})
                         \quad\text{for every fixed }p .          \tag{N.6}
$$

Here is the principal correction at a current background $\mathfrak b$ and pulse list $V$. Write $E_*$ for the sum of supremum norms of the actual residuals $\mathcal G_\epsilon$. Use Fourier truncation at $N$ of these residuals and of the current **background** finite data. The current pulse amplitudes themselves have bandwidth no larger than the previous $M$. Seek an increment to the background using all controls through grade $m-2$ and the corresponding basis increment, and an independent pulse-list increment $\Delta V$. Differentiate the second line of (N.1):
$$
        D\mathcal F_m(\mathfrak b)\Delta\mathfrak b
         +[D\mathcal B_m(\mathfrak b)\Delta\mathfrak b]V
         +\mathcal B_m(\mathfrak b)\Delta V .                      \tag{N.7}
$$
Use K3 in the first two terms for the background directions. In particular compute the **individual** responses through degree six to obtain the second term by the low-data dependence in N2. For these background directions use profiles at scale $\delta=N^{-D_0}$ with all K2 moment and log conditions imposed through $m$, putting any extra moment labels equal to zero. This allows K3 also at the new grade. The realization at scale $\epsilon$ is used only for the last term and the preexisting $V$ in (N.1). As in L1 use (L.1) in the coefficients of (N.7).

The following order gives a principal correction for minus the truncated residual.

1. Through grade ten solve for the background direction by the preceding finite solves. The second and third terms of (N.7) have no components here by N2, since $m\ge14$. All controls added later at grades $12,\ldots,m-2$ leave the individual variations through degree six unchanged: their minimal moment index is at least seven, their jets are higher and their basis increment is zero. Thus the low responses for the second term have been determined at this point.
2. Compute that second term for all remaining rows and subtract it from the target. Solve through grade $m-2$ by the earlier controls. The new pulse increment is to be chosen in the subspace preserving these lower responses, by L4 or L5.
3. Compute the remaining background contribution to the new grade using the full K3 prescriptions. Solve for $\Delta V$ by L4 or L5 for the remaining target. For $m=0\bmod4$ impose (L.7) and choose the two compensating jets **in this same increment**, even when the current list $V$ no longer satisfies the previous compatibility identities. This last term of (N.7) has the principal effect just proved in L4 or L5.

For the product in the middle term of (N.7) the current $V$ is bounded in the fixed high angular norm. When using (L.1) one substitutes the matched coefficients **after differentiation** of the actual expression, so no derivative of an independent discrepancy is discarded by that substitution. Thus the only replacement error is bounded by finite derivatives of $c_E-c_Q,d_Q$ for the background times the direction size and fixed coefficient bounds. The corresponding low rows of $\mathcal G_0$ are exactly those of the background. By (N.3) these low discrepancies have real supremum bounds $E_*+C\epsilon^{1/3}$, so their truncated derivatives cost at most a fixed power of $N$ times this quantity.

The corresponding solved angular amplitudes and pulse increments have norms bounded by $C N^{L_1}E_*$ on a strip of width $a_1/N$ by L6, since the extra differentiated low expression is a finite fixed calculation with the same input bounds. All this uses only bounded background data and the pulse amplitudes, so the exponent is independent of $A,\sigma,D_0$. Truncate the **solved** amplitudes at $M$. Update the background and the pulse list, and evaluate the true functional (N.1) on these new variables with the exact F5 retuning. This last operation uses the summed physical graph, not separate retunings for the two variations. The cost in the two working norms is at most $C N^L E_*$ for fixed $L$ after fixing $D_0$. This cost is independent of the negative powers of $\epsilon$ associated with high derivatives of the physical pulse because its unknown here is precisely the amplitude list.

There are fixed positive constants such that the next residual satisfies
$$
   E_{\rm new}\le C\left[
         e^{-c(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2
                                      +\epsilon^{1/6}N^{L'}E_*\right].
                                                                    \tag{N.8}
$$
For verification, the weak errors on the background in (N.7) are bounded as in K3, including finite adjoint derivatives on testing the second term. Choose $D_0$ before $L,L'$ sufficiently large that their sum through $N'$ costs at most $C N^{-4}E_*$. Effects of (L.1) just estimated enter the last two terms of (N.8). Substitution of the derivative of $\mathcal G_0$ for the true derivative of $\mathcal G_\epsilon$ costs at most $C\epsilon^{1/6}N^L E_*$ in $C^2$ by N3. The quadratic Taylor bound in these same variables also follows from N3. The tail errors are as in M3 by L6, including the initial truncations of the right sides for the principal solve. The current and newly evaluated true residuals have strip tails with prefactors bounded by $C\epsilon^{-Q'}$ by N3. These factors are at most $C N^{A Q'}$ and for each fixed $A$ are absorbed in $e^{-c(\log N)^2}$ for all sufficiently large $N_0$. The exponents $L,L'$ in the other terms are independent of $A$ and $\sigma$. This proves (N.8).

Choose $\sigma$ so small that $\sigma(L'+4)<1/6$. Then throughout the iterations at $N<N_{\rm stop}$ the last term inside the brackets of (N.8) is at most $N^{-4}E_*$. As in W3 choose the induction threshold $E_*\le N^{-P}$ with a fixed $P>2L+6$. Choose $A$ so large that $A\sigma>1$ and $A/3>P$. Then (N.6) puts the initial point under the threshold for large $N_0$, and (N.8) preserves it. The background and control updates in the two working norms are summably small and stay in the fixed N3 ball. Their total tends to zero as $N_0\to\infty$.

Stop at the first resulting index $N_*\ge N_{\rm stop}$. For every fixed $p$ the residual there is at most $N_*^{-p}$ for large enough $N_0$. Indeed the number of iteration steps tends to infinity: for any fixed number of steps the current $N$ has logarithm $(1+o(1))\log N_0$, whereas the stopping index needs logarithm at least $A\sigma\log N_0$. For a fixed $p\ge P$, one step of (N.8) under $E_*\le N^{-p}$ gives $E_{\rm new}\le(N')^{-p-1}$ for sufficiently large $N_0$ depending on $p$. Apply this finitely many times and then retain any desired strict power to the stopping index. This argument uses a family with $N_0$ increasing for the **single fixed grade**, and no uniform bound in grade is assumed.

## N5. Final correction at a fixed grade and passage to all grades

Now use the full physical graph at the stopping index, leaving the representation by separate variables. Its angular bandwidth is at most the preceding $M$, hence $N_*/\max(2,M)$ is at least a fixed positive multiple of $(\log N_*)^2$. All required finite graph norms are bounded by powers of $N_*$: the pulse radius satisfies $\epsilon^{-1}\le N_*^{1/\sigma}$, and all radial profile derivatives have polynomial costs by K2. For this statement it suffices to prescribe in advance every finite norm needed in the last paragraph of M3. Include its radial order among the norms of the background in N3 and the corresponding angular order in the control norm. In doing so there is no requirement that the powers in these polynomial bounds be independent of $\sigma$. The list of derivatives in the finite formulas is independent of the radial support scales. Only the exponent used to choose the smaller support in the final iteration depends on the resulting bound. Thus the choices of finite input orders precede $L,L',\sigma$ in N4.

The graph stays in the small $C^2$ neighborhood. In fact its difference from $B_0$ in the graph norm $C^{m-7}$ and the frame norm tends to zero. For the background this follows from N4 and the initial truncation, and for the pulse the costs in $C^{m-7}$ are $O(\epsilon(1+|\log\epsilon|)^C)$ by K2. Low field data through degree eight remain arbitrarily close in any prescribed finite angular norms by N3, taking the input norm sufficiently high at the start. The seventh and ninth graph coefficients are unchanged by the high pulse itself and the background changes have arbitrarily small cost in their required finite norms. Thus all low-data pivot conditions of J, M1 and L3 hold with uniform strict room. The new pivot conditions of L3 can be enforced by this same closeness of $c$, since they were selected at the smooth input $B_0$. The actual residual through grade $m$ on this graph is precisely the one estimated in N4, smaller than every fixed inverse power of $N_*$. The last paragraph of M3 therefore applies. It gives an exact smooth solution through grade $m$ with the additional change as small as desired in each required finite graph norm. The same holds for the low field data by the polynomial derivative estimates of K4, choosing the correction smaller than the requisite fixed inverse powers of $N_*$. This proves the extension step.

Start with M and repeat that step for even $m=14,16,\ldots$. At each step choose the changes summably small in $C^{m-7}$ and in frame norm, and summably small in the fixed low angular norms needed for J and M1. Retain the finitely many existing L3 tests in their open invertibility neighborhoods at each step, for example by geometric allocations of the remaining tolerance at the time each is first selected. The extension step allows any such finite list of tolerances. The graph changes involving new direct jets are always on the single signed variable of the $A$-wall and the first six jets are fixed. The resulting graph converges in $C^\infty$, with a small total low-norm displacement. The frame matrices remain invertible and converge, and the actual end parameters converge by continuity in F5. The physical connectivity, strict volume and smoothness properties of W persist by the same low-norm bounds on the prescribed supports. The full spectrum at one and its two even directions are preserved by the actual retuning. The background wave and the normalization $T_b$ used to compare the actual solutions have been fixed throughout.

For each fixed grade the physical field coefficients converge on this smooth sequence by F5 and E and each equation is zero from some stage onward. Hence all equations hold in the same limit. Applying K1 at each degree gives (K.1) to all orders. The full E estimates with differentiated remainders, and their separate-quadrant version in F1, now give ordinary smooth jets of the actual fields and equality of the two conormal jets as stated in N1. The leading real directions remain nonparallel by W and the small total change in $c$. No simultaneous limit in the scale $b$ or the tube radius is used. This proves Theorem N.

## N6. Remaining physical issue

The estimates solve each finite truncation and give an actual smooth limit with all Taylor coefficients matched. They give no uniform growth bound in the radial truncation order for the remainders that would force a smooth function flat at the seam to vanish on an open face patch. In particular the graph constructions use compactly supported profiles, and assigning high jets by progressively thinner motions may have large high-derivative costs. The literal equality
$$
                        \partial_{\nu_Q}(v_1^*,v_2^*)=g
                           \quad\text{on the open face }\Sigma
$$
does not follow. The construction neither proves a zero of the Robin loss nor removes the need to test the whole open face. A separate obstruction on any part of that face is compatible with every conclusion of this theorem.


### Accompanying order-fourteen exact code

```python
"""Static trace derivative at order fourteen with respect to central order six.
Rational arithmetic. J1 notation, t,x in scaled units, y=u/sqrt(2).
Use input exp(i*n*theta), so the angular coefficient is lambda=1/4-n^2.
We use polynomial coefficients in lambda and subtract trace by the even harmonic.
"""
from fractions import Fraction as F
from math import comb

N = 14
H = {3:F(1,2),4:F(-1,48),7:F(119,2880),9:F(127,69120)}
def monomial(m,j,l):
    # [y^l] (y+H)^(m-j) (y-H)^j, since t=y+H, x=y-H
    W={0:F(1)}
    for i in range(m):
        Z={}
        for r,v in W.items():
            Z[r+1]=Z.get(r+1,0)+v
            for k,a in H.items():
                if r+k<=l:Z[r+k]=Z.get(r+k,0)+v*a*(-1 if i<j else 1)
        W=Z
    return W.get(l,0)

def trace(base,end):
    # coeff[m,j,p] = [t^(m-j) x^j lambda^p] W
    coeff={}
    def val(m,j,p): return coeff.get((m,j,p),0)
    for m in range(base,end+1):
        for p in range(N+1):
            for j in range(2,m+1,2):
                s=(m-j+2)*(m-j+1)*val(m,j-2,p)
                for q in range(m-j+1):
                    s+=(-1)**q*(q+1)*val(m-2-q,j-2,p-1)
                if s: coeff[m,j,p]=F(-s,j*(j-1))
        T=[F(0)]*(N+1)
        for (a,j,p),v in coeff.items(): T[p]+=v*monomial(a,j,m)
        if m==end:return T
        w=sum(comb(m,j)*(-1)**(j//2) for j in range(0,m+1,2))
        if not w: assert not any(T), (base,m,T)
        for p in range(N+1):
            c=-T[p]/w if w else F(int((m,p)==(base,0)))
            if c:
                for j in range(0,m+1,2):
                    coeff[m,j,p]=val(m,j,p)+c*comb(m,j)*(-1)**(j//2)

def symbolic(base,end):
    # convert lambda -> X + 1/4, X=partial_theta^2
    p=trace(base,end)
    return [sum(p[j]*comb(j,k)*F(1,4)**(j-k)
                   for j in range(k,N+1)) for k in range(N+1)]

if __name__=="__main__":
    a=symbolic(2,10)
    b=symbolic(6,14)
    assert a == [F(0),F(1,405),F(1,405)]+[F(0)]*(N-2)
    assert b == [F(64,9009),F(244,45045),F(-4,1287)]+[F(0)]*(N-2)
    print("32*T10, center 2:", *a[:3])
    print("128*T14, center 6:", *b[:3])

```


### Supplementary analytic chart and pulse estimates

## S2. Analytic reference wall and global deformation chart

Start with the positive open arm of the examples in O or its non-$J$ variant. Work with the full $A$-wall, whose two arms lie in $x>0$ and $x<0$ and meet $x=0$ just on the circle. The sixth coefficient can be a nonconstant trigonometric polynomial as after the $\cos\theta$ adjustment to the central rotational collar in O6. One can always arrange this by arbitrarily small preliminary smooth changes in any required finite norm and with the required parity, since the pressure inequalities and the spectral correction neighborhood are open. To break $J$ one can impose a strict asymmetry on a patch, also an open condition. The exposed positive arm is connected, as for the one-seam examples of O. Indeed deleting one separating circle from a connected closed surface gives two connected sides.

We first approximate by a real analytic reference surface $\mathcal S$ having the same edge jets through degree six. In a tube at the circle write $\rho=R(x,\theta)$. The coefficients in $x$ of $R^2$ through order five are constant and its coefficient of order six is a trigonometric polynomial. This follows by the invertible change from $u$ to $x=(u-H)/\sqrt2$ and $\rho=b+(u+H)/\sqrt2$. Write $Y=(y,z)$ and $n(\theta)=(\sin\theta,\cos\theta)$. Let $P_5^*(x)$ be the polynomial through degree five of $R^2$ and take a real polynomial $P_6^*(Y)$ whose values at $Y=b n(\theta)$ give the sixth coefficient. Near the wall consider
$$
 F_0=\rho^2-P_5^*(x)-x^6P_6^*(Y),\qquad F=F_0-x^7 B(X).
$$
One can choose $F$ to be a smooth defining function with correct sign, increasing toward the fluid. Indeed near the circle put
$$
 B(X)=\big(R^2-P_5^*(x)-x^6 P_6^*(R n(\theta))\big)/x^7 .
$$
The quotient is smooth and $\partial_\rho F>0$ there. Away from the circle extend $F$ smoothly as a defining function using a partition of unity with consistently oriented defining functions. The corresponding quotient $B$ is smooth since the rest of the wall stays off $x=0$ outside a smaller collar. Use a compactly supported smooth extension of $B$ from a smaller tubular neighborhood. In the $J$-even case perform this construction on the positive wall and a short negative collar with an even extension of its germ if needed. One may first use a smooth $J$-symmetric full reference wall before the independently chosen buried adjustments of O8. Alternatively retain the positive data and reflect-average the defining function where only the reference for the negative collar is needed. A fixed buried shape may be joined back by ordinary smooth interpolation at small displacement inside a negative collar. No symmetry of the final buried wall is needed here.

Approximate $B$ by normalized real Gaussian convolution
$$
 B_\eta(X)=(\pi\eta^2)^{-3/2}
       \int_{\mathbb R^3}\exp\big(-\textstyle\sum_i(X_i-Y_i')^2/\eta^2\big)
                       B(Y')\,dY' .
$$
This is entire and converges in every fixed finite real norm. The zeros of $F_0-x^7 B_\eta$ in a smaller tube give the desired reference surface by the implicit function theorem in normal coordinates. Only this embedded nearby copy is used. The terms through order six on it are unchanged. For an open reference arm this procedure is applied on a slightly larger surface with negative collar, and the normal comparison with the original wall gives the smooth joining just described. The seams coincide, since the defining equations on the plane near the circle are identical. Geometry, the strict pressure tests and any open spectral correction conditions persist by taking a sufficiently close approximation in a fixed finite norm, using E for the pressure tests. Subsequent global analytic motions will be made on this fixed reference arm.

A preselected cap where the initial wall admits a defining function analytic in a neighborhood disjoint from $x=0$ may be retained to high accuracy in a fixed smaller complex neighborhood. Take $F$ equal to that defining function there. Then $B$ is analytic there too. For complex $X$ close to a smaller compact cap, localize the real Gaussian integral to a box centered at $\Re X$ within that analytic neighborhood. Shift the box to imaginary part $\Im X$, one coordinate at a time. Each connecting side integral is exponentially small since the squared real side distance exceeds $|\Im X|^2$ by a fixed margin. The omitted real tail has the same bound. On the shifted box the kernel is the real Gaussian and the integral converges uniformly to $B(X)$ by continuity. A finite cover and the complex implicit function theorem give convergence of the cap graphs in fixed smaller complex charts. For a cap away from the axis of a translated spherical or slightly ellipsoidal end with center $(R_*,0,0)$, $R_*$ large, these neighborhoods may be chosen of fixed small size independently of $R_*$. Use the ordinary quadratic defining function on the cap in translated coordinates. The size of $\eta$ for a desired tolerance can depend on the whole fixed example.

### Coordinates on the reference arm

For each point with $x>0$ put
$$
 E_x=\exp(-1/\sqrt x),\qquad
 \rho_*=(y^2+z^2+E_x^2)^{1/2},\qquad
 v_*=(\rho_*-b+x)/\sqrt2,\qquad
 U_*=\tfrac12\big(v_*+\sqrt{v_*^2+E_x^2}\big).                \tag{S2}
$$
All roots are positive on real points. In particular $U_*>0$ even where the original meridian coordinate is negative, and the formulas are analytic at $Y=0$. Displace the reference point by the real scalar $P$ times the fixed vector
$$
                  \frac1{\sqrt2}(-1,Y/\rho_*).
$$
In the seam chart of $\mathcal S$, with parameter $u$ and graph $H_0(u,\theta)$, the new coordinates are exactly
$$
 u_{\rm new}=u+\ell(u,\theta)P,\qquad
 a_{\rm new}=H_0(u,\theta)+(1+\ell(u,\theta))P,\qquad
 \ell=\tfrac12(\rho/\rho_*-1).                               \tag{S3}
$$
The azimuth is unchanged in the collar. These formulas add all controls in the *same reference chart*. They do not successively reparametrize the wall.

There are fixed complex sectors as in (S1) with slightly larger margins on which $U_*=u+\text{flat}$, $\ell=\text{flat}$. More precisely both errors are bounded by $C\exp(-c_0/\sqrt{|u|})$, also after any fixed finite mixed derivatives upon decreasing $c_0$. Indeed $x=(u-H_0)/\sqrt2$ and $\rho=b+(u+H_0)/\sqrt2$ are analytic and $H_0=O(u^3)$ here. Use the branches close to the positive real values, expanding each square root around its nonzero leading term after factoring $u$ in the last one. Polynomial losses in $1/|u|$ are absorbed by the exponential bound. These estimates also hold on a fixed initial strip in $\theta$ for just the reference functions. Thus the **whole jet** of the actual wall as a graph in its physical coordinate is exactly that of $H_0+P$. The difference in graph parameters has zero jet. On the negative side of the seam use ordinary smooth extensions with these jets.

### Dependence of the physical coefficients

For the exterior pullback set $J_1=\ell P$, $J_2=H_0+(1+\ell)P$ in the collar and use
$$
               u=U+J_1(U,\theta)+J_2(A,\theta),\qquad
               a=A+J_1(A,\theta)+J_2(U,\theta) .              \tag{S4}
$$
This is the exact chart for the displaced faces, with identity derivative at the corner. On the rest of the fixed arm use smooth extensions of the vector displacements to a neighborhood and cutoffs in fixed coordinates. They can be joined to (S4) by a partition of unity on the domain since the specified boundary displacements agree on overlaps. The pullback is an analytic function of the reference displacement in the small Lipschitz neighborhood needed to invert the exterior equation. Specifically one can use fixed tubular extensions away from the seam, with undisturbed enclosing sphere, and the matrices and Jacobians in the weak equation depend analytically on the first derivatives. The unperturbed truncated exterior operator is invertible by the outgoing argument of O2. Small enough changes preserve this by its Neumann series.

The estimates for the physical $c_j$, $j\le m$, for $m\ge6$, in the proof of E hold with input $C_u^m C_\theta^{s+2m+6}$ in the collar and the additional ordinary $C^1$ bound on the rest of the arm, for output in $C^s$ on the circle. To check the slight chart change, $J_1$ has zero jets, and (S4) is identity plus $O(R^2)$ with all the derivative bounds used in (E9)–(E11). In the trace lift in the expansion proof one evaluates on $(u,a)=(U+J_1(U),J_2(U))$. Only jets through $m-1$ can contribute in orders through $m$ since the field begins in degree two. The unchanged Taylor calculation therefore applies, with the same order of the remainder and its first two scaled derivatives, also on complex parameter balls. The analytic extraction argument of E is unchanged. This avoids differentiating an inverse reparametrization of a varying merely smooth graph in a fixed finite norm.

## S3. Analytic extensions of a single prescribed jet

For positive real $s$ put
$$
        \zeta_*(s)=\exp\big(-\sqrt s\,\exp(-1/\sqrt s)\big).
$$
It continues to $|\arg s|<\pi/2+3\epsilon$ for a small fixed $\epsilon>0$ with principal roots. On closed smaller sectors
$$
 |\zeta_*(s)|\le C e^{-c_1\sqrt{|s|}},\qquad
 |\zeta_*(s)-1|\le C e^{-c_1/\sqrt{|s|}}\quad (|s|\le1).
$$
Indeed $\Re\sqrt s$ and $\Re(1/\sqrt s)$ have uniform positive lower bounds relative to their moduli there, and at infinity $\sqrt s\exp(-1/\sqrt s)=\sqrt s-1+O(|s|^{-1/2})$. The bounds persist under fixed scaled derivatives on still smaller sectors.

For an integer frequency $l$ set
$$
 T_l(X)=\big((z+i\,\operatorname{sgn}(l)y)/\rho_*\big)^{|l|},
 \quad T_0=1,\qquad
 \eta_l=\tau/(1+|l|)^B,\quad B\ge4 .
$$
Use an integer $B$ at least as large as needed in each step of C4. For a real function $v=\sum_l v_l e^{il\theta}$ define the positive-arm scalar field
$$
 \mathcal U_r^\tau v
     = U_*^r\sum_{l\in\mathbb Z}v_l T_l(X)
                            \zeta_*(U_*/\eta_l) .             \tag{S5}
$$
Take the cosine subclass when $J$-symmetry is imposed. At any fixed frequency this has exactly the seam Taylor term $u^r e^{il\theta}$, all remaining terms flat, by (S2)–(S3). On the negative collar use the ordinary smooth compact extension (C.9) with the same frequency scales and jets. There is no change to the smooth joining at the seam in the physical graph by (S3).

Here are the estimates, including the ones needed at finite angular regularity. On a sector as in (S1) the absolute value of one positive summand without $v_l$ is bounded by
$$
           C_r |u|^r \exp(-c_2\sqrt{|u|/\eta_l}) .            \tag{S6}
$$
In fact $T_l=e^{il\theta}(\rho/\rho_*)^{|l|}$ in this chart. The possible growth is at most
$\exp(|l|(c\sqrt{|u|}+C\exp(-c_0/\sqrt{|u|})))$,
absorbed by the damping factor upon decreasing the fixed sector radius and $c$. This can be done uniformly for $B\ge4$ and $0<\tau\le1$. For fixed $r$ we absorb $|U_*/u|^r$ into $C_r$. On any compact part of the open positive arm away from the seam, there are fixed complex charts with $U_*$ bounded away from zero in a small sector about the positive axis and $|T_l|\le C_0^{|l|}$. The damping there is at least $\exp(-c_3(1+|l|)^{B/2}/\sqrt\tau)$ up to the constants in the estimate. It controls this growth, also on the preselected translated cap in S2. There the fixed neighborhoods can be taken in translated coordinates since $x$ is large, $\rho$ bounded away from zero and $U_*$ large positive on the real cap. These estimates imply holomorphy and convergence on fixed smaller complex neighborhoods for each summand series. Supremum norms away from the seam tend to zero faster than any power of $\tau$ for amplitude bounded in $C^0$, with the integer $r$ and the geometry fixed.

On the real collar the $(i,q)$ mixed derivative of the summand without $v_l$ is bounded by
$$
                     C_{i,q,r}(1+|l|)^q\,\eta_l^{\,r-i}.       \tag{S7}
$$
For $u\ge\eta_l$ use Cauchy estimates with circle sizes $c'u$ in $u$ and $c'/(1+|l|)$ in $\theta$. On the latter disks, even where wider than (S1), the reference flat estimates remain valid by the fixed reference strip, and the pure Fourier factor is bounded. The damping controls the other factors as above. For $u<\eta_l$ first subtract $u^r e^{il\theta}$. The remainder on these disks is bounded by
$C_r u^r\exp(-c_4\sqrt{\eta_l/u})$.
Indeed the errors from $U_*/u$ and the power of $\rho/\rho_*$ are exponentially flat in $1/\sqrt u$ even after a polynomial factor of $1+|l|$, since here $1+|l|\le u^{-1/B}$. The remaining error uses $\zeta_*-1$. Cauchy estimates yield (S7), with the subtracted polynomial satisfying the same bound directly. Thus smooth inputs give smooth real graphs up to the seam by termwise differentiation. In the norms of C4 this proves exactly
$$
 \|\mathcal U_r^\tau v\|_{C_u^k C_\theta^{s+L}}
  \le C\tau^{r-k}\|v\|_{C^s},\qquad
         k<r,\quad B(r-k)>L+1,                               \tag{S8}
$$
with the extra $C^1$ away from the collar included for $k\ge1$. Conversely, for a previously fixed $\tau,B$ there is a finite loss independent of $s$ for every fixed $k,L$, namely input $C^{s+L+B\max(k-r,0)+2}$ suffices. These are the two extension bounds used in C4. For the complex seam norm, (S6) gives
$$
         \sup_{(S1)} |u|^{-2}|\mathcal U_r^\tau v|
                   \le C_r\tau^{r-2}\|v\|_{C^2}\qquad (r>2).
                                                                    \tag{S9}
$$
On previously fixed extensions this is continuous in $C^2$. The estimates are on the positive reference chart, before taking its physical graph parameter.

## S4. A rapidly decaying pulse in place of the compact annulus

Let $m=6,10,\ldots$. Use a real profile on $s>0$
$$
             \chi(s)=(a_0+a_2s^2)e^{-\sqrt s-1/\sqrt s}
$$
with the two moments of (P.1), integrated on $(0,\infty)$. They determine $a_0,a_2$ because the moment matrix is the positive definite Gram matrix of $1,s^2$ for the weight $s^{-m}e^{-\sqrt s-1/\sqrt s}$. The profile is holomorphic in the same sectors as $\zeta_*$ with rapid decay at both ends, including after fixed scaled differentiations.

For a real trigonometric polynomial $D(\theta)=\sum d_l e^{il\theta}$ take the positive reference scalar
$$
            P_\delta=\delta^{m-3}\chi(U_*/\delta)
                                           \sum_l d_l T_l .    \tag{S10}
$$
Use zero on the negative side. The pulse is flat at the seam. Its $C_u^k C_\theta^j$ norm is $O_j(\delta^{m-3-k})$ for fixed $k,j$. On (S1) the supremum of $|u|^{-2}|P_\delta|$ is $O(\delta^{m-5})$, and its complex bounds on the compact remainder decay faster than any power of $\delta$. Finitely many such columns with parameters on a bounded set are allowed.

**Pulse assertion.** With (S10) in the reference chart, the conclusion of Lemma P including (P.3) and (P.4) is unchanged. In (P.11) use the present $\chi$ on the half-line. This also holds for the varying baselines required for C4 and its nonsymmetric version.

We give the estimates for transferring P. For the current baseline use physical meridian variables and its flattened coordinates $(U,A)$ as in E. On its positive arm, the displacement per pulse amplitude has $u$ component flat and $a$ component equal to
$\delta^{m-3}\chi(u/\delta)D(\theta)$
up to a flat remainder. More precisely for every fixed integer $N$, on dyadic shells of radius $r$ near zero the error in either component, including the entire $u$ component, is at most
$$
 C_N\delta^{m-3} r^N
                     \min\{(r/\delta)^N,(\delta/r)^N\}          \tag{S11}
$$
in any required finite number of scaled meridian and unscaled angular derivatives. Indeed $U_*$, the original $u$ on the reference and the current physical $u$ differ by flat terms from (S2)–(S3), and $T_l-e^{il\theta}$ is flat for each of the finitely many modes. All arguments compared are positive and comparable. Use the mean-value formula in their logarithms together with rapid decay of the profile and its scaled derivatives. This proof uses only finitely many baseline bounds and persists under the indicated two parameter derivatives when the earlier chart varies. For the whole displacement rather than its error the bound is (S11) without the factor $r^N$.

In the flattened collar extend the positive-face displacement by multiplication by $\beta(A/U)$, where $\beta$ is smooth, one near zero and supported in $[0,1/2)$, using the face values at $u=U$. Add the reflected term. Outside a smaller collar join to a fixed smooth extension of the rapidly small displacements. This is the exact linear displacement of the faces at the baseline, including its tangential component. It is smooth and flat at the seam. Write
$$
     M_N(s)=\min(s^N,s^{-N}).
$$
The displacement $V$ is bounded on the shells by $C_N\delta^{m-3} M_N(r/\delta)$ and its first derivatives by $C_N\delta^{m-4}M_N(r/\delta)$, with all the fixed scaled derivative versions by increasing the initial $N$ as needed. All subsequent estimates can use any fixed $N$ in this decay factor. In particular each finite upper bound is uniform as $\delta\to0$ on the specified families.

### Energy and coefficient bounds

Use a complex amplitude $z_0$ in $|z_0|\le\epsilon_0\delta^{4-m}$ in the exterior pullback, as in P2. The principal changes remain small for the fixed outgoing inverse at small $\epsilon_0$. On a shell $r$ the changed form minus the baseline has coefficients, including their angular derivatives, bounded by $C_N M_N(r/\delta)$ in the collar, and the baseline field has $H^1$ size $O(r^2)$ there with the required angular derivatives by E. The sum of $r^2 M_N(r/\delta)$ over dyadic shells is $O(\delta^2)$ for $N>2$. Outside the collar the change is rapidly small. Thus the pulled-back field difference has global energy norm $O(\delta^2)$, also with fixed angular derivatives on a smaller collar by (E10) as in P2. The shell estimates are valid for every dyadic radius in this collar. In particular the difference is $O(\delta^2)$ on each such shell in fixed scaled $C^k$ norms. Indeed its zero-trace transverse $L^2$ bound on a scaled shell follows from the energy by angular-section Poincaré. The source in the scaled equation has size $O(r^2 M_N(r/\delta))$ in every needed scaled norm. The uniformly elliptic transverse estimates (E11) and their higher versions apply since all scaled coefficient derivatives are bounded and angular derivatives were estimated in energy. By Cauchy estimates, the material coefficient of order $j\ge1$ has energy and scaled shell bounds
$$
                       C(C'\delta^{m-4})^j\delta^2 .            \tag{S12}
$$
For the first two Eulerian coefficients these bounds persist by the explicit pullback correction of P2. For instance $V\cdot\nabla W$ is controlled on shell $r$ by $C_N\delta^{m-3}r M_N(r/\delta)$ in scaled norms, and the similar terms $V\cdot\nabla Y_1$ and $\nabla^2 W[V,V]$ have size bounded by $C\delta^{2m-6}$ with rapid decay in $r/\delta$ or its reciprocal. The scaled bounds sum for energy since the correction terms have that rapid decay.

There is one change to the proof of (P.7). The motion need not vanish anywhere on $0<r<c\delta$. Instead consider the **entire analytic pullback family** at transverse scale $\delta$ there. The scaled flattening differs from the scaled baseline flattening by $z_0 V/\delta$ with all scaled derivatives uniformly bounded, and this additional term is flat at zero. These statements follow from (S11) for the error and its bound without $r^N$ for the whole term. The scaled transverse Jacobian stays uniformly close to the identity for $\epsilon_0$ small. The tangential energies on the amplitude disk in this inner tube are $O(\delta^2)$ for the full pulled-back field, by the preceding bound and the same bound for the baseline. The proof of E applies in this scaled chart to the full family. In detail the scaled operator of (E1) has lower operator $\delta^2 L(\delta T)$ in physical scaled coordinates. The energy input with angular derivatives has already been obtained, and (E11) onward uses only transverse ellipticity and upper coefficient bounds. The extra smooth flattening term changes no physical wall or coordinate jet, and its uniform scaled bounds control all the remainders in (E14). The two face traces of the pulled-back total are exactly zero. Hence the extracted scaled coefficients are analytic on the disk with bounds $C\delta^2$. This argument also applies to the complex pullbacks since they have the same elliptic estimates after taking real parts.

Undo the radial scaling and $\log r=\log\delta+\log(r/\delta)$ and take the Cauchy coefficient at order $j$. For each free degree $l\le m$ we get the bound
$$
         C\delta^{2-l}(C'\delta^{m-4})^j (1+|\log\delta|)^{N_0}
                                                               \tag{S13}
$$
in each required finite angular norm. This gives all the small lower terms and all the Taylor tail estimates in P2. For the first two Eulerian coefficients, flatness of the displacement at the seam means that their edge series equal the differentiated physical ones for each fixed $\delta$. To see this, in the material expansion differentiate using the analytic parameter estimates of E. Every coordinate correction contains a factor of $V$ or its derivatives and is flat to arbitrary finite order by the bounds on the field derivatives on small annuli. There is therefore no extra term at any fixed order. At $l=m$ the terms of order at least two for $m>6$ are $O(\delta^{m-6}(1+|\log\delta|)^{N_0})$ on bounded parameter sets. The terms of order at least three for every $m$ are $O(\delta^{2m-10}(1+|\log\delta|)^{N_0})$ there.

### Linear and quadratic terms

The Green identity of P3 uses the Eulerian solutions, which still solve the baseline equation in the open collar. Their traces are obtained by differentiating the zero value at the displaced points of the fixed reference wall, namely
$$
 Y_1=-V\cdot\nabla W,\qquad
 Y_2=-V\cdot\nabla Y_1-\tfrac12\nabla^2 W[V,V].
$$
All gradients in this display are in the meridian variables. By (S11) these have the leading expressions of (P.6) with $F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta)$, up to terms negligible to every algebraic order of $\delta$ after integration against the finite singular test. In fact each error factor from (S11) affords an arbitrary power of $u$ times rapid decay in $u/\delta$ and its reciprocal. Differentiated fields have at worst fixed inverse powers of $u$ in any of the needed norms by (S12) and E. This proves the assertion by the change of variables $u=\delta s$. The singular test construction and the inner-cylinder constant term of P3 use just the unchanged edge jets and the expansions above. Lower and bulk errors tend to zero by (S12)–(S13). Hence (P.9) holds. Substituting (P.10) and using the two exact half-line moments gives the same linear term as in (P.3), since truncation at the outer collar radius costs $O(\delta^N)$ for every fixed $N$. The wall expansion errors are $O(\delta(1+|\log\delta|)^{N_1})$ by integrability against $|\chi(s)|$ with arbitrary fixed powers and log powers of $s$. Angular derivatives are handled by the same integrations by parts in the test as in P3.

At $m=6$ the scaled first coefficient $\delta^{-4}Y_1$ converges on every compact annular range to $c(\theta)D(\theta)\mathcal U(s,v)$ exactly as in P4. The uniform estimates needed there are (S12). The limiting real harmonic profile has finite energy and trace $-2s\chi(s)$ on one face and its reflection on the other. It exists and is unique by the strip argument of P4, since the trace and its logarithmic derivative decay rapidly at both ends, so the constant-in-angle lift has finite strip $H^1$ norm. For passage under the singular integral, (S12) gives
$$
            |(Y_1)_a|\le C\delta^4/u
$$
on the wall in the whole smaller collar, also in any fixed number of angular derivatives. The resulting term after $u=\delta s$ is dominated by $C s^{-8}|\chi(s)|$, integrable at both ends. The $W_{aa}$ term is $O(\delta^2)$ in that integral by (P.10). Thus the same real $\kappa$ formula (P.11) holds with this profile and the new $\chi$. In particular the quadratic term is a real multiple of $cD^2$ and has zero imaginary projection against $\bar c$.

The varying-baseline argument uses separate baseline and pulse parameters. For finite lists of previously fixed controls converging in the required smooth norms with two parameter derivatives, the shell estimates (S11)–(S13) hold also with those derivatives. In fact (S3) is linear in the controls and the inverse change to the baseline meridian parameter is uniformly smooth with the finitely many additional derivatives needed in (S11). Differentiation of the inverse change introduces only flat factors at the seam because the parameter change in $u$ is flat. Thus the differentiated form differences still have the shell weight. Differentiating the inverse equation as in P4 preserves the $O(\delta^2)$ energy bounds, and the parameter-differentiated chart estimates of E yield the same bounds after extraction. One may also use bounded complex variations of the scaled chart coefficients for the local estimates after taking these finite real derivatives. The Green formulas are used on real baselines, where the lower, bulk and rapidly small terms just estimated retain their bounds. Compactness on each scaled annulus with two parameter derivatives gives convergence with one derivative by uniqueness of the limit profile. The integrable bound $C s^{-8}|\chi(s)|$ persists for those derivatives. This proves (P.3)–(P.4) for (S10), including one derivative in the actual parameter. A fixed finite vector of amplitudes obeys the same proof on a complex polydisk after decreasing $\epsilon_0$, with quadratic term at $m=6$ obtained by using the combined trigonometric polynomial.

# Analytic positive arm in the two-sided all-order construction

## V1. Scope and reference charts

**Proposition V.** Theorem N can be achieved with the entire open positive arm real analytic and with no rotational open patch there. Its graph in the physical seam coordinate extends to a sector of the form (S1) of the analytic exterior chapter, with $|H|\le C|u|^2$ and hence satisfying the wall extension requirement of (NC1). Both conormal jets still agree to all orders on the same geometry. The strict end and neck regime of N is retained, so this change of regularity alone cannot overcome a remote obstruction on that geometry.

We detail the transfer, since two different wave problems, the chamber retuning and their angular tails must be preserved. Use S2–S4 of [edge-sector.md](../cr-edge-20261221/edge-sector.md) for the regularized analytic charts and the elementary flat and sector estimates there. We work **after** obtaining the smooth Theorem M at fixed positive $b,\eta$, using the small neighborhood and the final paragraph of M3. Constants may depend on this fixed pair. Use the scaled variables of F, with cylindrical radius $R_c$ and scaled axial coordinate $X$; thus the formulas of S use seam radius one. Rescaling back to physical units only changes constants.

The reference here is a rotational analytic approximation $\mathcal S$ of the original rotational F–M base wall, before its nonrotational perturbations. Approximate in every prescribed finite norm by the Gaussian construction of S2 preserving the first six jets. The defining function in the collar has fixed coefficients through six in the axial variable and a smooth remainder divided by $X^7$. All extensions can be rotational by averaging, and the Gaussian approximation commutes with rotations. The surface to use is the embedded copy in the original tube. We use small meridional displacements over this fixed surface, keeping $J$ and the seam. The four end patterns from F2 and their amplitudes will be treated separately.

On the positive arm use $E_X=\exp(-L/\sqrt X)$, $L\ge1$, in (S2), and its $R_*,U_*$ in place of $\rho_*,U_*$. Use the vector $\mathcal D=(-1,Y/R_*)/\sqrt2$ of (S3) in these coordinates, $Y=(y,z)/b$. Increasing the fixed $L$ gives arbitrarily good approximation to the ideal graph vector near the original compact central support, where the radius is bounded below. In the seam chart the displacement by a scalar $P$ changes $(u,a)$ by $(\ell P,(1+\ell)P)$ where $\ell=(R_c/R_*-1)/2$ is flat. On the negative side use the ordinary scalar displacement in the $a$ coordinate, supported inside the usual larger central collar, with all its Taylor coefficients in the signed $u$ coordinate identical to those of $P$. The positive and negative changes thus join smoothly. In the base approximation below one may also extend the vector smoothly to the negative side by using $E_{|X|}$ near the seam and a cutoff away from it. Only the jets must coincide.

The original end patterns can be chosen meridional, of the finite angular orders in F2, with compact support away from the poles in the positive arm of $A$. Choose analytic approximations of these vector patterns on that open arm, of the same angular orders, flat at the seam, and zero on the negative arm. They can be taken as a combination of the axial vector and the vector $(0,Y)$, with analytic scalar coefficients. To construct the coefficients start with the original smooth coefficients, vanishing near the poles and the seam. Divide by $E_X$ off zero and extend by zero. Approximate their smooth extensions by Gaussians and project to the required circular modes by rotation, then multiply back. All these operations preserve real analyticity on the open arm. The projection is the integral over a compact circle of entire functions evaluated at rotated points. Thus convergence is available in every prescribed fixed real norm. A further factor $(X-X_*)^2$ can be put in each final coefficient by first dividing by it on the support. Here $X_*$ is a fixed level in the straight tube away from the original end patches. The end controls then have zero value and first jet there. This will be used in V4.

For fixed parameters the bordered inverses, the four-control derivative and the local field bounds persist under these small changes. Indeed the displacements have smooth tubular extensions away from the seam, supported off the fixed interior moment tests and the enclosing sphere. Use exact quadrant pullbacks near the seam as in (S4), with separate parameterizations of the two rays in the chamber. To be explicit, in a quadrant for which the first varied wall is $(s+\xi_1(s),f_1(s))$ and the second $(f_2(s),s+\xi_2(s))$, the chart is
$$
    p=U+\xi_1(U)+f_2(V),\qquad q=V+\xi_2(V)+f_1(U) .
$$
Here $\xi_1,\xi_2$ are flat and angular parameters are understood. The maps preserve the azimuth and can be joined to the other displacement extensions in fixed charts as in S2. Their wall values coincide on overlaps. Pulling back the forms thus uses only first derivatives and obeys the F5 analytic inverse proof. In particular the retuned parameters now solve the exact same matrix equation at the new reference; small low-norm changes of data merely change its small root. The neighborhood is chosen around the old solution with room for all these perturbations. All uses of the E coefficient extraction apply to these parameterized walls by the last part of S2: the flat coordinate terms have zero jets, and in the differentiated expansion the finite polynomial substitutions are in the exact moving chart. On the chamber there are two separate trace lifts as in F1. This avoids any assumption of analytic dependence of inverse reparametrization of arbitrary smooth graphs in a finite norm. For real motions the graph jets of the physical wall in its own coordinate are precisely those of the reference plus the scalar jets. The end patterns have no jet there.

Rotation of the entire graph in F6 now means rotation of the scalar functions and the meridional end patterns over $\mathcal S$. All reference charts are equivariant. For real angular shifts this is exact covariance with the incident pair, interior tests and moment values rotated as in F6. On a complex strip of width $c/M$ for input angular bandwidth $M$, the input norms under rotation are bounded by $e^c$ times the real norms for rotation-invariant norms, up to fixed chart factors. One can take the suprema in the real norms also over all real rotations. Then apply the trigonometric maximum bound to the translated input in each chart derivative, including smooth charts at the poles. The continuation is a trigonometric polynomial in the shift. In the form inverse proof one requires small changes from each *real* rotated configuration in Lipschitz norm. These are $O(c)$ times the fixed low bound by the same polynomial estimate and Cauchy's estimate for the shift derivative. The rotated end amplitudes and patterns have bounded finite angular orders. No retuning on a complex-rotated $J$-even subspace is asserted. The pulled-back inverse with the prescribed rotations supplies the bounded continuation of the real field evaluations. Thus F6 and K4 still give their true Fourier tails, with polynomial costs in the high norms. In the quantitative K4 proof one can shrink the radius by a fixed inverse power of the high bounds in these charts as before.

## V2. Analytic realization of moment and jet tables

On $t>0$ use the weight $w(t)=\exp(-\sqrt t-1/\sqrt t)$ and the jet cutoff $\zeta_*(t)=\exp(-\sqrt t\exp(-1/\sqrt t))$ of S3. Replace each compact dual in K2 by a linear combination of
$$
                          w(t)t^{-j}(\log t)^k
$$
with $j,k$ from the same full finite list. The moment matrix is the positive definite weighted Gram matrix on $(0,\infty)$ by the same independence proof. Replace $\zeta$ by $\zeta_*$ for the positive jet profiles. They have the exact same Taylor jet and rapid decay at infinity. The finite-part computations in K2 extend to the half-line since the radial weight at infinity is exponentially decreasing and the cutoff at zero differs from one by a flat term. The dual corrections therefore have the same scaling and fixed log powers. On the positive side calculate the desired moments and labels of the signed $\dot h(s)=-P+U$ in K2 and impose these conditions by the half-line profiles, including the zero finite parts of the jet controls. On the negative side use the compact radial construction of K2 for the signed $\dot h(-s)=P+U$. The two moment prescriptions are independent once the signed jets are fixed.

Promote a positive profile $F(s)e^{il\theta}$ to the scalar over the entire positive reference arm
$$
                   F(U_*)T_l,\qquad
       T_l=\big((z+i\,\operatorname{sgn}(l)y)/(bR_*)\big)^{|l|},
                       \qquad T_0=1 .                             \tag{V.1}
$$
Use conjugate pairs to impose real even inputs. This is analytic even at the axis, and has the required seam jets. A jet profile of degree $j$ has real size $O(\delta^j(1+|\log\delta|)^C)$, and a profile for moment $j$ has size $O(\delta^{j-1}(1+|\log\delta|)^C)$. In the following estimates denote these powers before the log factor by $\delta^a$. Each fixed radial derivative costs $\delta^{-1}$ and angular or spatial differentiation of $T_l$ costs a fixed power of $1+|l|$ per derivative. These estimates hold with real graph norms on the positive collar and the rest of the reference surface, by the S3 estimates or directly by differentiation of the scaled profiles. Away from a fixed smaller seam collar there is an extra factor $C e^{-c/\sqrt\delta}$ after decreasing $c$, since $U_*$ has a positive minimum there. In particular real estimates in each fixed finite norm for a general smooth angular amplitude cost finitely many of its angular derivatives, by summing the Fourier coefficients with polynomial weights.

We give details on the physical graph speeds for K3. On the real collar the current coordinate of a reference point at $u$ is $s=u+\text{flat}$, using the current displacement and the end patterns. The derivative of its graph height at fixed $s$ equals $\dot a-h_s\dot u$ at the corresponding reference parameter. Thus the contribution of (V.1) is $F(s)e^{il\theta}$ plus a flat error, in the physical signed graph variable. For any fixed $J_0$ and finite derivatives in $s\partial_s,\partial_\theta$, the error on this collar is bounded by
$$
 C_{J_0}(1+|l|)^C\delta^a(1+|\log\delta|)^C
                          s^{J_0}(1+s/\delta)^{-J_0}.             \tag{V.2}
$$
Indeed $U_*,u,s$ have pairwise flat differences and are comparable, and the coefficient in the graph velocity is one plus a flat term. All differences have exponential flat bounds times finite background norms by the explicit chart and the end coefficients. On the real collar
$T_l=e^{il\theta}(R_c/R_*)^{|l|}$, and $|1-(R_c/R_*)^{|l|}|\le |l||1-R_c/R_*|$. The same polynomial losses suffice after the fixed differentiations. Use the mean-value formula on the logarithms of the comparable real arguments of the profiles and their rapid decay for $s>\delta$. This proves (V.2), including the polynomial jet part for $s<\delta$. The constants require only bounded finitely many derivatives of the current background. For large bounds $D$ the costs are polynomial in $D$ by the graph chain rules, since the coordinate derivative is bounded away from zero in the low neighborhood. On the negative arm the new direction may use the exact physical chart; flat reparametrization errors, if present, satisfy the same bound.

Consequently in K3 the additional error integrated against any fixed finite list of Laurent and log powers can be made $O(\delta^r)$ for every prescribed $r$ with a finite angular loss, by increasing $J_0$. Indeed split at $\delta$ and use (V.2) with $J_0$ larger than $r+n+3$ on both pieces. The extension of the model moments to the half-line adds only rapidly small tails at the outer cutoff. The absolute integrals of the discarded positive-order products stay $O(\delta^{1/2}(1+|\log\delta|)^C)$ times a finite angular norm by direct scaling of the profiles. The end change has size $O(\delta^2(1+|\log\delta|)^C)$ times that norm, by the Hadamard estimate (G.6) on this fixed geometry with the first derivative of the wall fields $O(s)$. The formula on these supports follows by the cutoff argument of K3, and the tails outside the collar cost arbitrary powers. The nonzero end pattern in the collar is itself flat, with every fixed angular derivative, so all its singular moment pairings are bounded times this same small end change. The $L^2$ face norm of the central differentiated trace costs $O(\delta^{1/2}(1+|\log\delta|)^C)$ as in G2 by the factor $s$ and profile scaling. Apply G2 in the collar, with the remaining smooth away-from-seam part controlled by the physical inverse. Thus (K.5) holds with a fixed finite angular loss on the controls. This costs only fixed powers of the angular bandwidth or strip-width inverse **before** selecting the radial exponent in M3. In K4 the same proof uses the shrinking test radius, with the error past it bounded by powers of $\delta/r_0$ and fixed polynomial factors; take the support scale sufficiently small as stipulated there. No growing log factor enters the principal equations.

## V3. The high pulse and complex convergence

The strong estimate (K.7) for the restricted high pulse follows from the same argument, differentiating (V.2) in angular charts as needed. In the high pulse of N3 the factors $\delta^a$ are now $\epsilon^a$ with $a\ge m-6$. The form derivative bound used for (K.7) needs only first spatial derivatives with a fixed angular loss. The jet terms continue to be genuine analytic labels of the graph.

Here are the changes needed on the complex disk (N.4). The estimates on radial profiles hold for angular amplitudes in the fixed high real-coordinate norms, also complexified, by absolute summation with polynomial losses in $1+|l|$. They do not require complex angular arguments. In a collar extend a face displacement in flattened coordinates with a cutoff in the other coordinate divided by $\epsilon$, identically one near zero, and symmetrically or separately on the other face. This gives the exact quadrant substitution on a smaller tube of radius $c\epsilon$ including the jet displacements. For $r\lesssim\epsilon$ the scaled derivative estimates in N3 are unchanged. On a dyadic shell $r\asymp 2^j\epsilon$ with $2^j$ large the displacement derivative bounds have an additional factor $C_N 2^{-Nj}$ for every fixed $N$ by the decay in the face parameter and the cutoff in the other coordinate. These bounds allow the scaled shell derivatives needed for the form estimates and tangential differentiation. Away from the collar use the fixed smooth extensions of exponentially small data. The energy norm of the original fields on such shells is $O((2^j\epsilon)^2)$ by the degree-two start, so summing with $N>3$ retains the $O(\epsilon^2)$ forcing estimate of N3. The changed end parameters in (N.4) are $O(\epsilon^2)$ by the same bordered inverse argument. Their small nonzero tails are flat at the seam, hence obey the uniform inner scaled bounds. All choices of physical extension for these energy estimates can be made in the same reference domain by keeping the given chart in the inner tube and using cutoffs elsewhere. The local extraction uses that exact inner chart. Thus the Cauchy and interpolation estimates in N3 hold including for real background variations in these fixed reference coordinates, with only fixed extra angular derivative requirements. This proves the real estimates of both iterations on the analytic profile family.

For convergence on the open positive arm choose sector and strip as in (S1) in the reference seam variable, slightly inside the margins of S2–S3. On the compact remainder choose finitely many small complex neighborhoods as in S3. The geometric parameters of these neighborhoods are fixed after the initial analytic approximation. On each update impose
$$
                             M\sqrt\delta\ll 1                     \tag{V.3}
$$
for the bandwidth $M$ of that update and its radial scale $\delta$. In M3 and the final correction of N5 choose $D_0>6$ in addition to all previous lower bounds. For the intermediate high pulse use $\delta=\epsilon$, choosing $\sigma<1/4$ in N4 in addition to the previous restriction. Then the largest bandwidth of the pulse list, even at the last update, is at most $\epsilon^{-\sigma}$ times a fixed power of $|\log\epsilon|$, so (V.3) holds.

For a mode in (V.1) on the seam sector the angular growth and the regularizing factor are bounded by
$$
                 \exp\left(C |l|\sqrt{|u|}\right)
$$
as in (S6). This is absorbed by the large-argument damping $\exp(-c\sqrt{|u|/\delta})$ of the scaled profile under (V.3). On the compact remainder the growth $C^{|l|}$ is likewise absorbed by $\exp(-c'/\sqrt\delta)$. In the sector with the norm $\sup|u|^{-2}|\,\cdot\,|$, the resulting bound per profile is
$$
                    C\delta^{a-2}(1+|\log\delta|)^C .              \tag{V.4}
$$
Indeed at small argument the weighted moment profiles decay faster than powers and the jet profiles have degree at least seven; powers of the log in the dual weights do not affect these properties. On the remainder the bound is exponentially small in $1/\sqrt\delta$ up to fixed powers. Use the sum of these complex bounds over the angular components, multiplying each by the corresponding absolute angular amplitude. Thus truncation by deleting angular modes is continuous for the resulting absolutely summable series. Smooth rotational charts also give real $C^K$ convergence of the angular truncations by integration by parts in the rotation variable, including at the poles.

The finite-grade iteration of M3 and the background increments of N4 have summable costs in this complex sum norm. For (V.4) the worst power is $\delta^{-3}$ and the number of modes grows polynomially in the current $N$. Include this fixed extra loss in choosing the induction exponent. At N4 the *total* high pulse is used only once in passing to N5. Its complex cost is $O(\epsilon^{m-8}(1+|\log\epsilon|)^C)$ since the pulse amplitudes have bounded $C^2$ norm and hence bounded sums of Fourier coefficients. This tends to zero. At each fixed new grade the initial background angular truncation in N4 converges in the same complex sum norm, since the preceding graph already has this absolute convergence. Its complex error need only tend to zero; the arbitrary inverse powers in (N.6) are required only on the real graphs. Thus each successive grade can be arranged to have arbitrarily small total complex change, with the tail of the infinite sequence summable there. The fixed end patterns with convergent parameters also have convergent complex changes on these charts.

The sum defines an analytic open positive arm in the stated reference coordinates. For the actual seam coordinate, the difference $s-u$ is a sum of the flat $\ell P$ and the end-pattern coordinate changes. It is exponentially flat in $1/\sqrt{|u|}$ on the sector by the explicit factors, with the first $u$ derivative so bounded on a smaller sector by Cauchy estimates. For $s$ inside a slightly narrower sector and angular strip, solve for $u$ on a disk of radius a small fixed fraction of $|s|$ by contraction, shrinking the seam radius. The angular strip can be reduced by a fixed factor so the disk remains in the original region. This gives a holomorphic inverse. The resulting graph has the required quadratic bound. In real parameters all graph jets remain the signed jets used in the physical solve.

## V4. Obtaining the initial finite-grade graph and excluding rotational patches

We detail the approximation order in using M3. Start from the exact smooth output of M including the two perturbed central graph arms and its four corrected end values. In this construction the central scalar displacements are confined to a small central chart and vanish to degree six. The end changes originally have disjoint support. Fix $L$ in V1 large enough once. In particular **do not** send the scale of the regularizing $E_X$ to zero with the accuracy of the Gaussian approximation. To represent the desired smooth positive central graph $h_{\rm tar}$ over the smooth rotational reference graph $h_0$, solve for the smooth scalar $P$ by
$$
            h_0(u)+(1+\ell(u))P(u,\theta)
                                =h_{\rm tar}(u+\ell(u)P(u,\theta),\theta).
$$
This has a unique small solution since the derivative of the left minus right in $P$ is close to one for small $\ell$, with bounded derivatives on the fixed patch. It is zero outside the support and flat relative to $h_{\rm tar}-h_0$ at zero. On the negative side use $h_{\rm tar}-h_0$ with the ordinary graph vector. These scalars join smoothly in the signed chart and vanish to order at least seven. This solves the small tangential discrepancy exactly before approximation, so finite accuracy needs no change of $L$.

Take a large starting index $N_{\rm in}$ in the last paragraph of M3. The analytic rotational reference and end patterns of V1 can approximate the originals to any inverse power accuracy in prescribed fixed finite real norms. For the scalar on the positive arm divide the just prescribed function by $X^7$ near the wall and extend the quotient smoothly across the seam and into ambient charts. Approximate by entire Gaussians, multiply back by $X^7$, and truncate in the rotation variable at bandwidth $\lfloor\sqrt{N_{\rm in}}\rfloor$. All real errors can be made smaller than any prescribed fixed inverse power of $N_{\rm in}$ in any prescribed fixed finite norm. Indeed use the smooth extensions from the original fixed surface and take the Gaussian width arbitrarily small, then restrict to the nearby rotational reference. The angular projections have uniformly bounded costs from a norm two angular derivatives higher by summing Fourier coefficients, while the tails of the original fixed smooth extensions beat all powers. This gives finite angular bandwidth in the real reference parameters without requiring a complex uniform approximation at the seam. Extend the approximating scalar into a small negative collar using the same ambient formula there, joining back to the target negative scalar by a fixed cutoff where both approximate the original signed scalar. For this take the ambient extension above to represent that signed scalar on both sides of the fixed collar. Truncate the negative scalar in the same manner. The physical graph jets match because the positive extra coordinate changes are flat. All low norms and the requisite fixed higher real norms of the surfaces and displacement charts stay bounded independently of $N_{\rm in}$. The analytic reference and end factors may be chosen with uniformly bounded fixed real norms **before** multiplying by the explicit flat factors, since the originals divided by these factors vanish near the seam for the end patterns. The seed scalar approximants have just the finite angular modes and are analytic on each compact positive chart.

At the tube level $X=X_*$ impose additionally a small nonzero witness for angular dependence. Add on the positive arm the real analytic scalar
$$
                      t E_X\, z/b,\qquad t=N_{\rm in}^{-P},
$$
zero on the negative arm, with $P$ an arbitrarily large fixed integer. This is even under $J$ and flat at the seam. At $\theta=\pi/2$ its value is zero and its angular derivative is $-t E_X R_c$. The reference is rotational and arbitrarily close in $C^2$ to a straight cylinder near this level. The vector $\mathcal D$ has strictly positive radial component there, so at fixed physical axial coordinate the resulting radial graph has an angular derivative bounded below in magnitude by $c t$ at that point. In detail the radial change at fixed axial coordinate is given by the radial component minus the local radius slope times the axial component of the displacement vector. The original slope is zero and on the approximants arbitrarily small. Both the seed approximation errors on the tube and their first derivatives are chosen $o(t)$ since the old central control was zero there. The end patterns have zero first jets at this reference latitude. Their values and derivatives cost $o(t)$ also after the small point shift, by the factor in V1 and their bounded second derivatives.

With the seed graph retuned and the actual fields recomputed, all starting residuals through twelve have size $O(t)$ by the fixed-neighborhood energy and extraction estimates and continuity of the exact end correction. All constants for the real iterations and rotation strips are uniform here: the reference families, scalar and end patterns have bounded required real norms, the fixed regularizing parameter $L$ gives uniform bounds for the elementary factors on the real surface away from the seam, and the inverses and low pivots are strictly inside their neighborhoods by the smooth M solution. In particular $\min U_*>0$ off a fixed collar uniformly for the real approximating family. This minimum is needed only on the compact part of the positive arm. For complex convergence one may fix the complex neighborhoods **after** choosing the sufficiently accurate analytic seed. Any finite number of initial modes and updates is analytic on sufficiently small neighborhoods, and the summability estimates of V3 apply to all later modes.

Now use the quantitative proof of M3 at grade twelve, taking $P$ above the fixed threshold for its iteration and all seed approximations more accurate than $t$. The proof requires only the chosen fixed inverse-power bound to run the iteration, as seen directly from (J.19). The additional finite angular losses of V2 are included when choosing the radial exponent. On the tube witness the sum of the direct positive profile changes in $C^1$ is $o(t)$ by their exponential real damping there, even allowing the polynomial control costs. The retuned end parameters remain bounded and the corresponding end patterns keep their zero first jets. Hence the witness persists. Keep this particular seed and analytic positive representation fixed for the extension steps. The complex sums now converge by V3 and the perturbations at subsequent grades can be taken summably small also in $C^1$ relative to the strict witness.

The smooth limit from N5 has a connected analytic open positive arm. If a rotation field were tangent on an open patch, analytic continuation would give tangency on that entire arm. As in S, writing a Euclidean infinitesimal motion as $(\alpha+w\cdot Y,\beta-Xw+K Y)$ with $K$ skew, tangency and its axial derivative at the seam use $R_c=1+X+O(X^3)$ and vanishing angular variation there. They give $\alpha=0,\ \beta=w$ and $-w\cdot n=w\cdot n$ for every unit $n$ in the transverse plane. Only rotation about the axis remains, excluded by the witness. The same property holds on the reflected arm. The physical and all-order conclusions of N5 therefore hold with the analytic and nonrotational properties stated in V1.


### Supplement for the collar transfer

## N1. Fixed problems, signs and the pressure residual

All volume norms in the exterior are taken in a fixed large truncation when needed. The following details also apply when there are finitely many separate smooth closed Dirichlet components in the room, as a temporary intermediate step.

We recall the boundary estimates used here and give their proofs below in G2. With $T$ the exterior outgoing Dirichlet to Neumann operator on the whole $\partial E$ in the direction into $E$, an outgoing field $W$ with trace $\tilde f$ (zero extension of $f$ to the other face) has
$$
 \|W\|_{L^2(E\cap B_R)}\le K_R\|f\|_2,\qquad
 \Re\langle\tilde f,T\tilde f\rangle
      \le -\|\nabla W\|_{L^2(E\cap B_R)}^2+K_R^2\|f\|_2^2.           \tag{N4}
$$
Initially $\tilde f\in H^{1/2}(\partial E)$. For the first estimate solve the zero-trace exterior outgoing problem with arbitrary $L^2$ volume source supported in the truncation. Green's bilinear identity and symmetry on the sphere give the estimate by the $L^2$ normal derivative bound from G2. The real part estimate is integration of the energy identity, since the real part of the outer sphere map is nonpositive. Local $H^2$ up to the right edge gives $q\in L^2$. The far-field map is bounded from the $L^2$ boundary norm to the uniform norm by (N4), interior estimates on a surrounding sphere and outgoing Green representation. The map for both faces together is injective in the $L^2$ extension. Indeed approximating solutions converge in local $L^2$ up to the boundary by the first estimate, and smoothly on compact interior sets. Green representation outside a sphere passes to the limit. Zero far field gives zero solution by Rellich and continuation. Pairing the approximants with compactly supported smooth tests vanishing on the boundary, whose normal derivative on either open face is an arbitrary compactly supported smooth function there, gives zero limiting data by Green's identity. This proves injectivity, including for merely $L^2$ data.

In the room use the Hermitian form
$$
   b(w,u)=\int(\nabla\bar w\cdot\nabla u-\bar w u).
$$
It acts on tests zero on the buried wall. The bounded Robin trace perturbation of this form is Fredholm of index zero by compact trace into $L^2$ and the coercive shift by twice the mass. Homogeneous solutions have zero trace on $\Sigma$ by the imaginary part and then zero normal derivative there, hence vanish by Cauchy uniqueness. This proves solvability. The same imaginary part gives $\Phi=\sum_j\langle t_j,Ht_j\rangle$. Every Dirichlet mode at one has a nontrivial normal trace on the open face unless it is zero, by the same Cauchy argument. If both $g_j$ are in the real trace space, combine the two real modes with those normal derivatives as real and imaginary parts, and join to $Z$ on $\Sigma$. Values and same-direction normal derivatives agree. This is an $H^1_{\rm loc}$ solution on the entire exterior of $A$ with zero wall trace and the original outgoing scattered field. The seam is on the physical boundary and no interior source is introduced. By uniqueness and reflection through $M$ the far fields agree. Conversely equality implies, by Rellich, equality of the two physical totals on $E$, where the common total has zero trace on both faces and is $Z$. Restriction to the room gives two real modes with the indicated pressures. This proves the assertion about $d$, independent of weight. It also proves the zero interpretation of $\Phi$ by uniqueness of the two auxiliary problems.



## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).


## Z1. Auxiliary ingredients for varying clusters in the internal ball setting

We record details of the argument used repeatedly below. On a fixed circle isolating the two levels the Dirichlet resolvent from the dual energy space to $H^1_0$ has a uniform bound from the spectral ratio $(1+\lambda)/|\lambda-z|$. Under the control diffeomorphisms, pulled-back mass and energy forms have uniform bounds for two derivatives, by their first-spatial-derivative formulas on fixed supports. Thus a common small parameter ball suffices by Neumann series. Contour projection with the mass operator transports the frames, with uniform derivatives through order two after mass orthonormalization by inverse square root. In the differential of the two-by-two restricted energy matrix minus identity, the frame terms are paired with energy minus mass on a cluster tending to one, hence tend to zero. The form derivatives converge by strong energy convergence, giving the invertible limiting Hadamard matrix of O8. Iterating subtraction of the residual multiplied by the inverse initial derivative is a contraction with norm below $1/2$ on a sufficiently small ball of fixed radius with center drift tending to zero. Thus there are zeros tending to the origin. 

The selected three directions persist by local smooth convergence. Make the wall flat on small disks near these points if necessary. Removing the tangent-plane error of a smooth graph on disks of radius $\delta$ by a cutoff costs $O(\delta^2)$ in height and $O(\delta)$ in first derivatives with bounded second derivatives. Retune by the same three controls away from those disks. The normal derivatives still converge uniformly there. Indeed the transported eigenfunctions have bounded local $H^2$ norms by uniform $C^{1,1}$ charts, hence bounded $C^{0,1/2}$ norms. In flattened divergence form the coefficients are uniformly Lipschitz. Boundary $C^{1,\gamma}$ estimates for any fixed $0<\gamma<1/2$ on smaller charts give precompact first derivatives, and the energy limit identifies them. Equivalently one may apply local Dirichlet $W^{2,4}$ estimates in these charts with bounded first order coefficients, using $H^2$ first to put gradients in $L^4$. Such estimates follow on small patches by freezing the continuous principal coefficients, using the constant half-space Dirichlet estimate and absorbing the small second-order perturbation. We can ensure flat disks around three centers $y_l$ with the stated strict cone property, spectral controls clear of all the disks, and the complete doublet restored. Freeze this smooth domain $\Omega$, its orthonormal real basis $u_1,u_2$ and the controls. Write
$$
       \beta=(\partial_\nu u_1,\partial_\nu u_2),\qquad
                         p_l=-\beta(y_l),\quad l=1,2,3.
$$
In particular $\Omega$ is a topological ball with connected smooth boundary.

## Z2. A fixed collar and boundary controllability

Inside $Q^0$ take a thin **fixed** layer $S$ covering the entire exposed face, extending to and retaining the original right-angle seam. The layer is separated from $\bar\Omega$. Use a smooth inward collar of $\bar\Sigma$, with transverse parameter $v\ge0$ and boundary starting at $v=0$. It can be chosen so that the fibers from the seam run along the original buried face. In the smooth quadrant chart take the exact coordinate fibers there and extend the transverse vector field by the inward normal away from the edge. The flow gives this collar by compactness, transversality and the local model.

Take $0<v<h$ and round the corner of the inner end with the old buried arm away from $v=0$, on scale $h$, retaining the whole layer through $h/2$. In the collar coordinates the bend can be chosen monotone as a section joining the vertical side and inner end with constant tangents near the ends. Thus fibers run through intervals. Choose $h$ small enough that the first Dirichlet level exceeds $3$, by integrating along fibers from the zero face. Make a small interior patch of the inner end flat by a local change away from all other boundaries, retaining the gap, product topology and coverage to depth $h/3$. Denote a smaller open flat patch by $U$. All this is at fixed positive distance from $\bar\Omega$ and the layer will not change in a neighborhood of the exposed face. The buried boundary of $S$ is a disk.

The region between $S$ and $\Omega$ inside $D$ is connected. For the layer alone this follows by detouring over its connected inner boundary inside $D$, since its ends reach $\partial D$ only along the rim of that inner disk. The same detour works around the separated interior ball. More explicitly, an interior path can be chosen transverse to the smooth inner boundary pieces it meets, away from the seam, and each excursion replaced by a path close to a compact arc on the connected face, on the desired side. Each of these detours can avoid the other body. The same argument lets us reserve a small patch and neighborhood at the spectral controls.

Define $T_S f$ to be the outward normal derivative on $\Sigma$ of the solution of $(\Delta+1)w=0$ in $S$ with Dirichlet values $f$ supported on $U$ and zero elsewhere. For **every nonempty open subdisk** $U'\Subset U$,
$$
       \overline{T_S(C^\infty_c(U';\mathbb R))}^{\,L^2(\Sigma)}
                                = L^2(\Sigma;\mathbb R).            \tag{Z3}
$$
The proof does not require continuation of the target through this layer. Approximate an orthogonal test $v\in L^2(\Sigma)$ by smooth compactly supported data on the open face. Solve the homogeneous Dirichlet extension problem from these approximants, with zero trace elsewhere.

The solutions converge in $L^2(S)$ by transposition against the Dirichlet volume inverse. This inverse maps $L^2$ to $H^2$ by the gap and the right-angle estimate G2, hence its normal trace is bounded in $L^2$. The convergence of the extensions is smooth up to compact subsets of $U$ by local homogeneous estimates (also by odd reflection there). By Green's identity the normal derivative of the limit is zero on $U'$, with zero Dirichlet values there. Cauchy uniqueness forces a zero limit on $S$. Green's identity with zero-value tests realizing arbitrary smooth compactly supported normal derivatives on the open face $\Sigma$ gives $v=0$. This proves (Z3).

This argument gives a real kernel $K_S(\cdot,z)$ of $T_S$ that is smooth in $z$ on $U$ with values in $L^2(\Sigma)$. Indeed the transposed map takes $L^2(\Sigma)$ to functions bounded with every derivative on compact subsets of $U$. Use Riesz representation of evaluation, with derivative estimates and Taylor remainders to verify norm smoothness. Throughout the argument the estimate at a right edge can be obtained by flattening a face by normal coordinates and reflecting its zero Dirichlet solution oddly across that face. Normal-tangential principal coefficients vanish there and the reflected coefficients are Lipschitz. Orthogonality makes the other face $C^{1,1}$ after reflection. The local Dirichlet $H^2$ estimate on this smoothness class follows by testing tangential difference quotients in flattened charts and solving for the remaining second derivative. Thus none of the remote-kernel arguments requires smoothness at the edge beyond the hypotheses.

## Z3. A one-patch version of the positive port construction

This and the next two sections rederive the needed small-window mechanism of R848 (R2476, Appendix IV) for the crossing geometry. In place of a preassigned continued collar trace use (Z3). At stage $j$ take a subdisk $U_j\Subset U$ of radius tending to zero. Choose a real pair $f$ supported smoothly in it with $\|T_S f-g\|_2<1/j$, acting componentwise. All magnitudes and derivatives of $f$ may depend on $j$. There are smooth positive weights $w_l$ on a compact disk in $U_j$ containing its support with $\sum_l p_l w_l=f$ there.

Use a fixed real right inverse of the two-by-three matrix of the $p_l$, adding a sufficiently large positive multiple of a strictly positive kernel vector. By quadrature and norm continuity, choose finitely many distinct pairs of sites $(Y_i,Z_i)$ on the three flat reservoir disks and on the receiving subdisk respectively, with all sites distinct on each side, and weights $b_i>0$ such that
$$
 \left\|g-\sum_i b_i[-\beta(Y_i)] K_S(\cdot,Z_i)\right\|_2<2/j .     \tag{Z4}
$$
Indeed at each quadrature node use three sites arbitrarily near that node with weights equal to its positive area weight times $w_l$. Place their partner sites arbitrarily near the corresponding $y_l$. For this finite step the large total mass is fixed before the displacements are chosen.

We specify a routing that will permit the entire family to have genus zero. There is a smooth embedded product of a closed two-disk with a closed interval, between a disk patch of $\partial\Omega$ containing the entry sites and a disk patch within the flat part of the inner wall of $S$ containing the receiving sites. Its interior is in the intervening region, away from the controls, plane and seam. To construct it, enclose the three small entry patches in a larger disk in the reservoir boundary disjoint from the control patch. Such a disk is obtained by joining the three patches by a simple tree on the sphere, avoiding the control disk, and taking a narrow smooth neighborhood. Push off the disk along a short normal collar, then shrink the parameter disk smoothly to a small one in this collar. More precisely in collar levels use embeddings of the parameter disk in the original disk that start at identity, then become contraction in a fixed disk parametrization. At the other end do the same. Join the two small ends along a smooth simple interior arc normal near both ends. This arc exists by connectedness and polygonal perturbation off the collar parts, which can be chosen short after the arc has been selected. A sufficiently thin normal tube along the arc and a smooth choice of disk frames join the ends. One can pass from the contracted charts to round disks by interpolation on still shorter collars, since rescaled very small disks are close in $C^1$ to their invertible linear charts and those can be joined to round ones with consistent orientation. This constructs the product, with normal straight end coordinates near the flat patches.

Arrange small parameter disks centered on a common diameter, in any chosen order, so that their ends at time zero and one are centered at the specified $Y_i,Z_i$. This is obtained by changing the product parametrization through a path of disk diffeomorphisms constant near both ends. To see this, move a finite configuration by interior bump flows, one point at a time on arcs missing all stationary points, via auxiliary locations if necessary. At each site a flow linear near the site can prescribe any positive-determinant correction of the frame by following a matrix path from identity. After that the required local change to make the end parametrization an exact isometry in the flat site chart is identity to first order there. A cutoff interpolation on sufficiently small disks gives a diffeomorphism isotopic to identity. The end patch outside the flat sites only needs a normal collar. Use one common small parameter radius $\eta$ and straight round ends in physical space. The resulting separate smooth tubes have fixed product charts prior to shrinking their sections.

Let $B_\eta$ denote $S$ with those tubes attached through the receiving disks, still closed at the reservoir ends. Corners away from the seam in this intermediate step need only be Lipschitz. Its first Dirichlet eigenvalue is greater than two for small $\eta$, by compactness. Indeed normalized zero extensions bounded in $H^1$ converge subsequentially strongly in $L^2$ in a fixed ball. Vanishing added volume implies a limit supported on $\bar S$, hence in $H^1_0(S)$ by the Lipschitz boundary. Use the Rayleigh bound. Let $K_{B,i}$ denote the conormal on $\Sigma$ for Dirichlet input a unit point at the flat sealed center $Y_i$. It is the value there of a kernel smooth in the input variable with values in $L^2(\Sigma)$. This follows for this Lipschitz body by the same transposition argument as in Z2 using **local** edge and smooth estimates near the closed face and the inlet. In detail the inverse of the volume problem is bounded into energy, and the local $H^2$ estimates applied with cutoffs bound its conormal near these observation sets. Data mollified at the inlet give smooth convergence off the input on smooth patches and convergence in energy away from it by a local cutoff and the weak equation. For the point distribution itself, subtract the singularity with a cutoff of the flat half-space Poisson kernel of $-\Delta+1$. In the interior where the cutoff equals one its residual for $-\Delta-1$ is twice this kernel up to sign. The kernel is $O(r^{-2})$, hence locally in $L^{6/5}$, and its mollifications in the boundary variables converge in that space. The remaining residual from cutoff derivatives converges smoothly. The Dirichlet volume inverse is bounded from $H^{-1}$ to energy, proving the asserted convergence away from the point. The nontrivial limit is nonnegative by the ground-state bound applied to negative parts for nonnegative approximants. The local singularity cannot be canceled by an energy correction since the Poisson singularity is not in $L^2$. Interior strong positivity follows.

Write $d_l$ for its nonnegative traces on the receiving mouths, $m_i=\sum_l\int d_l>0$. We have, at this fixed layout,
$$
                    K_{B,i}/m_i \to K_S(\cdot,Z_i)
                               \quad\text{in }L^2(\Sigma).          \tag{Z5}
$$
Here $m_i$ can be as small as the geometry requires. At a passive mouth $l\ne i$ balance the conormals of $S$ and the tube, testing against $d_l$. The passive tube form is nonnegative by transverse Poincaré with side trace zero, since the product is smoothly embedded with fixed metric bounds. On $S$ the diagonal form with input $d_l$ controls the whole $H^1$ norm squared of its extension by the same fiber bound from the zero face used in Z2 (take the layer that thin). Its lower bound is $c\eta^{-1}\|d_l\|_2^2$ by the $H^1$ trace into $L^4$ on the fixed layer and the disk area. Traces extended by zero off a mouth are legitimate, by localization of the trace on $S$. The other mouths give a cross term bounded in modulus by $C m_i\|d_l\|_1$ by smoothness of the off-diagonal kernels on separated flat patches, which follows by the local estimates just used. Hence $\int d_l\le C\eta^3 m_i$. The restriction to $S$ has exactly the mouth inputs. Norm continuity of its kernel and concentration of normalized mass now prove (Z5). Choose $\eta$ small enough for error below $1/j$ on replacing all $K_S$ in (Z4) by these normalized kernels, with the indicated weights. Also require added volume below $1/j$ and the further small section bound in Z5 below. Freeze $\eta$ and the resulting positive masses.

## Z4. Small windows with the cluster removed

At each entry open a round disk of radius $a_i=\epsilon r_i$ between reservoir and tube. For now the remainder of the common cut is a closed zero-thickness Dirichlet screen. The multipliers $r_i>0$ will be fixed at this layout before $\epsilon$ is sent to zero. Call the connected intermediate room $W$. Its Dirichlet spaces converge to the separated sum on $\Omega,B_\eta$. In fact bounded zero extensions have weak limits with zero trace on each screen away from its center, thus zero trace almost everywhere on the cut on either side. Elsewhere the zero-boundary condition passes by the unchanged local Lipschitz charts. Conversely smooth compactly supported functions in either summand supply recovery. This proves spectral and frame convergence by min-max and compactness as in Z1. For the non-Lipschitz screen itself use the closure definition of $H^1_0(W)$. Near a smooth rim curve the trace description is justified by deleting its neighborhood with logarithmic radial cutoffs with Dirichlet energy tending to zero, initially truncating the function to be bounded. Away from these curves it is just the two flat trace conditions on the cut, or ordinary Sobolev matching on the open disk. In particular traces of members on the windows belong to the spaces of $H^{1/2}$ functions zero extended from these disks, and arbitrary such traces may be tested by simultaneous lifts on both sides. Equivalently approximate the zero-extended disk functions by inward dilation and mollification.

The control argument of Z1 again restores the full doublet at one, with parameters tending to zero. Write $\Omega_t$ for this retuned reservoir. For a normalized eigenfunction $\phi$ from the converging frame let $a$ be the projection of $\phi|_{\Omega_t}$ on the **two-dimensional cluster of the isolated reservoir** $\Omega_t$ near one. With $\gamma$ the common window trace extended by zero, the exact interface equation is
$$
 (\Lambda_{\Omega_t}^{\perp}+\Lambda_{B_\eta})\gamma
                        =-\partial_\nu a\quad\text{on the windows}.  \tag{Z6}
$$
Both normals are outward from their own parts. The first operator returns the conormal of the extension orthogonal to the reservoir cluster with interior residual in that cluster. Such an extension is unique by the complementary Dirichlet gap. It is precisely $\phi-a$ on that side. The other operator is the usual nonresonant one. This derives (Z6) also when the isolated room is resonant.

On the flat entry patches this sum compressed to the windows is the direct sum of the compressed plane multipliers $2|D|$ plus a jointly $L^2$-bounded remainder uniform in $\epsilon,t$ for the fixed layout. To verify it, start with the negative-energy Poisson extension. In a half-space its Fourier solution is $e^{-v\sqrt{1+|\xi|^2}}\widehat\gamma$, with $v$ inward distance. It maps $L^2$ to $L^2$ on the volume and has boundary multiplier differing from $|D|$ by a bounded one. Cut off in protected flat charts, using smaller concentric patches for the data. Errors of localization are bounded into $L^2$ of the volume by off-diagonal smoothness, directly from the decaying Fourier formula by integration by parts, and the volume correction has $L^2$ conormals on all the window patches by the fixed local $H^2$ estimates. From this extension subtract the selected spectral projection on the reservoir side, then add the complementary volume inverse of $-\Delta-1$ applied to twice the projected-off extension. On the other side use the full inverse. These operations change the conormals by bounded $L^2$ operators by the gaps and the same local estimates. The change of $t$ is supported away from all entries.

The compression of $2|D|$ on the unit plane disk with zero extension has bounded inverse on $L^2$, by the fractional difference form integrated against points outside twice the disk. Put $c_*=\langle 1,(2|D|_{\rm disk})^{-1}1\rangle>0$. Scaling its inverse to radius $a_i$ costs $O(a_i)$ in $L^2$. Thus the bounded remainder in (Z6) is absorbed, and $\|\gamma\|_2=O(\epsilon^2)$ since the right hand side has norm $O(\epsilon)$. Rescale $\gamma(Y_i+a_i v)=a_i G_i(v)$. The remainder in the equation for $G_i$ is $O(\epsilon)$ in unit-disk $L^2$ because all $r_i$ are fixed and positive. The conormal of $a$ converges smoothly on the patches by the cluster convergence and local boundary estimates. Therefore for frame component $k$,
$$
 \epsilon^{-3}\int_{i}\gamma\to-c_*r_i^3\beta_k(Y_i),
                \qquad \|\gamma\|_1=O(\epsilon^3).
$$
The remote $L^2(\Sigma)$ kernel is smooth in the entry variable. Applying it on $B_\eta$ gives convergence of the pair of modal conormals divided by $\epsilon^3$ to $\sum_i c_*r_i^3[-\beta(Y_i)]K_{B,i}$. Set
$$
                    r_i^3=b_i/(c_*m_i).
$$
Now choose $\epsilon=\epsilon_j$ sufficiently small for an additional error below $1/j$, for strictly embedded windows well inside the entry disks, and for control parameters and energy frame errors relative to the original reservoir below $1/j$. We may require $\epsilon_j<1/j$. Put $\alpha_j=\epsilon_j^3$.

## Z5. Removing the screens and all the handles

We detail this step because keeping a growing number of handles would not yield the claimed fixed topology. All limits in this paragraph are taken with the finite layout, tubes and windows fixed. Use product coordinate $\tau$ from 0 at the reservoir to 1 at the layer, exactly physical distance near the entry disks. First decrease each entry radius to $a_i-\delta$ and keep that section on $0\le\tau\le\delta$, stepping out to the full tube radius $\eta$ thereafter. Take interiors at step edges, with the ordinary smaller open disk continuing through the interface. The result has positive material in place of every residual screen, with piecewise smooth Lipschitz walls. It is a subdomain of the screened room and contains every compact subset eventually. Dirichlet convergence follows by the closure definition and compact tests. Restore the two-by-two system at each stage by Z1. More precisely before retuning one uses these convergence arguments with the previous controls frozen, then applies small additional changes on the same remote patch. The differential stays uniformly invertible, since in the initial window limit it tends to the reservoir differential and all subsequent changes can be as small as desired in their effect on that matrix.

Next add a thin **fluid** strip in every section covering the line segment from the first center to the last. Use in the small section width $\kappa$, in the large section width $2\kappa$, much smaller than every disk radius. Thus in each region the joint section is one disk topologically, the closure of the smaller inside the larger. Indeed the sections along the diameter have positive transverse interval lengths between the two extremities and piecewise smooth upper and lower boundaries with only transverse corners. Round these two-dimensional corners outwards by arbitrarily little preserving compact inclusion. This changes the geometry only within the product. The new room is still Lipschitz. At a step or terminal there is a plane and a transverse side, with corners of the section already rounded. It consists topologically of two balls joined by **one** product handle along one disk at each end. The step merely joins two solid cylinders along one disk, with a surrounding annular shoulder. The union is a ball. This follows also by taking each gluing disk on the boundary sphere to a hemisphere by a boundary homeomorphism, extended radially into the ball. Its remaining buried boundary is a disk.

As $\kappa\downarrow0$, with vanishing rounding, the added volume tends to zero. A bounded weak limit of the zero extensions vanishes outside the previous Lipschitz room almost everywhere by strong $L^2$ compactness and vanishing extra volume. It therefore belongs to the old zero-trace space. Recovery uses compact interior tests. Thus the spectrum and frames converge again and the same controls retune. Finally smooth the remaining buried edges away from the fixed collar and the control patch. Here are details ensuring that this last operation is allowed. On each compact collection of such corners there is a smooth vector field strictly transverse into the domain throughout a neighborhood of the nonsmooth set. Use inward directions of graph charts, restricted to smaller neighborhoods where each has uniformly negative product with every limiting exterior normal. Patch by a partition of unity, preserving the strict inequalities. Short flow lines make the boundary a Lipschitz graph locally. Use finitely many local positive-inside Lipschitz defining graphs and their partition sum, whose cutoff derivative errors vanish at the wall. The field derivative is bounded below on a smaller tube. Convolution preserves a positive lower bound by uniform continuity of the field and bounded gradients. Blend into the smooth defining functions away from the corners by a fixed cutoff, with arbitrarily small derivative error there. The zero sets move along the short flow lines by uniformly vanishing distances, giving homeomorphic rooms. Compact interior tests and weak support give Dirichlet convergence as before. Retune once more.

During each of these convergence arguments the domains coincide near the closed exposed face. For converging frames the conormals there converge in $L^2$ by the local $H^2$ estimate of Z2 on differences, since both modes and their equations converge in energy and $L^2$ respectively. Thus take the errors in these conormals over all replacements below $\alpha_j/j$, the additional volume and energy frame errors below $1/j$ and the control changes small enough for convergence to the original reservoir geometry on its fixed patches. This proves (Z1) and the asserted uniform adjacent gaps. The resulting rooms contain every compact subset of $S$ and $\Omega$ eventually, have extra volume outside those two parts tending to zero, and agree with $Q^0$ in a common neighborhood of $\bar\Sigma$ relative to the envelope.

For clarity the material $A_j$ is the open part of $O$ left after removing the closed room. The interior of the room lies in $x<0$, and its closure touches the mirror plane only at the seam. The remaining wall is its buried disk joined to $M\Sigma$, smooth including the seam by the fixed collar. These disks make a connected embedded sphere. The material is its bounded side. Its only boundary is this sphere, the open remainder is nonempty, bounded and locally on the correct side, so separation gives the assertion. Its exterior consists of the room, the exterior of the envelope and the shared open interface, hence is connected. The reflected body is legal, fills the entire room and has the corresponding disjoint room on the other side. There is no hidden common fluid. The two room volumes have a fixed positive lower bound. This verifies the physical geometry and both genus assertions.

There is a cross section in the middle of the product through which any interior path from a fixed ball of $\Omega$ to a fixed ball of $S$ must pass. Before the final smoothing it has a neighborhood with straight product coordinates, and the corners of the sections can be rounded there in exactly the same way for a whole interval of times. Leave that part unchanged in the last smoothing. Every point on the section is within $C_j\eta$ of the boundary, by the transverse widths and the Lipschitz constant of the product map fixed before $\eta$. This conclusion holds also at the added web. At the choice of $\eta$ impose $C_j\eta<\exp(-3M_j-j)$.

Let a flow from a fixed bounded connected Lipschitz reference room have length $L$ in the specified norm. Its endpoint and inverse are $e^L$-Lipschitz by the differential inequality for distances. The preimages of the two ball centers have distance at least $c e^{-L}$ from the reference boundary. They can be joined in the reference room with clearance at least $c' e^{-L}$. In finitely many smaller boundary graph charts move inward along the graph vertical to a fixed positive depth, with clearance bounded below by a fixed multiple of the starting clearance up to that depth. Cover the remaining compact core by finitely many interior balls and connect their centers by finitely many fixed interior paths. The transported path has clearance at least $c'e^{-2L}$. Comparison with the section proves the claimed lower bound eventually for every such fixed reference, including any fixed earlier member.

## Z6. Physical fields, including the actual interior blowup

Let $d_j$ be the unweighted distance to the trace pair space, comparable to $\sqrt{\Psi_j}$. By (Z1), $d_j\to0$ and the two-by-two matrix pairing the conormals with the data, divided by $\alpha_j$, tends to the positive definite Gram matrix of the two data. Independence follows also by Cauchy uniqueness on an open patch for any real projection of $Z$ vanishing there with derivative, since a nonzero real projection of $e^{iz}$ cannot decay at infinity. Exact zero of either loss is excluded by N1 and the housing test.

In each case take $u$ to be one of the two Robin solutions or the restriction of the actual total $U_{A_j}$. Write $t=u|_\Sigma$ and let $w$ be $u$ with its $L^2(Q_j)$ projection onto the entire doublet removed. Then $t$ is orthogonal to both real conormals by testing the equation with the two modes, and $w$ has the same trace and still solves the interior equation. Write $G$ for $g_1,g_2$ or $q$ respectively. The outward derivative of $u$ is
$$
 G+L t,\qquad L t=-Ct\quad\text{or}\quad L t=T\tilde t|_\Sigma .
$$
The latter follows by subtracting the actual envelope total and using the outgoing exterior solution, not an approximation to the exterior condition. In particular for the physical choice the zero-extended trace is in $H^{1/2}(\partial E)$ and its norm is bounded uniformly by $C\|w\|_{H^1(Q_j)}$. Indeed use the fixed collar and the zero trace on the buried arm. In quadrant coordinates straighten the two arms of $\partial Q_j$ into the two halves of a plane by a bi-Lipschitz change, use the ordinary full trace, and identify the zero half with the other exterior face in the corresponding straightened coordinates. Away from the edge only the usual trace estimate is needed.

Orthogonality of $t$ kills the omitted conormal terms, giving
$$
  b(w,w)=\langle t,G+Lt\rangle,\qquad
  \|\nabla w\|_2^2\le\|w\|_2^2+d_j\|t\|_2+C\|t\|_2^2.              \tag{Z7}
$$
Here N1 supplies the outgoing sign. The imaginary part gives $\langle t,Ht\rangle\le d_j\|t\|_2$ for the Robin choice. For the physical choice it bounds the outgoing flux of $U_{A_j}-Z$ by $d_j\|t\|_2$. This flux equals the squared $L^2(S^2)$ norm of the far-field difference divided by $16\pi^2$, by the radiation law and Green's identity.

We claim $\|w\|_{H^1(Q_j)}\le C d_j$. Otherwise normalize by its energy-space norm on a violating subsequence, writing again $w,t$ for the normalized quantities. In (Z7) and the flux bounds replace $d_j$ by a number tending to zero. Extend by zero within the fixed housing, which is allowed across the buried zero wall. These extensions are bounded in $H^1(D)$ with strong subsequential convergence in $L^2(D)$ and strong convergence of the traces in $L^2(\Sigma)$ by the fixed layer. The housing has Lipschitz charts, including the sector cut at the rim. In either case the limiting trace is zero by coercivity or by N1 injectivity for the fixed exterior. The weak limit is supported on $\bar S\cup\bar\Omega$ by vanishing extra volume. It has zero trace on the housing boundary (also on the plane since each extension does). Thus the limit restricts to $H^1_0$ on each of these two separated Lipschitz domains. Interior testing there gives the Helmholtz equation since compact subsets eventually lie in the rooms. Orthogonality to the reservoir doublet passes by strong convergence of the frames. Hence the limit is zero on both components by their complete spectra. Equation (Z7) now contradicts the normalization. This proves the claim.

It gives the Robin bound for $\Phi_j$, the asserted physical trace estimate and by N1 and mirror symmetry of $Z$ both far-field estimates. Finally let $a_k$ denote the coefficients of the removed physical projection. For any fixed smooth real test on the open exposed face, use a fixed smooth lift supported in the common collar. The conormal of $w$ paired with this test is $O(d_j)$ by its equation and the energy estimate. The exterior correction paired with it is also $O(d_j)$ by the full zero-extended trace estimate and bounded exterior map. Consequently
$$
       \sum_{k=1}^2\alpha_j a_k
            \big\langle f,\alpha_j^{-1}\partial_\nu e_{k,j}\big\rangle
                         =\langle f,q\rangle+O_f(d_j).
$$
Choose two such tests giving an invertible limiting matrix by independence. This proves $\alpha_j(a_1,a_2)\to(1,i)$. The real projections of this limiting pair all have length one as phase varies. Orthogonality to the real basis gives the lower bound in (Z2). Positivity and convergence of both losses permit successive simultaneous halvings by subselection. This completes the proof.



# Application with the new reservoir and new template. U3 supplies the initial exact reservoir in place of the earlier Z1 choice. Use the port mechanics and convergence proof of Z on these new domains. No separate existence assertion about an old reference geometry of Z is needed.

# An internal doublet, all seam grades and full pressure approximation

## U1. Statement

**Theorem U.** There is a sequence of finite legal one-seam mirror pairs $A_j,MA_j$ in model units, using the same unit pure incident wave $e^{iz}$, with the following simultaneous properties. We use $\Sigma_j$ for the exposed open face of the connected chamber $Q_j$ inside the negative half of the envelope $O_j$, $Z_j$ for the actual Dirichlet exterior field of $O_j$ and $g_j$ for the pair of real pressures of $Z_j$ into the exterior. The notation $j$ is now a sequence index, not the quadrature index.

1. The materials and chambers are topological balls, $JA_j=A_j$, there is no hidden common fluid and $|A_j\triangle MA_j|$ is bounded below by a positive constant. All the geometry lies in one bounded set. The envelopes converge smoothly on their parameterized faces to a fixed one-seam envelope, keeping the same circular seam and the first six graph coefficients. Each open exposed face is real analytic without a rotational open patch. The positive graph has the bounded holomorphic extension in (NC1) with parameters allowed to depend on $j$.
2. The complete Dirichlet levels on $Q_j$ satisfy
$$
                    \lambda_1<1=\lambda_2=\lambda_3<\lambda_4 ,
$$
with uniform adjacent gaps. Both eigenfunctions at one are even under $J$. There is a real basis $v_{1j},v_{2j}$ of this **actual** doublet such that, with the common direction of differentiation from $Q_j$ into the exterior, the discrepancy
$$
           f_j=\partial_{\nu_{Q_j}}(v_{1j},v_{2j})|_{\Sigma_j}-g_j   \tag{U.1}
$$
extends smoothly to the closed face and vanishes with **every derivative** at every point of the circle. The exterior has no logarithms at any degree there, and the two independent real leading directions of the actual $g_j$ have a uniform nonzero margin on two fixed arcs.
3. For every fixed $s\ge0$ integer,
$$
                           \|f_j\|_{C^s(\bar\Sigma_j)}\longrightarrow0 .
                                                                    \tag{U.2}
$$
The norms may use the smoothly converging face charts. The construction retains a collar of positive depth at the exposed face in smooth collar charts, including the quadrant chart at the seam. The two-dimensional resonant region is wholly internal to the negative half of the housing. The limit of the chambers in the volume and Dirichlet compactness sense below is a fixed layer and a separated smooth internal room. No shrinking radius of the circular seam or shrinking thickness of the exposed layer is required.
4. In particular the actual full Robin loss tends to zero for any family of impedances in the question with a common strictly positive coercivity constant on the imaginary parts. The full far fields of the two physical materials tend to one another. Their actual interior fields have unbounded energy in the sense detailed at the end of the proof.

The assertions in (U.1) and (U.2) apply to the same basis on the same chamber and to its own physical $Z_j$. The radiating exterior solutions are never chosen from auxiliary incident data. The cost of the construction includes degeneration of the interior passages and unbounded modal normalization. No exact zero of the remaining smooth open-face discrepancy is asserted.

Use the rim chapters F through N and V, the analytic extension estimates of S and the fixed-collar transfer proof Z2–Z6 of [ports-body.md](../cr-20261221/ports-body.md). We give the changes, including the true simultaneous approximation needed to keep the seam equations solvable. The housing and the spectral placement here are different from those in Z1 and F2.

## U2. A reference outer envelope and a local solution at the seam

Start with the rotational central geometry of F, including the balanced cell of B in its scaled meridian and the rotational controls of J and M2. Change the two large spherical ends to spheres of radius $R_b=12$ in physical units with centers $(\pm R,0,0)$, taking $R$ fixed sufficiently large. This notation for the radius is independent of the small seam radius $b$. Keep the axial attachments by thin straight round tubes as in F2. At this preliminary stage the room between the two reflected walls is just a geometric template. There is no spectral condition on that room. Call the template $Q^0$. Its negative remote end contains the entire open radius-twelve ball, with attachment at the pole facing the origin. Fix the small physical tube radius after choosing $b$. The positivity, ordering and one-seam topology arguments of B4 and F2 use only separation and the smooth tube attachments and hold with this change of radius. In particular $Q^0$ is a ball with the two disk faces as in Z1.

We need the exterior normalization and a **local** second field pair. For the exterior the background with the two remote balls alone has $\Im(\bar C D_z)\ne0$ at zero for large $R$. Indeed the isolated fixed-radius ball has bounded outgoing response and bounded derivatives of that response near the origin of size $O(1/R)$ for incoming data on the ball bounded in smooth norms, by the boundary representation. Translation along the axis leaves the incoming $e^{iz}$ unchanged. Between the two balls the same estimates in the fixed size charts are $O(1/R)$, so the returned incident series is convergent by the bounded fixed-ball Dirichlet inverse. Hence $C=1+O(1/R)$, $D_z=i+O(1/R)$. The F3 proof of the local $T_b$-normalized exterior bounds and (J.4) thus holds, also for the higher coefficients of M2. Neither uses a Dirichlet spectral condition inside a remote ball. The tube-removal limit for the exterior is the same O4 argument at fixed $b$.

For the second pair use a small neighborhood $G$ in the **unopened** cell of B3, containing the seam and the initial pieces of its two walls. More precisely use the full rotational unopened cell, a meridian domain away from the axis times the circle, with Dirichlet data supported on the outer arc of the cell near the pole of B3. This is a local model with the very same graph as the template near the vertex. In meridian variables for the weighted equation (F.1) take the two data to be a fixed smooth nonnegative arc bump of integral one and this same bump times $\cos\theta$, respectively. These are data for this local comparison only. They are not incident waves. For the two angular sectors the solution is a positive weighted average before normalization of the kernels of B3, with weights given by the bump and arc measure. Divide each sector by its own leading coefficient, which is strictly positive by B3. Then the coefficient ratios are weighted averages as in B4. In scaled units the Dirichlet inverse on this cell is coercive uniformly for small $b$ by its small diameter in the meridian variables, the bounded potential and the nonnegative angular energy. Small real or complex perturbations supported at the seam preserve this inverse. The data on the arc are unaffected by these perturbations.

Use the product selection of M2, now replacing the final true chamber sectors in that **preliminary** selection by these local positive solutions. We detail why the same choices are available. The static comparison ratios, shifted fourth rows, radial response matrices (M.8), the two direct jets for fourteen, and all strict self-map margins are exactly as in M2. The taper into the artificial passage of the geometric template affects the isolated exterior comparison terms as before. Choose its width $\ell>0$ small, then take the fixed arc bump supported on a sufficiently short subarc about the pole, contained in that opening. The kernel continuity of B3 on the compact parameter family makes the local ratios approximate the centered ones as closely as needed, uniformly also as small $b$ varies. This replaces the weighted-average step for the actual sectors in M2. Then choose $b$ small and the tube radius sufficiently small depending on it. Brouwer gives the same initial error $O(b)$ in every prescribed finite angular norm for $\mathcal F_{12}$ of the **actual exterior paired with this local model**. The exterior is normalized by the same $T_b$ as in F3 and that matrix is frozen after selection.

The finite and infinite iterations M3 and N2–N5 apply to this pair of fields. Here are the precise substitutions.

* For the second field keep its normalized arc inputs fixed and permit the same invertible real basis matrix $B$ as in F5. The inverse just described, with local chart pullbacks and zero changes of the arc inputs, provides the uniform local energy, derivative and analytic bounds of F5. Compactness of the selected preliminary shapes and the fixed smooth arc bump put the two normalizations in bounded sets. The support of the subsequent graph changes is in a smaller vertex chart, with both the template and the local model using the **same** signed graph there. There is no end restoration in either problem. The exterior inverse is that of F3. Rotation in F6 takes the local arc data to their rotations, which use only the constant and first angular orders.
* For the derivative tests the arc lies outside the collar, and the Eulerian variation is zero there. The bulk estimate of G2 uses the ordinary zero-Dirichlet adjoint on this bounded cell, with the same local $H^2$ estimate by the right angle. There is no bordered multiplier or end term. The finite graph-jet derivative formulas and all transport tests therefore apply without change. For the high-pulse estimate in N3 the form changes act only on the local fields on $r<C\epsilon$; the ordinary coercive inverse gives the required $O(\epsilon^2)$ energy change directly. All scaled estimates are in the same fixed coordinates as in those proofs.
* The initial constants through M3 are uniform before the final choices of $b$ and of the tube radius by the preceding inverse, the compact-family argument of M2 and F3. The $O(b)$ starting error is thus small enough for M3. For N5 they can depend on this fixed pair. Take all changes small enough to keep the template geometry, the pressure directions and the scalar tests through grade twelve strictly in their neighborhoods.

We obtain a fixed smooth envelope $O$, with true exterior $Z$, and a fixed local physical pair $w$ on the chamber side of the seam. Here $w$ is obtained from the solved local weighted pair by dividing by $\sqrt{R_c}$ and applying $-T_b^{-1}$. It is a real pair solving $(\Delta+1)w=0$, vanishing on the two sides in a neighborhood of the circle, smooth to both sides and the corner. Its actual conormal on the exposed side and the true pressure $g$ of $Z$ agree to every order around the whole circle by K1. The envelope still has the fixed rotational remote ends, since for this preliminary solution all updates are confined to the seam. **No global room solution** has yet been asserted for $w$. In particular no continuation across the artificial outer boundary of the cell will be used.

For later use keep the smooth signed wall control giving this template relative to the initial rotational reference. It is supported in the central chart and vanishes through degree six. All the low data through degree eight used in the J and M1 pivots can be kept arbitrarily near their finite-grade solution values by the smallness choices of N5. For each further fixed finite grade choose the L3 tests at this reference $c$. The same choices work on a neighborhood in the corresponding finite angular norms.

## U3. Reservoir with an isolated even doublet

In the negative large ball put a concentric interior ball of radius $r_*$ of F2, sufficiently far from its outer boundary. Its first excited triplet at one has an orthonormal basis proportional on angular directions to $n_x,n_z,n_y$, with equal radial factors. Its Hadamard differential for $J$-symmetric deformations is onto the four coordinates of a real symmetric even block and an odd scalar. In fact the four products $n_x^2,n_z^2,n_xn_z,n_y^2$ are linearly independent on every open patch: a homogeneous quadratic polynomial zero there would vanish on an open cone. Choose four smooth speeds on a patch and its mirror with independent matrices. Use a small patch near the direction $-e_x$, leaving room for the entries below. The projection and inverse argument of Z1 or the bordered system of F5 permits a small prescribed diagonal change of the odd eigenvalue to $1+\kappa$ while keeping the full even block equal to the identity, for some fixed sufficiently small $\kappa>0$. Indeed project to the isolated cluster and use a mass-orthonormal frame by the positive inverse square root of its mass matrix; at the equal cluster the differentiated form is the Hadamard form. The finite inverse function theorem now applies. Thus the isolated doublet at one is the complete eigenspace, with one lower level and a positive adjacent gap. Three independent even-block controls in the same patch are retained, with derivative still invertible for the doublet.

Use three direction points on the upper hemisphere $n_y>0$ with $(n_x,n_z)$ of equal nonzero length and successive azimuths separated by $2\pi/3$, avoiding the chosen control patch. For example use azimuths $0,\pm2\pi/3$ and the same $0<n_y<1/4$. Their negatives of the conormal pairs of the two even modes positively span $\mathbb R^2$ on the original sphere and do so after the small control by local elliptic regularity. Flatten three very small disks there and their $J$-reflections, restoring the even doublet with the three remote symmetric controls. The small-graph and local derivative convergence proof of Z1 applies verbatim to these finitely many disjoint disks. In particular a tangent-plane cutoff has bounded second derivatives uniformly, and the energy-converging modes have uniform local $W^{2,4}$ bounds on those $C^{1,1}$ charts, giving convergence of the conormals. Choose the disks small enough. Denote the resulting smooth fixed reservoir by $\Omega$, the two even orthonormal modes by $u_1,u_2$, and their conormal pair by $\beta$. The required cone points at the reflected sites are identical by parity.

All these controls can be fixed with compact supports on a patch away from the disk connecting the mouths in U5. The deformed domain stays in a small $C^1$ neighborhood of the sphere, wholly inside the negative large ball. The region $D=O\cap\{x<0\}$ has much more room than $\Omega$. For example it contains three disjoint $J$-symmetric balls of radius $\pi+1/4$ inside the radius-twelve end with centers in $y=0$. Their distinct positive ground modes extended by zero give $\lambda_3^+(D)<1$ by min-max. This strict inequality persists under the later small changes. In particular the small maximal-housing obstruction of the earlier three-lobe construction has been removed.

## U4. Simultaneous local-field and remote-pressure approximation

Take a fixed $J$-symmetric layer $S$ along the entire exposed face in $Q^0$ as in Z2, with the unchanged two signed arms in a smaller neighborhood of the seam. Use smooth collars with the exact quadrant product near the seam, inward normal fibers away from it, sufficiently thin that the first Dirichlet level exceeds three and the reservoir is at positive distance. The layer keeps the whole collar up to a fixed positive depth. In its inner face use two small flat receiving disks exchanged by $J$, over a spherical sector away from the tube attachment. We can flatten those patches by arbitrarily small $C^1$ changes. The sector may be taken centered on a radial direction in $y=0$ at a nonzero azimuth close to zero but off the attachment, with the two disks at nearby positive and negative $y$ values. Denote a smaller upper receiving disk by $U$. On some fixed full seam neighborhood $S$ agrees with the local model in U2.

Choose a radius $a>0$ as small as needed inside this last neighborhood, and use the local chart radius $r$ there. Put $V_a=\{r<a\}\cap S$ and let $K_a$ be the compact part of the open exposed face with $r\ge a/2$, including everything outside the chart. Use a full transverse polar radius in the flattened quadrant, which is smoothly equivalent to the previous one on each annulus. The open remainder $S\setminus\bar V_a$ is connected for small $a$. For instance any excursion of an interior path into the deleted sector can be detoured just outside it on the connected cylinder of angular sections, inside the fixed product neighborhood. The two receiving disks lie on the boundary of that remainder.

For a smooth real input $p$ compactly supported on the upper or lower receiving disk let $W_p$ solve the homogeneous Helmholtz equation on $S$ at one, with boundary values $p$ there and zero elsewhere. For integer $s\ge0$ consider its image in
$$
            L^2(V_a)\times C^s(K_a),\qquad
                  (W_p|_{V_a},\partial_\nu W_p|_{K_a}) .           \tag{U.3}
$$
Here $C^s$ includes all derivatives on the face through order $s$ in fixed charts. We claim that for **any** smooth $h$ on the exposed face agreeing with $\partial_\nu w$ in a neighborhood of $\bar V_a\cap\bar\Sigma$, the pair $(w|_{V_a},h|_{K_a})$ belongs to the closure of (U.3), componentwise. This requires no extension of $w$ beyond its local seam neighborhood. Moreover an even target can be approximated by even inputs, by averaging after the following proof.

Let $R_S$ be the zero-Dirichlet inverse of $L=-\Delta-1$ on $S$. If a bounded real functional $(b_0,\ell)\in L^2(V_a)\times C^s(K_a)^*$ kills (U.3) for every input on even a single nonempty open subdisk of $U$, define an interior distribution $v$ by
$$
           v(F)=\int_{V_a} b_0 R_S F+
                            \ell(\partial_\nu R_S F|_{K_a}) .       \tag{U.4}
$$
This formula is continuous in a sufficiently high finite $H^q(S)$ norm of $F$, by the global energy bound and local regularity at the smooth compact part $K_a$. In the interior $Lv=b_0{\bf1}_{V_a}$ by applying (U.4) to $F=L\varphi$ with compactly supported smooth $\varphi$. Near the receiving disk $v$ is a smooth homogeneous solution up to the wall with zero trace. Here is a direct justification suitable for a distributional second component. Approximate $\ell$ on smooth functions by smooth densities supported on a slightly larger compact portion of the open face. Such approximants are obtained by a partition of unity in face charts, representing each functional on the finite list of continuous derivatives by measures via Hahn–Banach and the continuous-function representation theorem, and mollifying the measures with derivatives transferred onto the smooth densities. They are uniformly bounded on $C^s$ on that larger portion and converge on smooth data. The corresponding $v$'s are $R_S(b_0{\bf1}_{V_a})$ plus homogeneous Dirichlet extensions of the **negatives** of the densities by Green's identity. They are uniformly bounded in $L^2$ on a fixed neighborhood of the receiving disk because (U.4) on $L^2$ tests supported there is bounded by the local derivative estimates of the volume inverse on the distant compact portion. Interior and boundary estimates now give smooth convergence on a smaller disk neighborhood by compactness and distributional uniqueness. The outward derivative there pairs against the input $p$ as the negative of the original annihilating functional by Green's identity. It is therefore zero on the chosen subdisk. Boundary and interior uniqueness give $v=0$ on $S\setminus\bar V_a$.

To conclude, build a smooth test $\Psi$ on the closed layer with zero values on its boundary, equal to the relevant component of $w$ on a neighborhood of $\bar V_a$ and with normal derivative $h$ on $K_a$. Require $F=L\Psi$ to vanish to a prescribed order larger than $q+2$ on the boundary. Indeed start with the local field times a cutoff equal to one on a neighborhood of $\bar V_a$ and supported in the local patch. Away from a smaller such neighborhood extend the required correction of the first normal derivative on the smooth face and adjust successive higher normal Taylor coefficients in a boundary tube, using the nonzero pure second normal coefficient of $L$. This cancels the successive jets of $F$. All corrections vanish where the initial cutoff is one and the first derivative already agrees. The other face can be treated separately with zero prescribed correction of its first derivative. The changes are away from the rim, and near the rim $\Psi=w$ already has the required properties. These operations require only a finite Taylor polynomial with a normal cutoff.

Now $F$ is zero on a neighborhood of $\bar V_a$ and can be approximated in $H^q$ by smooth compact interior functions supported outside $\bar V_a$. Indeed delete a progressively thinner boundary strip, using the high-order boundary vanishing and the fact that the corner is avoided. Since $v=0$ on the open remainder, (U.4) annihilates this $F$. But $R_S F=\Psi$, so the same functional annihilates $(w|_{V_a},h|_{K_a})$. This proves the closure claim by Hahn–Banach. For the real pair use it separately on each component.

Finally take a cutoff on the exposed face between $\partial_\nu w$ at $r<2a$ and the actual $g$ at $r>3a$, using the fixed scaled profile in $r/a$. This defines a smooth even $h$ as above. For each fixed $s$ it differs from $g$ in $C^s$ by a quantity tending to zero as $a\downarrow0$, since their difference was flat at the seam and differentiating the cutoff costs only fixed powers of $a^{-1}$. We will use the closure claim at a **fixed** such $a$ for each desired accuracy, then make the approximation arbitrarily accurate. In particular convergence in $L^2(V_a)$ gives energy convergence on a smaller full corner collar by a cutoff energy estimate applied to the homogeneous difference with zero wall traces. This controls the whole local field, not just its pressure on an arc.



# Passing the simultaneous approximation through the actual internal room

## U5. A symmetric connected passage

Use the fixed layer $S$, reservoir $\Omega$ and local/remote target of U4. The following application of Z3–Z5 uses the observation space
$$
                    \mathcal Y=L^2(V_a)\times C^s(K_a)
$$
in place of the single $L^2$ conormal norm. All geometry changes in this part are at positive distance from the closed exposed face. The openings of the close approximations can be extremely small and their number need not be bounded.

The map (U.3) has a continuous point kernel on a compact receiving subdisk with values in $\mathcal Y$, smooth in the source point. For the first component this follows from the kernel construction in Z3 or the Dirichlet volume inverse tested on $L^2(V_a)$ and the distant conormal evaluated on the source disk. For the second component use the same local estimates at the source and observation, or the half-space subtraction of Z3. More explicitly a flat-patch unit point datum is realized by subtracting the cutoff Poisson kernel of $-\Delta+1$ on a half-space and solving the equation for the remaining residual. Its volume singularity $O(r^{-2})$ belongs locally to $L^{6/5}$, so this uses the $H^{-1}$ to energy inverse. Approximations to the point datum converge in this construction in energy on the remote patch. Higher regularity on $K_a$ follows by the smooth local homogeneous boundary estimates there. Smoothness in the source variable in the indicated norm also follows by applying the local inverse estimates to (U.4) on arbitrary unit dual tests, then Taylor's formula for the conormal near the source. We use only norm continuity and integration against smooth inputs, for which the subtraction already suffices.

Represent an approximating pair of even boundary data by a positive combination of the three vectors $-\beta(y_l)$ of U3 on the upper disk and the reflected combination on the lower one. As in Z3 a fixed linear right inverse and a sufficiently large positive multiple of a strictly positive null vector give positive smooth weights on a compact disk containing the data. The three directions need only span the plane as a positive cone, which holds on the fixed reservoir. By finite quadrature choose sites $Y_i$ on its flattened disks, sites $Z_i$ on the receiving disk, and weights $b_i>0$, all mirrored by $J$, so that
$$
                     \sum_i b_i[-\beta(Y_i)]K_S(Z_i)              \tag{U.5}
$$
approximates the chosen target in $\mathcal Y^2$ with any prescribed small error. Each $K_S(Z_i)$ denotes the whole observation of the scalar point datum there. Distinct locations on both sides are possible by arbitrarily small movements after choosing the finite quadrature, since its total positive weight is finite. The reflected entries have the same coefficients because the two reservoir modes are even.

We verify that the tube routing and the single-handle web of Z3 and Z5 can be taken $J$-symmetric. On the reservoir take a $J$-invariant closed disk containing all potential entry sites away from the control region near $-e_x$. One can use a rounded rectangle in coordinates $(\varphi,n_y)$ with $\varphi$ the azimuth of $(n_x,n_z)$, $|\varphi|<\pi$ covering all three indicated azimuths and with $n_y$ in a symmetric interval strictly inside $(-1,1)$. Use the transported chart on the small smooth perturbation of that sphere. On the receiving side choose a $J$-invariant disk containing both receiving disks, with its center in the symmetry plane. Both larger disks have a diameter in the fixed plane and two exchanged halves. The reservoir disk may be centered at the same slightly displaced radial direction as the receiving one, by changing its parameterization along the diameter. The original surface near that direction in the plane is still spherical, away from the protected patches and the flattened disks.

Join the disks by a product as in Z3. In this case the middle arc can be the unobstructed radial interval from the reservoir to the inner collar, in $y=0$ away from the axial attachment. Begin with disjoint normal collars of the two disks. Shrink within the collars by reflection-invariant contractions in disk coordinates, centered on the selected direction. Join the very small ends by a thin tube around the radial interval with one frame vector in the $y$ direction. The terminal parameterizations in the shrinking collars can be made linear on the joining scale by the $C^1$ small interpolation to the differential in rescaled coordinates. The frame signs in the charts can be chosen consistently at the outset. These changes commute with the reflection. This gives an embedded product entirely inside the available interspace except at its ends, which are exactly normal near the flat site patches. The reflection on the parameter disk is reflection in a diameter.

Place the parameter sites on the **perpendicular** diameter in symmetric pairs. On the upper half disk apply the site-moving construction of Z3 in its interior, and on the lower half perform the mirror motions. The finite set can be moved by interior flows avoiding the other sites, with supports clear of the diameter fixed by $J$. The two disk maps at the ends can be interpolated through these isotopies, constant near the ends. The local disk coordinate changes to prescribe isometries on sufficiently small site patches can likewise be mirrored. Thus all the tubes of small common parameter radius $\eta_p$ have straight round ends in physical charts. The joining web in Z5 runs along the site diameter and can pass across its center. Reflection reverses this diameter and preserves the web. Section corner roundings can be chosen in mirrored pairs; the edge smoothing by transverse fields and convolution can use a $J$-invariant partition and symmetric kernel. The three remote tuning directions are disjoint from this product and all shape operations respect $J$.

## U6. Spectral and observation passage to actual smooth rooms

We spell out the dependencies of the transfer. Use $B_{\eta_p}$ equal to $S$ and the attached thin tubes closed at the reservoir ends as in Z3. With this layout fixed, for sufficiently small $\eta_p$ the Dirichlet level there is above two by the compactness and vanishing-volume proof of Z3. Its point-datum kernel $K_{B,i}$ at the entry center $Y_i$ has the two observation components of $\mathcal Y$. The normalization masses $m_i>0$ of (Z5) still satisfy
$$
                    K_{B,i}/m_i\ \longrightarrow\ K_S(Z_i)
                                       \quad\text{in }\mathcal Y .  \tag{U.6}
$$
Indeed that proof uses the normalized nonnegative traces at the receiving mouths. The source mouth has all but $O(\eta_p^3)$ of the normalized mass, with constants allowed to depend on this finite layout. Its restriction to $S$ is given by the point kernels integrated against these traces. Norm continuity into $\mathcal Y$ proves (U.6). The passive-mouth estimate uses only the fixed layer gap with the fiber bound, the positive small-tube form, the trace inequality on the fixed layer and separated-patch conormal estimates, so it is unaffected by the additional observation. In particular this argument does not assume a lower transmission rate. The masses of a mirrored pair agree.

Choose the window multipliers $r_i^3=b_i/(c_*m_i)$ as in Z4. After fixing the tube radius make the openings of radius $\epsilon r_i$ and retune the complete cluster by the three symmetric reservoir controls. The controls act on a genuinely isolated **even** doublet, with the odd gap already fixed in U3. The form, contour and derivative proof of Z1 works on that two-dimensional block, and convergence of the complete neighboring spectrum by the screened-domain argument of Z4 rules out any odd arrival. The full limiting one-eigenvalue space of the separated problem is the reservoir doublet since the other component starts above two. Thus at each step sufficiently small windows and the exact retuning give the full doublet with the indicated parities and adjacent gaps.

For clarity, the treatment of resonances here needs the exact complementary operator in (Z6). It splits off the projection of each room mode onto the **isolated reservoir cluster** near one, uses the extension orthogonal to that cluster on the reservoir, and uses the ordinary nonresonant extension on $B_{\eta_p}$. The flat entry multiplier for the sum is the compressed $2|D|$ plus the uniformly bounded $L^2$ remainder at fixed layout, so the limit of the mass on each window divided by $\epsilon^3$ is $-c_*r_i^3\beta(Y_i)$ as in Z4. The $L^1$ size of the common traces is $O(\epsilon^3)$. These statements concern the openings and the isolated cluster only; no target norm enters their proof. Integrating the remote kernel, now continuous in $\mathcal Y$, gives the corresponding observations divided by $\epsilon^3$ converging to the sum with these weights and $K_{B,i}$. Equations (U.5)–(U.6) therefore apply with normalization $\alpha=\epsilon^3$ for this stage. The orthonormal frame is the projection and mass normalization of the reference pair on the reservoir. If instead one uses the interior moment rule of F5 with the limiting reference moments, the two frames differ by a matrix tending to the identity. We will keep the initial orthonormal pair and use **their own** moments in the subsequent chart.

Remove the screens, add the thin web, and smooth the remaining edges as in Z5 with the symmetry of U5. Each modification can be made arbitrarily small in volume and in its effect on the complete spectral data and the observations at fixed previous parameters. Specifically the compact-interior and weak-support recovery arguments of Z5 give strong energy convergence of the frames after extension and restoration of the exact spectral constraints. In an unchanged collar of the exposed face the difference solves the homogeneous equation, so local estimates give convergence in $C^s(K_a)$ of the conormals, and also convergence in $L^2(V_a)$ of the fields. Take these errors as small as desired compared with the fixed chosen $\alpha$ before moving to the next stage. The short positive-thickness steps replacing the screens and the symmetric web yield the same topology as Z5: the whole product section is a disk after filling in a thin band on the diameter, joining the two balls along a single product of disks with an interval. The chamber is a ball with its remaining buried face a disk. All other boundaries are smooth, the collar is fixed, and $Q$ meets the plane only at the original seam. Removing the closed chamber from the open envelope leaves a connected material with the single smooth sphere wall made of the buried disk and the opposite exposed disk. The exterior joins the connected chamber to the exterior through the shared open interface as in Z5. This proves the physical topology including absence of a hidden common fluid.

The resulting conclusion for **fixed** $s,a,h$ and arbitrarily small tolerance is as follows. There are actual smooth rooms $Q$, with a complete orthonormal even pair $e=(e_1,e_2)$ at one and a number $\alpha>0$, for which
$$
                 \|(e/\alpha-w)|_{V_a}\|_{L^2}+
                       \|\partial_\nu(e/\alpha)-h\|_{C^s(K_a)}
                                       \quad\text{is arbitrarily small}. \tag{U.7}
$$
We may require $\alpha$ arbitrarily small and all spectral and geometric convergence properties above to any fixed accuracy. In particular the three-control derivative stays uniformly invertible, since the normalized frames converge to the fixed pair on the reservoir controls and the latter have independent derivatives. The unnormalized eigenfunctions have energy of order $O(\alpha)$ in a smaller full collar about the seam, by (U.7) and the cutoff energy estimate there, with constant independent of the particular thin geometry at this fixed $a$. We have **not** asserted that their normalized global energies are bounded.



# Exact seam correction while retaining the global pressure approximation

## U7. Uniform local variation bounds independent of the passages

Fix $s,a,h$ as in U4, and consider a family in (U.7) with errors tending to zero and $\alpha\downarrow0$. At this step uniformity means uniformity in the whole sequence of internal passages and weights at these fixed local and remote observation sets. We work on smaller fixed collars of the seam inside $V_a$, with the graph supports well within $r<a/4$. Use the common scaled coordinates of F1. For simplicity increasing $s$ or a fixed chart regularity index always means a new finite accuracy requirement before selecting a member.

On each initial exact chamber use the unnormalized orthonormal modes $e_i$, and fix two smooth interior tests supported well inside $\Omega$ giving a uniformly invertible pairing with that pair, by the energy convergence to $u_i$. The tests can be even, and are disjoint from all controls. The bordered problem of (F.7) now uses two tests and has a uniformly bounded inverse in energy units by the same complete-gap proof, since all rooms lie in a single bounded housing and the two neighboring gaps are uniform. For the physical frame use the fixed moments of $e_i$ on the corresponding initial chamber. The test-normalized solutions $P_i$ are related to it initially by uniformly bounded invertible matrices. In the chart at a varied graph the constant test moments are held fixed. We compare in the normalized units
$$
       W_E=\sqrt{R_c}\, T_b(\Re Z,\Im Z)^{\mathsf T},\qquad
       W_Q=\sqrt{R_c}\,B(-T_b)\,(e_1,e_2)^{\mathsf T}/\alpha ,
                                                                    \tag{U.8}
$$
where $B$ starts at identity and $e$ from now on denotes its continued frame before division. Thus the physical pair to be used at the end is $T_b^{-1} B T_b e/\alpha$. This leaves the physical exterior unchanged. All fixed $b$ factors, including both norms of the matrix, are harmless in the following estimates.

Use the three symmetric controls of U3 to preserve the complete doublet. They change only the buried surface in the negative half of the housing, with a reflected change for the other material. None affects the true exterior of the union. The symmetric two-by-two matrix of (F.8) has uniformly invertible derivative in those three variables by U6. A central chart perturbation $H$ in the indicated fixed supports satisfies, for the retuning parameter increment $\tau$,
$$
               |\tau(H)|\le C\alpha^2\|H\|_{C^1}.                  \tag{U.9}
$$
The estimate holds on a small fixed complexified chart ball too. Indeed the variation of the form is supported near the seam where the local energy of both unnormalized $P_i$ is $O(\alpha)$ by (U.7) and Caccioppoli. With the control variables frozen, the bordered inverse first gives an $O(\alpha\|H\|_{C^1})$ global energy change in those modes. Integrating (F.8) then gives an $O(\alpha^2\|H\|_{C^1})$ matrix change. Since the inverse, shape derivatives in the fixed charts and control derivative inverse are uniformly bounded, the contraction proof of F5 gives (U.9). The perturbed spectrum remains the complete isolated pair by the same form bounds. Parity is preserved.

For $\widetilde e=e/\alpha$ with fixed interior moments after this scaling, the change of the pulled-back frame in the global energy norm satisfies
$$
               \|\widetilde e(H)-\widetilde e(0)\|_{H^1}
                                     \le C\|H\|_{C^1}.             \tag{U.10}
$$
Indeed its central form forcing uses only the bounded local energy. Its remote forcing uses the global $O(1/\alpha)$ bound multiplied by (U.9). Inverting the bordered problem proves the estimate. This does not bound the global energy of $\widetilde e(0)$ independently of $\alpha$. The separate basis matrix is applied after the solve. The pressure change from a small basis increment is bounded in the remote observation norm by (U.7) and (U.10), since the initial normalized pressure is bounded there. For changes of the fixed-moment pair, (U.10) gives the same remote pressure control by local homogeneous estimates on the fixed unchanged collar of $K_a$. The chart extension of the near-seam motions may be supported away from $K_a$, and the remote controls are in the buried reservoir. For the exterior use the ordinary local estimates of F3 at fixed $b$, without any of these internal changes. Thus the true remote pressure discrepancies stay arbitrarily close to the original ones for sufficiently small changes of the central graph and basis.

All coefficient, conormal derivative and weak estimates of K used on this central collar are uniform in the room family of U6. These bounds permit arbitrarily narrow internal passages. For the unnormalized derivatives at an annular scale, the Hadamard pairing at the seam uses the two bounds $O(\alpha s')$ on the two unnormalized test conormals at distance $s'$ from it, by E and the local energy bounds. Hence the control derivative estimate in G2 gains $\alpha^2$ in place of its exponential factor, beating the $1/\alpha$ normalization, including the logarithmic factors of K2. The remaining G2 proof uses the local adjoint and $H^2$ bounds on the fixed scaled collar. The local inverse bounds follow from the bordered inverse just proved, and the exterior inverse is independent of the internal changes. For K4 the analytic estimates of the normalized pair come from (U.10) and the bounded baseline local energy on a slightly larger collar. All finite extraction and singular-test arguments are local there. This supplies the uniform constants at any fixed finite working order.

## U8. Angular tails without rotating any of the interior passages

A global rotation argument on the complicated room geometry would not give a uniform complex strip. Instead take the **actual** graph to be trigonometric of bandwidth at most $M$ just on a smaller signed collar. This is implemented in U9. Use the flattened coordinates $(U,V,\theta)$ of the corresponding local quadrant. For real $\zeta$ apply the change
$$
               (U,V,\theta)\longmapsto
                    (U,V,\theta+\zeta\chi(U,V)),
                                                                    \tag{U.11}
$$
with a fixed cutoff one near the edge and zero before the end of the trigonometric chart. It is the identity on the support of the interior tests, on the outer radiation sphere and near every port. It preserves the sides of the flattened quadrant. In the pullback variational system this is an actual reparametrization of the same problem. In the core the field and the graph in the local coefficient extraction are translated by $\zeta$ in $\theta$.

On $|\zeta|<c/M$ the transformed forms depend analytically on $\zeta$. Indeed the Jacobians of (U.11) are explicit, while the angular dependence in the original local charts enters through the trigonometric graphs and their derivatives, the smooth angular frame and rational functions of the chart Jacobians. Analytically continue the real formulas, including any bilinear metric factors. In the low norm the difference from the initial coefficients is $O(c)$ by the trigonometric maximum estimate followed by Cauchy's estimate in the shift variable. The Jacobians therefore stay nonsingular, and the bordered and radiation inverses are uniformly bounded. No complex reparametrization outside the indicated chart is needed. Since the form difference is local, on the normalized frame it uses only the bounded local energy in (U.10). This proves a uniform energy bound in the core for the pulled-back solutions on the complex disk. Field extraction there uses E on the shifted graph. All fixed higher graph norms remain bounded with fixed factors on the core by the same trigonometric estimate, and K4 gives polynomial coefficient bounds if the higher norms were polynomial. The transition annulus of (U.11) needs only the low forms estimate for this argument.

For each real angle evaluate the extracted coefficients at it in the transformed problem. On real $\zeta$ these are precisely the original coefficients at the shifted angle, by covariance on the core. The holomorphic disks agree on overlaps by this equality on real intervals. This proves the full strip and Fourier-tail assertions of F6 in this localized setting, with constants independent of the internal controls. In particular no symmetry of the holes under rotations about the axis has been used.

## U9. Correcting the actual fields

We show that at any fixed desired face order $s$ and tolerance $\delta>0$ one may attain the entire seam conclusion of U1 while $\|f_j\|_{C^s}<\delta$. Graph closeness to the smooth reference envelope in U2 and convergence in the elementary geometric and spectral assertions of U6 may be required to any finite tolerance. We use the following continuity observation. If on a fixed quadrant tube the real fields with homogeneous wall data converge in local energy after pullback, the graphs converge in sufficiently many fixed derivatives, and the actual expansions are ordinary polynomials through a fixed degree $n>s+2$, then the conormals converge in $C^s$ on a smaller closed tube up to the edge. Indeed E gives convergence of the coefficients and uniform remainder bounds with the required differentiated estimates, using the finite graph order required there. Near $r=0$ a derivative of total order $s+1$ costs at most $C r^{-s-1}$ in the annular estimates, so the remainder can be made uniformly small by cutting to a smaller radius. On the complementary compact smooth patches use the ordinary local estimates. This argument gives continuity also for a fixed finite family of paired local fields with a chosen signed graph and the two different quadrant orientations. It does not require the intermediate nonmatching fields of an iteration to have log-free high derivatives.

Choose $a$ sufficiently small in U4 so the reference pressure difference $\partial_\nu w-g$ in $r<3a$ and the cutoff change $h-g$ both have $C^s$ norm less than a sufficiently small fraction of $\delta$. The limits at this stage are on a **fixed** layer of positive thickness. Take a large finite even grade $n\ge12$, with $n>s+2$ and so large that $n-5$ exceeds the finite working graph orders needed for the preceding continuity observation, the requested finite closeness and the already selected low pivots. The reason for $n-5$ is that the next new grade $m=n+2$ in N5 has arbitrarily small cost in $C^{m-7}$. All high scalar pivots through this finite grade are selected at the fixed reference as in U2.

Choose increasingly accurate rooms from U6. In a smaller seam collar the normalized field in (U.8) at $B=\operatorname{Id}$ converges in local energy to the weighted pair of U2, by Caccioppoli on $V_a$. Since the graph is fixed there, all required extracted coefficients tend to the corresponding ones of that local solution by E. In particular the true initial $\mathcal F_n$ discrepancies tend to zero in every required fixed finite angular norm. The reference discrepancies of U2 are exactly zero, not errors in a formal local power series. Estimates U7 give uniformity in the chart variations around this sequence.

Take a large starting angular index $N_{\rm in}$. On a small fixed central collar replace the original signed graph by its angular truncation at $\lfloor\sqrt{N_{\rm in}}\rfloor$, using a fixed radial cutoff to join it to the original before $r=a/4$ in ambient charts. The real graph change has size smaller than every inverse power of $N_{\rm in}$ in each fixed finite norm, since it is the truncation of the fixed smooth reference graph in U2. It preserves the six fixed jets. Use the actual three-control retuning on this change. By U7 and the corresponding uniform coefficient bounds, it costs arbitrarily high inverse powers also in the current $\mathcal F_n$ residual. Choose the approximation (U.7) sufficiently accurate for each given $N_{\rm in}$ so that the combined initial error is within the prescribed finite power threshold of M3. Equivalently use a sequence with (U.7) decreasing faster than all inverse powers of the chosen starting indices.

Apply the finite-grade iteration in the last paragraph of M3 on the trigonometric subcollar, restricting all later controls to a yet smaller one. Estimates U7 replace F5 and U8 replaces F6. The trigonometric subcollar is common throughout the iteration, since the new moment and jet updates have finite angular bandwidth and compact radial supports. All required constants and subcollar choices were available independently of the narrow interconnections. The correction has arbitrarily small cost in the prescribed finite working norm and the frame. We obtain an actual smooth chamber and actual exterior with
$$
                              \mathcal F_n=0                       \tag{U.12}
$$
on the entire circle, without changing the illumination. In the limit of the increasing starting indices the resulting normalized pair still converges in local energy on $r<7a/8$ to the reference pair by (U.7), Caccioppoli and (U.10). The actual exterior fields converge to the reference exterior by continuity of its inverse. Their graphs converge in the required fixed derivatives. At the endpoint of each finite-grade solve the expansions are ordinary through $n+1$ by K1, so the continuity observation applies on $r\le3a/4$. The remote pressures on $K_a$ remain close to the prescribed $h$ and the initial true $g$ by U7. As $K_a$ overlaps the smaller local collar, the comparison is on the **entire face**. Thus by the choices in the first paragraph and sufficiently accurate approximation and correction, the endpoint error in $C^s$ is strictly less than $\delta$ with room to spare.

At this point fix one finite member and its positive clearance, chamber and spectrum. The simultaneous approximate conclusion is strict and can be kept by sufficiently small changes in fixed finite orders provided (U.12) is maintained at the next endpoints. We pass to the positive analytic and all-order version in U10. No uniform bound in the geometry of this next approximation is needed across different choices of $s,\delta$.

## U10. Positive analytic arm and all remaining orders

Use the transfer proof V1–V4 with the following changes.

* The reference needs to be rotational only on the positive arm and a short central continuation across the seam. In fact the positive geometry so far is the smooth rotational outer template of U2 with central graph changes supported in the seam chart, including the local correction of U9. Use the analytic approximation of its rotational starting surface as in V1. On the negative side join the approximation back to the given signed wall inside a short fixed collar. The old smooth scalar target represented as in V4 includes all preliminary graph changes there. The approximation of the negative scalar must agree to all orders at the seam; it can be cut off and joined to the original displacement inside this short collar since only their common jets are prescribed. The true internal reservoir and passage charts away from the collar require no approximation.
* The exact retuning uses **only** the three buried controls on $\Omega$. Their derivative is still invertible. They do not affect the exterior wall. At this fixed finite member, any new small global positive-arm movement and corresponding short negative collar movement can be pulled back by ordinary extensions in its tubular charts with fixed supports off the interior tests. The implicit inverse argument of F5 now has finite constants which may depend on this member, including its fixed positive $\alpha$. The resulting analytic estimates for the high pulse in N3 are still valid: V3 uses the core energy bound on the initial fields and the rapid real tail decay away from that core. The end correction now concerns only these buried supports. Weak derivative estimates for the true graph are unchanged by the exponentially small parts outside the collar as in V2.
* Use U8 instead of global rotations. In the fixed analytic reference parameterization the input scalar and the end-free meridional shifts on the central chart have the finite angular band of V. The coefficients of the actual flattened pullback for real angles are analytic substitutions of them and the rotational reference functions. Thus their complex shifts and derivatives in the **core** have the same estimates as in U8. The cutoff can lie entirely in the trigonometric part on both sides, avoiding the fixed negative-side interpolation to arbitrary smooth geometry. In N4 the smooth background truncation on the negative side can also be made with this fixed cutoff, always equal to one on a common smaller tube. To specify this unambiguously, represent changes over a fixed negative reference agreeing with the rotational one on that tube. Truncate the current smooth scalar there and join it back outside by the fixed cutoff each time. The errors are superpolynomially small in all required real norms. Keep the signed jets equal by using precisely the same angular truncation on the positive scalar. A fixed still smaller tube contains the supports of the negative profiles. On the whole positive arm use the absolutely convergent component series of V3. The spectral retuning on the remote buried support can remain unrotated.

Start V4 now at the finite grade $n$ of U9 instead of grade twelve, with bounded fixed norms as high as needed. The witness at the straight tube level in V4 uses only the positive wall and survives since no spectral control acts there. The initial analytic approximations approach the fixed smooth output of U9 to the necessary inverse-power accuracy, and the finite correction at this grade is small in all the selected finite norms by the last paragraph of M3. At its endpoints (U.12) holds, so pressure closeness persists by U9. Fix that representation and use N2–N5 for every further even grade, with the analytic profile estimates of V and the substitutions just given. The costs in the fixed norms for pressure and shape closeness can be made arbitrarily small, because the initial grade $n$ was chosen with $m-7$ sufficiently large from the next step on. The passage to the limit preserves all rows, the analytic open face and (NC1), the nonrotation witness, the doublet and the prescribed strict $C^s$ comparison. The true fields have been recomputed for the actual summed geometry after each change.

Taking $s=j$ and $\delta=1/j$ for successive $j$, require in addition convergence to the original smooth template of U2 in the face charts through order $j$. Require the further perturbations of the internal spectrum, frames and room volumes relative to U6 to tend to zero. This is possible first by the uniform estimates and small corrections of U9, then by the fixed-member smallness choices in this step. For the continued unnormalized frames the variation can be made small in energy by the same argument as (U.10) or by ordinary continuity after fixing the member. Geometric support and the end controls of U6 remain at positive distance from the fixed exposed layer near its outer boundary. The low-norm perturbations preserve a collar of common positive depth in appropriate nearby charts. The doublet conormals and the actual exterior pressures satisfy (U.1)–(U.2) by N5. We may and do arrange $\alpha_j\to0$ with
$$
    \alpha_j(v_{1j},v_{2j})\longrightarrow (u_1,u_2)
                      \quad\text{strongly in }H^1
                      \text{ after zero extension}.              \tag{U.13}
$$
Indeed the initial unnormalized orthonormal frames have this property in U6 and the chosen frame changes can tend to identity by the small correction bounds. For small spatial diffeomorphisms use strong continuity of changes of variables on a fixed limiting $H^1$ function by smooth approximation and the uniform operator bound of bi-Lipschitz maps. The sequence has the support convergence of Z5 to $\bar S\cup\bar\Omega$, with every compact subset of their interiors eventually included, after the small geometric corrections described above. One can impose this latter property directly by keeping each modification sufficiently small on a finite compact exhaustion at its step.

## U11. Robin, physical exterior and normalization

We supply the estimates for the varying envelopes in addition to the pressure comparison. Write $d_j=\|f_j\|_{L^2(\Sigma_j)}$. For each Robin solution subtract the corresponding resonant mode in (U.1). Its boundary input error is the corresponding component of $-f_j$ and the removed mode has zero value. The imaginary part of the energy identity in (1) thus gives
$$
                  \Phi_j\le c_0^{-1} d_j^2                         \tag{U.14}
$$
when the imaginary part of the impedance dominates $c_0\operatorname{Id}$. This also follows from the positivity formula for $V$ with the error as data.

For the actual physical field $U_{A_j}$ set $t=U_{A_j}|_{\Sigma_j}$ and subtract from its restriction to $Q_j$ its $L^2(Q_j)$ projection onto the full complexified doublet. Denote the remainder by $z_j$. Its trace is $t$, zero on the buried side. Green's identity gives orthogonality of $t$ to both real conormals in (U.1), including their full values before subtracting $g_j$. The exterior difference $U_{A_j}-Z_j$ is the outgoing solution with trace $\widetilde t$ equal to $t$ on $\Sigma_j$ and zero on the opposite face. The zero extension has $H^{1/2}$ norm bounded by $C\|z_j\|_{H^1(Q_j)}$ uniformly by the fixed collar and quadrant argument of Z6. Write $T_j$ for the outgoing Dirichlet to normal derivative map into the exterior, and $q_j$ for the complex pressure. Using the common direction of differentiation, the energy identity of Z6 gives
$$
 \begin{split}
 \|\nabla z_j\|_2^2&\le
       \|z_j\|_2^2+d_j\|t\|_2+C\|t\|_2^2,\\
       0\le\Im\langle\widetilde t,T_j\widetilde t\rangle
              &=\frac{\|F_{A_j}-F_{O_j}\|_{L^2(S^2)}^2}{16\pi^2}
                                                \le d_j\|t\|_2 .
 \end{split}                                                       \tag{U.15}
$$
The bracket is conjugate-linear in its first entry. The part with $q_j$ is bounded by $d_j\|t\|_2$ by orthogonality. For the real upper bound of the exterior map one can use the following uniform form proof. Pull back the truncated exterior problems to the fixed limit charts. The two corner faces are identified by the exact small quadrant changes extended to ambient maps and the other faces by tubular charts, with small Lipschitz norm of the displacement and no change near the truncation sphere. The bounded trace lifts and outgoing inverse thus stay uniform by the form perturbation argument. The exterior operators converge in $H^{1/2}\to H^{-1/2}$ norm in the pairing using the transported measure by the weak form. The map from bounded incoming boundary traces to truncated fields in $L^2$ is compact for the limit and the operators into this space converge by the same argument. In particular its norm on a trace $f$ is at most $\varepsilon\|f\|_{H^{1/2}}+C_\varepsilon\|f\|_{L^2}$ uniformly: otherwise normalize to unit $H^{1/2}$ norm and extract a weak limit with zero $L^2$ trace, contradicting compactness. Green's identity gives the real part of the exterior pairing bounded above by the mass minus gradient energy on the truncated exterior since the outer sphere operator has nonpositive real part. The trace estimate back from that energy controls the $H^{1/2}$ norm. Absorb the small term to obtain the uniform upper bound by $C\|f\|_{L^2}^2$ used in (U.15).

It follows as in Z6 that $\|z_j\|_{H^1(Q_j)}\le C d_j$. Here are the limit arguments explicitly. If the estimate failed normalize the violating subsequence to unit $H^1$ norm, replacing $d_j$ in (U.15) by a sequence tending to zero. Use zero extension in the housing $D_j=O_j\cap\{x<0\}$ across the buried zero face and identify these housings with the fixed limiting $D$. Such maps can be chosen close to identity in Lipschitz norm. Near the circular corner one can use a graph chart fixing the plane and changing the meridian radius by the small difference of the two graphs in the axial variable, with fixed cutoffs. Elsewhere use the tubular charts. These may be kept equal to the identity on compact interior subsets away from the changed boundary neighborhoods as needed, or one may use tests in the original coordinates. Compactness gives a weak energy limit with strong volume $L^2$ convergence and strong $L^2$ trace convergence. The boundary trace extended by zero to the opposite exterior face is bounded in $H^{1/2}$ in the exterior charts and has the same strong $L^2$ limit there. The latter follows also by identifying the faces by their own uniformly convergent smooth charts. The far-field maps converge in operator norm from $H^{1/2}$ traces, by the truncated inverse and the representation on an unchanged enclosing sphere. Thus the normalized flux bound implies zero limiting far field, hence zero limiting trace by Rellich and exterior uniqueness. The plane trace of the zero extension into the housing is already zero almost everywhere.

The limit is supported on $\bar S\cup\bar\Omega$ by the volume convergence. Its restrictions are in the zero-Dirichlet spaces of these separated Lipschitz sets by zero extension across the housing boundary. Compact interior testing gives the Helmholtz equation there. The layer has no eigenvalue at one, and (U.13) gives orthogonality to the **entire** reservoir doublet, hence the limit vanishes. The first inequality of (U.15) contradicts normalization. This proves the estimate. It also covers any subsequence with $d_j=0$ by the same argument or by the exact gluing result. Therefore the physical far fields tend to those of their respective envelopes, and the mirror differences tend to zero by symmetry. The convergence is in every fixed angular derivative norm by the trace bound and the fixed enclosing sphere representation.

Finally represent the removed projection of the physical field as $a_{1j}v_{1j}+a_{2j}v_{2j}$. Pair the conormal identity on two fixed smooth transported tests compactly in the open face, chosen with linearly independent pairings with the two limiting pressures. Such tests exist by the pure-wave independence in Z6. The conormal of $z_j$ on them is $O(d_j)$ by the homogeneous equation and fixed collar lifts; the exterior correction has the same estimate by the trace bound. The two columns of the resulting matrix converge to the two observations of the true pressure pair by (U.2), hence are invertible. Thus $(a_{1j},a_{2j})\to(1,i)$. Equation (U.13) and the estimate for $z_j$ give, uniformly over real phases,
$$
              \alpha_j\|\Re(e^{i\phi}U_{A_j})\|_{L^2(Q_j)}
                                     \longrightarrow1 .            \tag{U.16}
$$
This proves Theorem U. The divergence in (U.16) is compatible with (U.2) and (U.15); taking a limit of these chambers does not give an exact physical pair.

## U12. Scope of the improvement

The same actual pair at each step has log-free true exterior, exact complete pressure jets at the seam, analytic open arm, a complete even doublet at one and small open-face pressure error in an increasing number of actual derivatives. In particular no fixed open cap retains a pressure or far-field gap of the type at the isolated end of F2. The bounded positive collar and spectral gaps identify the remaining loss of compactness with a different part of the geometry. The separated reservoir and the layer in the limit communicate through passages of vanishing clearance. One must still obtain exact vanishing in (U.1) on a **single** legal member or prove that this is impossible. Neither the superimposed edge and pressure conditions nor the convergence of the physical far fields supplies that last step.


# Exact full angular pressure readings on shrinking curves

## Y1. Statement and roles of the two length parameters

This chapter uses the actual geometries and normalizations of Theorem U (the three outer-wide chapters), in particular its exact complete even doublet. In the signed wall coordinates scaled by $b$ the seam radius is one. Write $W_E$ as in (U.8), and use **minus** the $W_Q$ of (U.8) for the scaled pair to be glued to it. Let $p_E,p_Q$ be their common-direction real conormal **pairs** into the exterior across the open interface. On a zero wall the conjugating factor $\sqrt{R_c}$ just multiplies the pressure. Thus $p_Q=p_E$ is exactly equality in (U.1), including both original real phases. The basis in $Q$ is changed as in U, the outgoing field is always recomputed with the single original unit plane.

**Theorem Y.** The sequence in U can be taken with the following additional property on **each individual finite pair**. There are infinitely many disjoint smooth closed curves on the open exposed face, with distances to the edge comparable to $b R_j$, $R_j\downarrow0$, such that
$$
                 p_Q=p_E\quad\text{everywhere on each curve}.       \tag{Y.1}
$$
They are complete angular graphs, one point at each $\theta$ on each curve. Here $j$ numbers curves on a fixed pair. One can require $R_{j+1}<R_j^2/2$ and any further positive upper bounds chosen at the successive steps. In particular the sum of the radii is finite. All seam derivatives still agree; all spectral, pressure, topological and asymptotic conclusions of U concern these same geometries and fields. The open exposed face is analytic and its positive seam graph satisfies (NC1). We will not require the stronger expanding angular strip in (S1) for the new curves.

The argument uses the positive wall as well as the buried side. All the remote buried calibrations are made with the three-control system in U7. We work at one fixed finite member of U after U10, so may take the subsequent movements arbitrarily small in any prescribed finite norms and relative to the given clearances. The new controls for a reading at $R$ are concentrated at width
$$
                  K=\tau R,\qquad 0<\tau\ll1 .                     \tag{Y.2}
$$
Here $\tau$ is first fixed sufficiently small; estimates as $R\to0$ below are at that fixed $\tau$. This order matters because the readout uses analyticity beyond the formal seam expansions. At each new curve we restart the construction to all orders at a lower finite grade. The earlier readings are corrected along with the new one.

## Y2. Coordinates, damping and shifts

Keep the fixed rotational analytic reference and positive displacement chart of V1, V4 and U10. We use the positive parameter
$$
              s=U_*,\qquad \sigma(s)=\log(R_*/R_c)
$$
on the **reference** in V, with the regularization there. On a small fixed seam collar $s$ differs by an exponentially flat amount from the reference $u$, its derivative is positive, and $\sigma$ is nonnegative and exponentially flat. The actual physical $u$ at parameter $s$ also differs from $s$ by a flat term even after the previous displacements. The positive arm is reflected to obtain the interface in $x<0$. All evaluations on that interface use the parameterization thus fixed on the reference. The graph of a reading in (Y.1) is the image of $s=R$ with all real angles. Those are geometric observations on the real face.

Use both signs of an imaginary shift, with size
$$
              \chi(s)=d s+\sigma(s),\qquad 0<d\ll1,                \tag{Y.3}
$$
on the collar. The coefficient $d$ may decrease through the construction in a fixed compact subinterval of $(0,d_{\max}]$. All statements concern positive radii. Away from the collar we cut the shift smoothly to zero, keeping it between zero and this size. The cutoff lies within the fixed meridian chart. We assume the wall description is smooth on the real surface and on the shifted charts through as many **fixed** orders as specified in each estimate. The starting graph of U10 has this property for small $d_{\max}$ by V3 on the real collar, since the initial strip there has width comparable to $\sqrt s$. It also follows from the component estimates of V3. We give below the preservation of the bounds needed for the iteration.

Real shifts $\theta\mapsto\theta+\zeta\chi(s)$ are ordinary changes of coordinates. In the exterior use the two positive rays of the quadrant chart and on each shift by its own indicated amount. In $Q$ only the exposed ray is shifted. More explicitly, with flattened coordinates $s_1,s_2$ use $\theta+\zeta(\chi_1(s_1)+\chi_2(s_2))$, cutting off transverse to each wall before leaving the chart. The buried ray has $\chi_2=0$. When forming the meridian part of the map use the two additive wall displacements of V1 evaluated at their own shifted angles, **not** the interior angular value. This maps both boundaries correctly. The choice permits arbitrary smooth angular data on the unshifted buried face. Cutoffs give ordinary ambient extensions in the remaining charts, equal to the identity away from the collar for this reparametrization relative to the physical pullback. For real $\zeta$ this is an exact reparametrization: the two angular coordinates coincide as required on each wall, the parameter perturbations are small in Lipschitz norm and all orientations are preserved. For instance the additional shifts of the meridional functions relative to the old pullback can be interpolated by a cutoff in the transverse coordinate equal to one at its own side. The displacements vanish at the vertex. No analytic evaluation of an arbitrary smooth buried graph is used.

The forms are continued in $\zeta$ by the real formulas, including the bilinear metric and density. For $|\zeta|\le1$ and slightly beyond whenever the incoming graphs have room, the form changes are small for small $d_{\max}$ and a sufficiently small collar: the derivative of the cut shift is small, and variations of the wall data are small by the fixed low derivative bounds. One may also use rectangular neighborhoods of the real shifts with $|\Im\zeta|\le1$, or take limits from smaller strips. The exterior and bordered inverses are bounded there by the energy perturbation argument of U7–U8. The interior tests and the radiation sphere have not moved; the actual end parameters are those of the given physical geometry. The geometry used to prescribe future, real shape changes is the same on every shift. Consequently on the circle $s=R$ every field evaluation including the pressure continues with angular width $\chi(R)$. Here and below the proof is by uniqueness for real shifts followed by the holomorphic identity theorem, as in U8. At a closed strip boundary it suffices to use uniform bounds and take limits. We use the elementary norm
$$
             \|a\|_\nu^2=\sum_{l\in\mathbb Z}e^{2\nu|l|}|a_l|^2 .
                                                                    \tag{Y.4}
$$
It is equivalent with absolute constants to the combined $L^2$ norms on both shifted lines. An angular derivative of order $k$ in the same norm will be denoted explicitly.

## Y3. The fields and the leading rank at a new circle

At a physical solution to all the seam rows put $c=c_E=c_Q$ in the original normalization of K. It is even and close to $1+i\cos\theta$ as in W, with real pairs identified with complex numbers only on real arguments. Write $L_0=b^2+1/4+\partial_\theta^2$. For both pressures,
$$
                 \frac{p_\bullet(s,\theta)}{2s}
                           =c-\frac{s^2}{12}L_0c+O(s^3).           \tag{Y.5}
$$
Indeed the degree-two polynomial in the unreflected exterior variables is $2u a c$. At degree four the particular term is $-(u^2+a^2)2ua L_0 c/12$. The symmetric angular harmonic of degree four has zero normal derivative on each tangent ray. The cubic height of the wall changes the leading normal derivative only at relative order four, as follows by using the unit normal. The derivative of $\sqrt{R_c}$ multiplies zero. Reflection gives (Y.5) on the interface and K1 gives it on the chamber side as well. These formulas use the scaled unit conormal in the actual Euclidean metric.

The full ordinary expansions on the real face apply also after the shifts, by Taylor substitution in $\zeta\chi(s)$ through the required order. To justify this without assuming an analytic $c$, first use real $\zeta$, for which each finite substituted polynomial has the desired remainder, with any fixed number of differentiations available by E. Replace $\chi$ by $ds$ in this polynomial. For complex $\zeta$ the evaluations and fixed scaled derivatives on $s\asymp a$ grow at most as fixed inverse powers of $a$ by the local energy and smooth boundary estimates in scaled charts. These powers for a fixed requested derivative do not depend on the Taylor length. On a rectangle in the shift variable, with its base on the real axis and enough additional height, the two-constants bound from the harmonic measure of the base retains a fixed positive fraction of the arbitrarily high order. This gives any requested order on a fixed smaller strip by taking a sufficiently long Taylor polynomial first, then dropping its unnecessary terms. This argument for the **insertion of a new circle** will always have a fixed margin in $d$ at the current solution. That margin may depend on the previous circles. In particular
$$
             \|(p_Q-p_E)/(2R)\|_{\chi(R)}=O_N(R^N)
                                    \quad\text{for every fixed }N. \tag{Y.6}
$$
This is a statement for the fixed all-order starting graph as $R$ varies. In later corrections at that circle we will need only a finite number of the low estimates on a neighborhood, by continuity.

On the new circle write
$$
   P=(p_Q+p_E)/(4R),\qquad \omega=\det(P,P'),\qquad
                    \lambda=-\omega'/6 .                           \tag{Y.7}
$$
Primes indicate real angular derivatives. These data and their fixed derivatives are uniformly bounded on the shifted lines. The length of $P$ is bounded below on the real circle and $P\cdot P$ stays away from zero on the small strips. Also $\omega,\lambda$ have no simultaneous zero, including a fixed lower bound for $\omega^2+\lambda^2$ on the real line, by the low neighborhood of W. We shrink that neighborhood through as many low derivatives as needed, e.g. four. This is possible in the initial construction. Use the two linear projections on real pairs
$$
         L(X)=\frac{P\cdot X}{P\cdot P},\qquad T(X)=\det(P,X).       \tag{Y.8}
$$
Their complexifications on the strips are bilinear, without conjugating analytic arguments. The data being measured are $(p_Q-p_E)/(2R)$. In a linear step keep the projections at the current point fixed.

At two parameters $R,s$ and angular difference $q$, put $Q=q+i(\chi(s)-\chi(R))$ on the upper shift, with the opposite sign on the lower shift. The transverse part of the source $p_\bullet(s)/(2s)$ against the current $P$ at the observation angle has terms
$$
       \omega\sin Q+\frac12\omega' (2-2\cos Q)
                         +\frac{\lambda}{2}(s^2-R^2).              \tag{Y.9}
$$
In this formula the source angle is shifted at $s$, and $P$ and coefficients at $R$. Indeed the first two terms are the first and second angular derivatives, and the last uses $\det(c,L_0c)=\det(c,c'')$. On the collar the remainder for $|q|$ small is bounded by
$$
 C\{ |Q|^3+(R+s)^2|Q|+(R+s)^2|s-R|\}+O_N(R^N).
$$
For the last error use the actual difference of the two normalized pressures at $R$ from $P$. These estimates follow by (Y.5) and its higher terms after the shift as just proved. They can be differentiated any fixed number of times in the observation angle at fixed $q$. For derivatives in $q$ a power of $Q$ can be removed per derivative, and for first derivatives in $s$ the corresponding first-order Taylor bounds apply. More precisely one can first subtract the constant error at $R$ and its angular polynomial through degree two. The remaining first two angular Taylor coefficients of the error vary by $O((R+s)|s-R|)$ and the radial derivative of the angular constant remainder is $O((R+s)^2)$. These facts follow by the same substitutions with derivatives. We will use the coarser bound above and the cancellation of the constant against the principal odd singularity. The longitudinal projection of the source has leading value one and a smooth error $O(|Q|+(R+s)|s-R|)+O_N(R^N)$ in the same sense.

The occurrence of **both** $\omega$ and its derivative in (Y.9) is important. The transverse radial derivative alone changes sign near the two angular critical directions of its leading cosine.


# Local kernels at the moving reading

## Y4. Precise estimates used below

In a shape step use the actual positive scalar displacement in V and its reflected copy, with zero value at each reading. Its velocity into the exterior at the interface is the scalar times $1+O(s^2)$ by the chart, with the same factor on the other exposed arm. Let $H$ be that scalar. At a reading the Eulerian derivative of the conormal needs no correction for point motion because $H=0$. The rotated normal has derivative tangent to the surface, whereas the field gradient is normal. The Eulerian boundary value of either differentiated field is minus its normal displacement times the corresponding pressure. Therefore the derivative of $p_Q-p_E$ uses **minus** the sum of two outward Dirichlet-to-normal maps acting on the respective pressure products, and in the exterior also the response from the opposite face. The latter has the same input sign and pressure by the actual mirror invariance of the exterior problem. The finite chamber constraints and their derivatives are included throughout. After conjugating by $\sqrt{R_c}$ the operator in local cylindrical coordinates has smooth lower terms and is formally symmetric with the conjugated measure. Since the input is zero at the reading there is no zeroth-order conjugation term at the output. These statements concern derivatives at the actual geometry, before the pressure projections (Y.8).

We detail the kernels used for estimates. We include all smooth source density, normal and velocity factors except the pressure itself. Use $R,\theta$ for the observation, $s,\theta+q$ for the source, with $|q|\le\pi$. Work on either of the simultaneous shifts of Y2, or on the real line. On the real line the principal same-face kernel of each of the two **negative** outward maps at the flat metric is
$$
              A(p,q)=\frac1{2\pi}(p^2+q^2)^{-3/2},\qquad p=s-R .   \tag{Y.10}
$$
This is the derivative of the half-space Poisson kernel away from the origin. With the shift use $Q$ from Y3 in place of $q$, continuing from the real formula. The complete flat quadrant same-face kernel is
$$
                       A(p,Q)-A(s+R,Q).
$$
For the opposite ray in that quadrant it is
$$
                  \frac{6Rs}{2\pi}(R^2+s^2+Q^2)^{-5/2}.             \tag{Y.11}
$$
Indeed one subtracts the reflected Poisson kernel, then takes the inward derivative on the other ray. These formulas may be periodized by summing over $q+2\pi k$.

Here are estimates with constants for a fixed starting member, uniform for $R$ small. They hold with any chosen fixed finite number of simultaneous angular derivatives (vary $\theta$, keep $q$ fixed). Each additional derivative in $q$ is available at cost $C\ell^{-1}$, where
$$
 \ell=|s-R|+|q|\ \text{on the same face},\qquad
 \ell=R+s+|q|\ \text{on opposite faces}.
$$
Only finitely many such costs are needed. In estimates with $\ell$ outside a small fixed collar size use that fixed size in its place. Set
$$
       D_\ell=\min(1,R/\ell)^{3/4}\min(1,s/\ell)^{3/4}.
$$
The unshifted or shifted kernels $K_{\rm act}$ have the following comparison on the collar.

* Their size is at most $C D_\ell\ell^{-3}$. Compare to rotational kernels $K_{\rm rot}$ with the same fixed jets, using the same reparametrization and a rotational local Dirichlet inverse. Then
$$
             |K_{\rm act}-K_{\rm rot}|
                      \le C D_\ell\ell^{-3}(R+\ell)^2 .            \tag{Y.12}
$$
* Write $K_{\rm fl}$ for the corresponding complete flat quadrant kernels above. Then
$$
             |K_{\rm rot}-K_{\rm fl}|
                      \le C D_\ell\ell^{-3}(R+\ell).               \tag{Y.13}
$$
For fixed $s,R$ off the same-face diagonal the rotational kernel and the flat one obey
$$
                \int_{-\pi}^{\pi}K\,\sin Q\,dq=0.                  \tag{Y.14}
$$
* At $\ell<cR$ on the same face, for either difference with exponent $a=2,1$ respectively one may first remove a homogeneous principal kernel, even in $(p,q)$, with constants bounded by $CR^a$. The remainder is bounded by $CR^{a-1}\ell^{-2}$. In the removed kernel the coefficients are frozen at the observation point. The size estimates include the finite angular derivatives specified above. The ordinary principal value of each homogeneous singularity, paired with a smooth input zero at the reading, is used.

We give a proof to address possible global effects of the actual nonlocal inverses, edge losses and shifts. The estimate uses the bounded inverses for the one fixed member and will not require uniformity as the passages of U degenerate.

## Y5. Energy proof of the kernel bounds

Use the local flattened quadrant charts. The leading coefficients at a seam point are Euclidean up to the small shear of Y2. On a sufficiently small patch the divergence forms after scaling to the unit ball are small bounded perturbations of the ordinary Dirichlet energy, also for the complex shifts. Lower-order terms in scaled units are small. The required global inverses are the bounded truncated radiation and bordered inverses already proved, with all finite-dimensional variables retained. On the collar the equations for a variation are homogeneous off its boundary inputs. In the chamber, the moment multiplier sources and spectral-control variations are away from the collar.

Here are details of how to use energy estimates for such boundary kernels. We use energy with the $L^2$ term on the global domains. On a ball of radius $a$ centered at a face or edge the interior norm can be taken to be $\|\nabla v\|_2+a^{-1}\|v\|_2$. For homogeneous fields with zero face data the second term is controlled by the first by scaling. At an edge-centered ball the local energy norm on a concentric ball of radius $\delta a$, $0<\delta<1/2$, is at most
$$
                          C\delta^{3/2+3/4}
$$
times that on the original ball. For the Euclidean harmonic equation, double odd reflection gives the estimate with exponent $5/2$ by vanishing of the constant and linear terms and the unit ball gradient estimates. Choose one fixed small ratio so this estimate has a factor less than half the desired power. The harmonic replacement with the same boundary values on the ball differs in energy norm by as small a multiple of the initial norm as desired by form comparison and zero-boundary coercivity. Use the gradient version of the estimates for this one-step argument and iterate, then use Poincaré on each final ball. This works uniformly at all smaller scales by the chosen coefficient neighborhood. It also works on small complex coefficient disks with the same uniform bounds.

The conormal evaluation at a point of the face a distance comparable to $R$ from the edge, on a homogeneous field in a neighborhood of radius $a$, is therefore bounded by
$$
                 C a^{-3/2}\min(1,R/a)^{3/4}                      \tag{Y.15}
$$
times local energy. For $R\gtrsim a$ use the smooth boundary gradient estimate in a smaller ball with scaled $C^k$ coefficients. Otherwise use the edge estimate down to scale comparable to $R$ before the gradient estimate. We recall that the local smooth estimates here can be obtained by tangential difference quotients in the weak equation with cutoffs, followed by solving for the two-normal derivative, iterating and using the scaled Sobolev inequality. They are uniform for the small complex perturbations because the coercive local gradient bound persists. A derivative of the evaluation in the angular variable costs $C/a$, also when $R\ll a$. In fact differentiate the solution by translations parallel to the edge, using interior cutoffs in balls of size $a$. For the resulting derivatives first use the energy estimate at size $a$ by difference quotients. To see the same decay to the edge, one may use the following vector version. In scaled coordinates take the list of angular derivatives through the specified order with each successive derivative multiplied by a sufficiently small fixed factor. Their equations have diagonal principal part as above and off-diagonal coefficients as small as desired, by the factors and the fixed scaled coefficient bounds. The harmonic replacement argument applies componentwise to this coupled system. Smooth estimates at the final radius apply to the system too. This proves the derivative assertion including the conormal coefficients.

For disjoint observation and source neighborhoods of radii $c\ell$, (Y.15) at both points gives the first bound $C D_\ell\ell^{-3}$. To make this step explicit, extend the local evaluation on homogeneous fields to an energy functional supported in the corresponding ball. One linear construction is to solve the local zero-side Dirichlet problem with the given energy function's values on the artificial spherical boundary, then evaluate at the point. The local solution has norm bounded by the original local norm by a zero-boundary correction, and it reproduces homogeneous fields on a smaller ball. This uses as testing space functions already zero on the physical walls. Adjust the radii or use an edge-centered ball as in (Y.15). The extended evaluation has the same bound up to a fixed factor, and depends analytically on small analytic coefficient variations. Apply the global inverse to one such functional and evaluate the other by the adjoint or transpose identity. This computes the double conormal kernel off the diagonal. Green's identity gives the boundary-input response by pairing the boundary values with the conormal of the zero-wall adjoint. In this argument the evaluation may first be extended only at the observation, where the input vanishes nearby. Its adjoint solution is homogeneous near the source, so the second extension is exact there. The same reasoning gives tangential derivatives at the source. For derivatives with both angles translated use simultaneous translation of the coefficient charts with a fixed cutoff, taking that translation to be constant on a smaller collar. Differentiation of inverse operators is bounded by the ordinary inverse identity. The local estimates persist for a fixed finite number of these derivatives by the vector argument above or by analytic variation of the coefficient Taylor polynomial in the translation parameter. In the latter argument the finite Taylor polynomial agrees to the required derivative order with the true translated forms, and is uniformly small on a fixed parameter disk after subtracting its base value. This avoids assuming analytic dependence of the smooth coefficients on real rotations.

The same proof controls the energy of the solution due to one point evaluation **outside** distance $a>C\ell$ by (Y.15) with this larger $a$, using its own distance $R$ or $s$ to the edge. Indeed test that exterior energy against arbitrary dual tests away from the point. Their inverse solutions are homogeneous on the larger ball, so the smaller evaluation functional applied to them is still the actual conormal evaluation. With the angular derivatives at the point the gain is $a^{-1}$ per derivative. Fixed smooth remote changes or finite-dimensional responses likewise carry the gain of (Y.15) at a fixed distance.

For the retuning terms more explicitly, the bordered inverse is used with prescribed moment derivatives, zero for the graph directions here. The remote controls have velocities given by the inverse of a fixed finite matrix times the integrated Hadamard products of the two frame conormals, as in (F.8). Equivalently the output of the extended bordered system has a finite-dimensional component from testing the boundary input against the conormals of the test-normalized modes. On the collar these conormals and the responses to each remote control obey (Y.15) at fixed scale. The finite-dimensional terms thus satisfy the stronger product bound $C(Rs)^{3/4}$ for a kernel acting on individual differentiated Dirichlet data. This description is valid for the actual common displacement: the matrix entries are sums of responses to the two scalar Dirichlet data, each a pressure times that displacement, since the two normalizations differ by invertible constant matrices. Smooth shifted versions follow by continuation or the same estimates. They can be included as matrix kernels in (Y.12). There is no need for a zero-Dirichlet inverse on a resonant space without the border.

## Y6. Comparisons and the diagonal convention

Take as rotational comparison the two local rotational right-angle collars with smooth walls of the same fixed six-jet (on both sides in $Q$), closed off by a Dirichlet boundary at a small fixed collar radius. The inverses there are coercive by the meridian Poincaré bound. Keep the reference parameter $s$, velocity factors and shift convention. The differences of the local form coefficients, densities and conormal factors through each required finite scaled derivative at distance $a$ to the edge are $O(a^2)$, by the common jets and the flatness of the reparametrizations. For this estimate angular translations and the shifts can be included by the real Taylor argument of Y3 applied to the graph coefficients, or directly by the finite shifted bounds and zero jets. For the derivative of the graph with respect to a real perturbation the only factor included here is the transformation of its scalar into normal motion. The comparison to the flat quadrant uses instead $O(a)$. The flat problem includes the shift (Y.3) on each face. Locally this is just the shifted pullback of the ordinary flat wedge, so its kernels are the explicit ones above by continuation of real reparametrizations. One can either cut it off at a fixed radius, or use the infinite quadrant with flat energy and the periodic Green kernel locally. For clarity, on the infinite quadrant use the closure of compactly supported functions in gradient norm with zero side values. Local $L^2$ norms are controlled by Poincaré against the sides, and the inverse from the gradient dual is bounded by coercivity. The reflected Poisson formula gives its kernel by checking the zero side values, decay, harmonicity and finite energy for smooth compactly supported side inputs away from the corner. Summing the periodic translates preserves these checks, using the reflected difference for far terms. The constant axial Fourier mode decays as well. Alternatively one obtains the formula by taking the angular Fourier coefficients of that periodic sum and using energy uniqueness on each meridian quadrant.

For the comparison of exponent $a_0=1,2$ in (Y.12)–(Y.13), compare first the evaluation functionals at radius $c\ell$. The local solution construction gives an additional factor $C(R+\ell)^{a_0}$ for their difference. Indeed extend the small difference of the scaled coefficients analytically by a complex multiple of size $c_1/(R+\ell)^{a_0}$ in the local problem. The previous energy estimates, including the edge and derivative versions, stay uniform there. Apply Cauchy's estimate. The same applies to conormal factors. For the inverse between the two functionals use the resolvent identity on the common collar. On the region within $C\ell$ of the points use the small form difference there and the two energy bounds at scale $\ell$. On dyadic annuli of size $a>C\ell$ about the points, use the two exterior energy bounds from Y5. This adds at most
$$
           C\sum_{a\ge C\ell}(R+a)^{a_0} D_a a^{-3}
                        \le C'(R+\ell)^{a_0} D_\ell\ell^{-3}.
$$
Gradient controls suffice for the lower terms using the local scaled Poincaré bound on a slightly larger region, or the $L^6$ bound on a cutoff exterior portion. More explicitly the exterior estimate by duality holds also for $a^{-1}L^2$ on these annuli: a test of scaled dual size one has bounded global energy-dual norm by the three-dimensional Sobolev estimate locally, after flattening and extension by zero across Dirichlet faces. The local bound in the periodic infinite comparison follows from the same estimate on a fixed larger collar with Poincaré at fixed scale.

For domains different outside the collar use the two inverse solutions, one transposed, and test their equations against each other with a common cutoff equal to one on a smaller collar containing the functional supports. The difference of the local forms just estimated and the cutoff commutator at fixed distance are the full comparison, since both tests are then supported away from remote equations. The commutator costs $O((Rs)^{3/4})$. This also proves the derivative bounds by the same tests on differentiated functionals and coefficient families. For separated points outside the comparison scale the original estimate suffices. This proves (Y.12) and (Y.13). Identity (Y.14) follows by evenness and translation in the angular variable at real shift parameters, and then analytic continuation. At $s=R$ use principal value when needed.

Here are details at $\ell<cR$. On a neighborhood of size comparable to $R$ of the observation point use local coordinates scaled by $R$. For a single such kernel the ordinary local principal kernel is the half-space formula of the frozen coefficients, including face and conormal factors. The frozen formula follows by linear change of variables, using the induced norm on the tangent plane and the constant boundary density and conormal factors, continued on the small complex coefficient ball. It is even in the two tangent coordinates taken together. The error in the scaled kernel is bounded by $C(\ell/R)^{-2}$ by the same resolvent comparison just proved, now on the smooth face with exponent one about the observation point. The distance to the edge in scaled units is bounded below. The estimate holds also for the finite derivatives by the same proof with the scaled coefficients. If localization is desired first replace each domain by a common patch of size comparable to $R$, imposing a remote Dirichlet condition. For the **difference** of the errors it is necessary to keep the additional factor $R^{a_0}$ in those scaled units. To see this directly, represent each smooth neighborhood kernel by its Dirichlet patch kernel and the correction from its artificial boundary. The correction for the difference costs $O(R^{a_0})$ in scaled units, with the stated derivatives. Indeed in physical variables the cutoff commutator argument at distance $c'R$ uses the two solutions on this annulus. Their energy sizes there are $O(R^{-3/2})$, and the differences are $O(R^{-3/2+a_0})$ by the inverse comparison with **one** point functional and a dual test supported on that annulus. The latter test has unit dual size, so on larger annuli of scale $a\ge R$ the energy of its inverse can be bounded by a constant. One can improve that bound to $C(R/a)^{3/2+3/4}$ when the test is measured on the scaled local energy at size $R$. In fact pair it with inverse solutions from outside scale $a$ and use the edge decay in Y5 on a ball of size $C R$ containing its support. This gives the summable dyadic bound for $a_0=2$ as well as $a_0=1$. For the estimates of annular gradient and scaled $L^2$ take exactly such local tests. A point functional needed only for distant response can be taken at radius comparable to $R$ by the reproduction property. The localized inverses have the same estimates, and one takes the difference of the commutator identities. For the two scaled Dirichlet patch kernels subtract their frozen parts and apply the single remainder estimate on a complex interpolation disk of radius $c R^{-a_0}$ in the coefficient difference. Cauchy's estimate supplies the factor $R^{a_0}$. Scaling back gives the asserted $O(R^{a_0-1}\ell^{-2})$.

Finally the principal values in (Y.10) have no additional tangential first derivative distributions for the real problem. For a smooth input zero at the point remove an even radial neighborhood of radius $\eta$ by a scaled smooth cutoff. The local solution to the removed datum, scaled on that neighborhood and divided by $\eta$, has bounded local energy and tends to the frozen finite-gradient-energy half-space solution for linear tangential data times that cutoff. Indeed an explicit scaled lift has global real energy norm $O(\eta^{3/2})$ before dividing and scaling, so the bounded inverse gives compactness, uniqueness of the limiting finite-energy solution and strong local derivative convergence by the smooth estimates. In the chamber the finite-dimensional terms are remote and vanish in this limit. The limiting solution is odd under simultaneous tangential reversal in boundary-normal linear coordinates, so its conormal at the center vanishes. For a general flattened metric use the frozen conormal, carried to ordinary normal by that linear change preserving the tangent plane. Thus the deleted contribution tends to zero. The same proof works for the small complex metrics using coercivity on the half-space and continuation of the linear frozen calculation. Equivalently continue the principal value identity using uniform integrability after subtraction of the linear term against the even principal kernel. This finishes the kernel proof.


# Three radial profiles for all angular frequencies

## Y7. The flat moment table

The two same-face kernels together give, in the variables $t=(s-R)/K$, $y=q/K$, the direct coefficient $K^{-1}a(t,y)\,dt\,dy$, where
$$
   a(t,y)=\pi^{-1}(t^2+y^2)^{-3/2},\qquad
   m_k(t)=\int_{\mathbb R} a(t,y)e^{iky}\,dy,\qquad k\ge0.          \tag{Y.16}
$$
Use $\langle k\rangle=1+k$ in the rest of this chapter. Write $v=s/R=1+\tau t$ and
$$
          W_\tau(t)=
          \exp[-4\tau^{-2}(\sqrt v+1/\sqrt v-2)]\quad(v>0),
$$
extended by zero to $v\le0$. At $\tau=0$ use $e^{-t^2}$. We claim that for all sufficiently small $\tau>0$, $d_{\max}>0$, there are real profiles $\phi_j(t,k)$, $j=0,1,2$, vanishing at $t=0$ and with
$$
                           \int\phi_j(t,k)\,dt=0                   \tag{Y.17}
$$
such that
$$
 \begin{split}
 \langle k\rangle^{-1}\int e^{-dkt}m_k(t)\phi_j(t,k)\,dt &= {\bf1}_{j=0},\\
 \int e^{-dkt}(t+\tau t^2/2)m_k(t)\phi_j(t,k)\,dt &= {\bf1}_{j=1},\\
 -\frac{\langle k\rangle}{k}\int e^{-dkt}\partial_k m_k(t)
                                           \phi_j(t,k)\,dt &= {\bf1}_{j=2}.
 \end{split}                                                       \tag{Y.18}
$$
At $k=0$ the last line means the continuous limit. The first line uses symmetric principal value. The profiles are combinations of $t^p W_\tau$ for $p=1,2,4,6$, with coefficients bounded by $C\langle k\rangle^{\min(p,4)}$.

To prove this, first take $d=\tau=0$ and as column basis take $t^p W_0$, $p=1,2,4$, each with a multiple of $t^6 W_0$ subtracted to give zero mean, multiplied by $\langle k\rangle^p$. The odd column supplies the nonzero second entry and is zero in the other rows. For the even columns, with $x=t^2$ the weights in (Y.16) and the negative $k$ derivative divided by $k$ are positive multiples of
$$
            f(x)=\int_0^\infty e^{-x z-k^2/(4z)}\,dz,\qquad
            g(x)=\int_0^\infty e^{-x z-k^2/(4z)}\,\frac{dz}{z}.
$$
This follows by integrating the Gaussian representation of $(t^2+y^2)^{-3/2}$. For $k=0$ subtract $g(1)$ in the second weight before taking the limit; this is allowed by zero mean. The function $f$ is strictly decreasing and $g'/f'$ is strictly increasing as a function of $x$. Indeed it is the reciprocal of the mean of $z$ under density proportional to $e^{-x z-k^2/(4z)}$, whose derivative is minus its strictly positive variance. Hence the evaluation determinant of $1,f,g$ at three distinct increasing positive arguments is nonzero with constant sign. Pairing these three functions against $x,x^2,x^3$ with the Gaussian measure transferred from the real line gives a nonsingular matrix. Expand the determinant and symmetrize the three integration variables to obtain the integral of the two evaluation determinants on ordered triples; the other determinant is a positive product of powers and the Vandermonde. All products in this calculation are integrable, also at zero. The zero-mean constraint therefore leaves the required invertible two by two matrix.

At large $k$ rescale $t=x/k$ in the integrals. We have $m_k(t)=k^2 m_1(kt)$ and $\partial_k m_k(t)=k (\partial_\eta m_\eta)(kt)|_{\eta=1}$. The limiting columns use $x^p$ instead of the zero-mean polynomials because the subtractions at degree six disappear. Again the odd moment is positive. For the even pair the ratio $g/f$ at $k=1$ is strictly increasing in the squared argument: it is the expectation of $1/z$ under the same measure, with strictly positive derivative by the strict covariance sign. The two-column determinant is thus again nonzero. This proves the uniform inverse bound at $d=\tau=0$.

For the continuity on the compactified parameter set take the same scaled columns with $W_\tau$ and their own zero-mean subtractions. The subtraction coefficients before scaling are bounded and converge. Indeed $W_\tau$ has uniformly rapid decay with all fixed polynomial weights, also with fixed powers of $1/v$. For $|t|\ge1$ it is bounded by $C e^{-c\sqrt{|t|}}$ uniformly by the formula in $v$, absorbing the powers after reducing $c$. Near zero the columns are uniformly smooth. The Gaussian formulas bound $m_k$ by $C|t|^{-2} e^{-c k|t|}$ and the second weight $g$ for $k>0$ by
$$
                 C(1+|\log(k|t|)|)e^{-c k|t|}.
$$
For the latter split the $z$ integral at $1/t^2$ and $k^2$ when $k|t|$ is small, and otherwise extract the exponential by the inequality between the arithmetic and geometric means before scaling. The first bound also holds for $\partial_t^l m_k$ with a factor $C_l |t|^{-l}$ after reducing $c$. At $k\downarrow0$, subtract $g(1)$ as before. Then $|g(t^2)-g(1)|\le 2|\log|t||$ by differentiating under the integral. The additional term with $(e^{-d k t}-1)g(t^2)$ goes to zero in the pairing by the displayed bound. For the first line near $t=0$ subtract the odd linear term with an even cutoff. At large $k$ the same subtraction works in $x=kt$ variables. These estimates give continuity and dominated passage to all the limits above, taking $d_{\max}$ sufficiently small. Compactness gives (Y.18) with the claimed coefficient estimates.

## Y8. Actual global controls

Use a parameter $d$ for which the current shifted charts exist. The shape variable for a circle is a triple $a=(a_0,a_1,a_2)$ of real even $L^2(S^1)$ functions. On the entire positive reference use the following added scalar in V1:
$$
   \sum_{j=0}^2\sum_{l\in\mathbb Z} a_{j,l}\,
       \frac{\phi_j((s-R)/K,K|l|)}{s/R}
              \,T_l\, e^{-d|l|s}\,\mathcal B_R(s),\qquad s=U_* .    \tag{Y.19}
$$
Here $T_l$ is (V.1), equal to $e^{il\theta-|l|\sigma(s)}$ on the collar. The divisor $s/R$ cancels the leading radial size of the physical pressure at the source in (Y.5) divided by $2R$. The velocity is zero on the buried arm before the three-control retuning. Its Taylor coefficients at the seam are all zero. For a finite ordered list of decreasing radii take
$$
 \mathcal B_R(s)=
   \prod_{R'>R}\left(\frac{1-s/R'}{1-R/R'}\right)^{16}
   \prod_{R'<R}\left(\frac{1-R'/s}{1-R'/R}\right)^{16}.             \tag{Y.20}
$$
The products run over the other readings. Thus no point on any reading moves in these directions. When a new smallest $R$ is inserted, its multiplier on the scale $s=R v$ differs from one by $O(R|v-1|)$ times a fixed polynomial in $v$; constants can depend on all earlier circles. For an earlier profile the additional multiplier tends to one with all its effects in real smooth norms, by the flatness at zero. We only need these assertions one insertion at a time.

At fixed $R,\tau,d>0$ formula (Y.19) gives a bounded map from the three real $L^2$ spaces to **every fixed real smooth norm**, with bounds at most polynomial in $1/R$ as $R$ decreases for this insertion, with the earlier list fixed. Indeed each derivative costs only fixed powers of $1/R$, $1/s$ and $1+|l|$ on the collar, with $e^{-d |l|s}$ and the rapid weight in $v$ still available. Use $s=Rv$ to sum the weighted series. On the rest of the reference $s$ is bounded away from zero and $T_l$ is smooth with fixed derivative costs polynomial in $1+|l|$ since its base has modulus at most one even at the poles. At fixed list the high-frequency tail in each real norm is bounded by $C\exp(-c M^{1/3})\|a\|_2$ beyond $|l|=M$, by minimizing $c_R/\sqrt s+d|l|s$. Constants in this last statement can depend on all radii. In shifted real charts at any parameter $d'<d$ the required fixed derivatives have bounds polynomial also in $(d-d')^{-1}$ by the same estimates with $d-d'$ replacing $d$. The multiplier (Y.20) has harmless fixed powers in these estimates.

## Y9. Complex graph convergence norm

The same direction is analytic on the open positive arm and on a uniform smaller disk of type (NC1) in the **reference** positive variable $u$, at real angles. The complex norm we keep consists of the supremum divided by $|u|^2$ on this disk, also summed absolutely over the angular terms, and fixed complex neighborhoods of the remaining compact part as in V3. Here and below fix a short positive lower bound for $d$, independent of the number of future circles.

Indeed near the seam $s=U_*$ differs from $u$ by an exponentially flat term with the same derivative bounds in the sector of V. The logarithm of $R_*/R_c$ is exponentially flat as well. Thus on $\Re u>D|u|^2$ near zero with $D$ fixed sufficiently large,
$$
 \Re s\ge \tfrac12\Re u,\qquad
              |T_l e^{-d|l| s}|\le e^{-c|l|\,|u|^2}
$$
for real angular arguments. The real parts of $\sqrt v,1/\sqrt v$ are bounded below by fixed multiples of their moduli. Consequently every fixed power of $v$ and its reciprocal, including the powers of $t$ in (Y.19), can be used with the rapid decay at both ends, for constants depending on $\tau$. Summing first over $l$ costs fixed powers of $|u|^{-1}$, absorbed by this decay with polynomial factors in $1/R$. On the remaining compact open arm take small fixed complex neighborhoods with $\Re s>c_1>0$, and with the modulus of the base in $T_l$ at most $\exp(d_{\min} c_1/2)$ by continuity, where $d_{\min}$ is the indicated positive lower bound. This proves the complex norm estimate, again polynomial in $1/R$.

In taking sums of these directions we keep their total change small in that norm. All previous positive corrections of V can still be used on their smaller common complex regions. On the actual graph the difference of the new physical positive-coordinate parameter from $u$ is exponentially flat owing to the factor $\ell$ of V1, since the total scalar remains bounded. The derivative of this difference is exponentially flat on a smaller disk by Cauchy's estimate on disks of radius $c|u|^2$. On $\Re u>D'|u|^2$ with $D'$ sufficiently larger, those small disks are available, so the contraction for the inverse parameter in V3 still applies. This verifies (NC1) for the actual graph; in this argument its angular variable need only be real. The same complex norm gives analyticity at every open positive point. For example on a fixed compact subinterval of the disk away from zero, the angular exponential decay just proved supplies ordinary analytic angular neighborhoods as well. In fact on any such compact set one can bound the sum of the suprema with a sufficiently small common angular strip, by reserving half the angular damping in the displayed bound. In the construction the summable complex allowances include this half-damping version of the estimate. No finite angular cutoffs of the old readings have to be imposed on the physical problem.


# A uniform inverse at a new circle

## Y10. Statement and error norm

We give the estimates for a smallest circle $R$ at a fixed solution with all seam orders, as $R\downarrow0$. All previous radii are held fixed. In (Y.19) put
$$
    u_j(\theta)=\sum_l a_{j,l}e^{-\chi(R)|l|}e^{il\theta},
                    \qquad \|u_j\|_{\chi(R)}=\|a_j\|_2 .
$$
Use the angular operators
$$
        J_K=1+K|D_\theta|,\qquad D_K=K\partial_\theta J_K^{-1},
$$
where $|D_\theta|$ has symbol $|l|$. All angular norms in this part are (Y.4) at $\nu=\chi(R)$. For a longitudinal and a transverse output $(X_0,X_1)$ use the norm
$$
    \|K J_K^{-1}X_0\|_\nu+
    \inf\{\|f\|_\nu+\|g\|_\nu:
                        X_1=K f+\omega D_K g\}.                    \tag{Y.21}
$$
The functions can be taken even for the even outputs here. At fixed $K>0$ the transverse norm is equivalent to (Y.4), with upper bound $K^{-1}$ in this comparison. The infimum is attained by the orthogonal complement of the closed kernel in the two-function Hilbert space if one uses the equivalent square-sum convention. Thus a bounded linear splitting is available.

Consider the true derivative in (Y.19), for $p_Q-p_E$ divided by $2R$, projected by (Y.8). Then
$$
 \begin{split}
           K J_K^{-1}X_0 &= u_0+e_0,\\
           X_1&= R\lambda u_1+\omega D_K u_2
                         +K\lambda B(a)+K e_1+\omega D_K e_2,     \tag{Y.22}\\
        \|B(a)\|_\nu&\le C(1+|\log\tau|)\|a\|_2,\qquad
        \sum_j\|e_j\|_\nu
           \le \big(C\tau+o_{R\to0;\tau}(1)\big)\|a\|_2 .
 \end{split}
$$
Here $B$ is linear and all constants can be chosen uniformly in the indicated compact interval of $d$ with $d_{\max}$ small. We first use finite angular inputs and then extend by continuity. We prove (Y.22) in Y11–Y13.

It gives a bounded right inverse in (Y.21) with constant independent of small $R$. Indeed solve first the longitudinal and transverse principal equations without $B,e$. For target $K f+\omega D_K g$ use
$$
       u_1=\tau\,\frac{\lambda f}{\lambda^2+\omega^2},\qquad
       u_2=g+J_K\partial_\theta^{-1}
                          \frac{\omega f}{\lambda^2+\omega^2}.     \tag{Y.23}
$$
The argument of the zero-mean primitive is odd, and $J_K\partial_\theta^{-1}$ is bounded on zero-mean data. These multiplication operators are uniformly bounded by Y3. An even $K\lambda B(a)$ term is corrected directly by an increment of size $\tau\|B(a)\|_\nu$ to $u_1$ with the appropriate sign. Thus successive corrections in the input norm contract after choosing $\tau$ small, then $R$ small. This proves the right inverse. The use of the full transverse splitting avoids treating the second term of (Y.22) as small when $K|l|$ is large.

We give two conventions for the estimates. The contribution of one input mode, after shifting the output to either line in (Y.4), will be written $a_{j,l}e^{il\theta}$ times a multiplier which can depend on $\theta$. A uniform bound $C$ on that multiplier and its first four derivatives in $\theta$ gives operator norm at most $C'C$ by Fourier convolution with $(1+|m|)^{-4}$ on both lines. A multiplier bound $C(1+K|l|)$ costs the same after output $J_K^{-1}$; the ratio for frequencies $l,l+m$ is bounded by $1+|m|$. For an odd output a multiplier bound
$$
                            C\min(K|l|,1)
$$
costs the same after output $D_K^{-1}$ on nonzero modes: the analogous ratio is bounded by $2(1+|m|)$ when $l+m\ne0$. All odd outputs used this way below come before multiplication by $\omega$. Their parity refers to **real** angular arguments, before the two analytic shifts. For example the angular convolution against a rotational kernel times $\sin q$ is odd on even data. All the estimates on shifted copies of the same expressions give the required norms of the unshifted distributions, by testing Fourier coefficients and continuation in the shift parameter. Any division of an expression into shifted estimates without an analytic splitting will only be used to bound a whole expression which does have this continuation.

Also, the kernels on earlier fixed circles can use the same estimates with constants depending on those circles. In continuity arguments the estimates for a fixed radius allow ordinary small errors depending on that radius, **except** for an order-one transverse leakage. That leakage is absent identically. At the common observation the two negative outward maps have exactly the same homogeneous principal kernel, including the scalar speed factor. This follows from their identical tangent metric, also on the shifts by continuation. Consequently their sum on the constant source pressures at the point is parallel to $P$ and is killed by $T$. This cancellation is needed even for a difference of pressures smaller than every fixed power of $R$.

## Y11. The explicit flat terms

Take $k=K|l|$ and write $\mu(k)=\min(k,1)$. On the shift with sign $\delta=1,-1$ the angular factor at the source, with $e^{il\theta}$ removed, is
$$
                 e^{ilq} e^{-(|l|+\delta l)\chi(s)}.              \tag{Y.24}
$$
Its modulus is at most one. In the complete flat terms, with the smooth angular weight temporarily replaced by a polynomial in the **unwrapped** $Q=q+i\delta(\chi(s)-\chi(R))$, periodize the product with its kernel. In the integral in $q$ this uses the whole real line. For the constant and linear weight we can move the line of integration to the real axis and obtain the common factor
$$
                  e^{-(|l|+\delta l)\chi(R)}
                  e^{-d k t-|l|(\sigma(s)-\sigma(R))}.             \tag{Y.25}
$$
Indeed $|\chi(s)-\chi(R)|\le c|s-R|$ with $c<1/4$ in the collar, so no singularity is crossed. For each $t\ne0$ the identity follows by Cauchy's formula, and the first moment in (Y.18) uses its symmetric finite limit in $t$. For this use of iterated integration, a smooth even deletion at the origin and symmetric deletion of $|t|<\eta$ give the same limit: their linear contribution against the frozen even principal part vanishes by simultaneous reversal, and the remainder is integrable. The linear term on the angular line will be justified by the complete quadrant comparison in Y12.

For the direct kernel take the longitudinal source equal to one, and in (Y.9) keep $\lambda(s^2-R^2)/2$ and $\omega Q$. Drop $\mathcal B_R-1$ and the flat difference in (Y.25) for this leading calculation. The longitudinal row has factor $K^{-1}$ and uses the first integral in (Y.18). The radial row has factor $R\lambda$ and uses the second integral. The linear angular row uses $-i\,{\rm sgn}(l)\partial_k m_k$ multiplied by $\omega$. Thus (Y.18) gives exactly the three principal entries in (Y.22). Both copies of the direct kernel were used, explaining the factor in (Y.16).

We record the error estimates for this calculation. On the real collar the multiplier $\mathcal B_R-1$ is bounded by $C_\tau R|t|$ times a fixed polynomial in $v$. The flat exponential difference in (Y.25) can be removed against the decaying kernel transforms with error bounded by a factor
$$
          C_{N,\tau}R^N(1+|t|)^N k|t|\, e^{c k|t|}
$$
for any fixed $N$ (increase the polynomial power if needed), with $c$ as small as desired by reducing the collar. This follows from the flat derivative bound of $\sigma$. These changes cost $O_\tau(R)$ in the first normalized moment and the radial moment, by the estimates in Y7 after the substitution $x=kt$ for $k>1$. In the angular moment divided by $\mu(k)$ they cost at most $C_\tau R(1+|\log R|)$, since every nonzero frequency has $k\ge K$. For frequency zero the linear term itself is zero. The truncated tails beyond the collar are smaller than any power of $R$ with the same conventions. Concretely, for large $k$ the exponential decay in $k|t|$ beats all polynomial frequency factors. For $k\le1$ the radial weight has rapid decay and the logarithmic bound suffices.

The image and opposite-ray terms are treated as follows. Before the $t$ integration, the same-face image has transform $m_k(2/\tau+t)$ in the units of (Y.16), with $2/\tau+t\ge1/\tau$. At the opposite wall the transform is a fixed numerical multiple of the transform of
$$
        \tau^{-2}v\,(\tau^{-2}(1+v^2)+y^2)^{-5/2}.
$$
Thus the longitudinal and the radial moments are $O(\tau^2)$, using bounded moments of the weight for $k\le1$, and the extra decay $e^{-c k(1+v)/\tau}$ for large $k$, which absorbs also $e^{-dkt}$ for the small $d$ in Y7. This gives $O(\tau)$ in the transverse norm after the radial factor $R$. The angular derivatives of the transforms, divided by $\mu(k)$ and integrated against the profiles, are $O(\tau)+o_{R\to0;\tau}(1)$. Here the zero means (Y.17) are important. The preceding small changes from (Y.25) and $\mathcal B_R$ again cost $o_{R\to0;\tau}(1)$. For the unmodified weights subtract the value at $t=0$ of the differentiated transform times $e^{-dkt}$. For the image the bound for its $t$ derivative is
$$
 C\frac{k}{\mu(k)}
 \left[\frac{1}{2/\tau+t}
         + d k(1+|\log(k(2/\tau+t))|)\right] e^{-c k(2/\tau+t)}
$$
when $k>0$. This follows by the integral for $g$ in Y7; differentiating $g$ in its squared argument gives a constant multiple of $f$. It is at most $C\tau$, with rapid decay also in $k$ for $k>1$. For the opposite wall rescale $y$ by $(1+v^2)^{1/2}/\tau$. The transform is $\tau^2 v/(1+v^2)^2$ times a fixed constant times the Fourier transform of $(1+y^2)^{-5/2}$ at $k(1+v^2)^{1/2}/\tau$. The latter transform has bounded second derivative, first derivative zero at zero and exponential decay with its first two derivatives at infinity, by a contour shift of size $1/2$. Differentiation in $k$ and then $t$ gives the same $O(\tau)$ bound after dividing by $\mu(k)$, including the damping factor. Integration against the signed zero-mean profile proves the claim. These angular errors occur with factor $\omega$ and are odd before that multiplication. Y10 now puts them in the required error norm.

## Y12. Estimates for integration against the actual kernels

We supply the bounds behind the remaining errors in (Y.22). In this step the large-frequency estimates use (Y.24), with its bounded modulus, directly on the shifted kernels. There is no unproved exponential estimate on the unknown geometry. Use the same estimates after four simultaneous angular derivatives as in Y4. Throughout, the pressure already carries its factor $s/R$ which cancels the divisor of (Y.19).

For the integration with a mode profile we give details of a dyadic estimate. On a smooth dyadic shell $\ell\asymp L$, write $h=L/K$. An integrand of kernel order $D_L L^{-3}$ with an extra factor bounded by $C L^j$, with $q$ derivatives costing $C/L$ each, has the following absolute bound after the two integrations in the wall variables:
$$
 C D_L L^{j-1}
 \min(1,h^{-1})\,
 \sum_{p=1,2,4,6}\langle k\rangle^{\min(p,4)}\min(1,h)^p
                                  (1+kh)^{-10}.                   \tag{Y.26}
$$
In this formula on the right $D_L$ may be replaced by $\min(1,R/L)^{3/2}$ when $L\ge K$, with a changed constant: use $s/R=1+\tau t$ and the available rapid weights for the other $3/4$ power. To prove (Y.26), at $kh>1$ integrate ten times by parts in $q$ against $e^{ilq}$. The scaled cutoff costs $O(L^{-1})$ per derivative, and the remaining angular exponent in (Y.24) has no $q$ dependence. The integration length in $q$ is of order $L$; the effective integration length in $s$ after the profile bound is at most $C\min(K,L)$. For $h<1$ use the vanishing at $t=0$ and $|t|\le C h$, and otherwise integrate the rapid profile with any fixed polynomial weights. For the new smallest circle the factors from (Y.20) are bounded by fixed polynomials in $v$, uniformly as $R$ decreases. This proves the bound. Fixed separated smooth terms obey the same estimates with $L$ fixed and the appropriate edge gains. Away from the whole collar (Y.19) is rapidly small in every fixed norm as $R\to0$, also on the shifted charts there. Indeed the full shift can be kept on a smaller collar and reduced before leaving a larger one. Where it is reduced but still close to the full shift the estimate with (Y.24) and integration by parts applies, with fixed separation. On the remaining compact part use the unshifted rapid bound and the inverse estimates. No derivative in the output angle requires differentiating $e^{il\theta}$ in the multiplier convention of Y10.

We list consequences, summing dyadic shells. For $j=1$ the sum is bounded uniformly in $k$ for fixed $\tau$. For $h<1$ the factor from the profiles is bounded by $C\sum_{p=1}^6 (\langle k\rangle h)^p(1+kh)^{-10}$, and for $h\ge1$ use $C h^{-1}$. For $j=2$ the sum is $O(K(1+|\log\tau|))$ uniformly: between $K$ and $R$ each shell costs $O(K)$, and farther shells have the extra factor $(R/L)^{3/2}$. For $j=3$ it is $O(KR)$ using that same far factor. Bounds with one angular derivative of a coefficient on a shell are meant in the scaled sense stated above, and higher derivatives may be used up to the ten integrations. For $j=0$ an order-zero smooth factor gives $O_\tau(\langle k\rangle/K)$ provided the kernel near the diagonal has the even principal part of Y4. In fact the direct sum for $L<K/\langle k\rangle$ loses the linear term. On these shells subtract the contribution of the first radial linear term of the profile with all smooth factors frozen at the observation, against the homogeneous principal kernel. This is zero with an even shell cutoff. The residual gains $C\langle k\rangle h$ on the dangerous term from the Taylor difference of the profile, $e^{ilq}$ or the other exponential in (Y.24). Derivatives of the latter in $s$ cost $O(|l|)$ in absolute value. The next singularity bounded by $C L^{-2}$ is already covered by $j=1$. For a kernel difference of power $a_0$ in Y6 the corresponding contribution on $\ell<cR$ for $j=0$ is at most
$$
                C_\tau(R^{a_0}\langle k\rangle/K+R^{a_0-1}).
$$
One may always use even cutoffs at the singularity and fixed smooth partitions elsewhere. These arguments justify the absolute estimates after the indicated compensation for principal values.

For $K_{\rm rot}-K_{\rm fl}$ multiplying $\sin Q$ there is a stronger, useful bound
$$
                 C_\tau R\,\mu(k)                                 \tag{Y.27}
$$
per input mode, before multiplication by $\omega$. For $k\ge1$ sum (Y.26) with $j=1$ and the additional factor $R+L$ of (Y.13). For $k<1$, use (Y.14) first to replace $e^{ilq}$ in the angular integral by $e^{ilq}-1$. Use absolute integration with no angular integration by parts. Dividing by $k$ costs at most $L/K$ on each shell and the assertion for $k=0$ is immediate. On the shells $L\le R$ the summed bound is $C_\tau R$. For $L\ge R$ it is bounded by the sum of $C(R+L)(R/L)^{3/2}$, hence also $O(R)$. This proves (Y.27). The argument applies to the full angular integral on the collar, not to a truncated portion without its cancellation. Outside the chosen collar a radial cutoff of a rotational kernel still has that cancellation.

In passing from $\sin Q$ to the polynomial weight $Q$ in Y11 use the **complete** flat kernels. On the nearby portion the difference is bounded by the $j=3$ estimate. On periodizing, all the distant translates have combined error $O(KR^2)$: the same-face direct term minus its image and the opposite-ray term are $O(Rs(1+|q|)^{-5})$ for large $|q|$ with corresponding derivative bounds. This supplies $O(KR)$ overall, harmless even on dividing by $K$. Replacing $\sin Q$ in only the direct singular term before estimating the image separately by absolute values would not give this bound.

## Y13. Collecting terms and stability

For the longitudinal output the kernel errors (Y.12)–(Y.13), the source error in Y3 and the $j=0,1$ estimates of Y12 cost $o_{R\to0;\tau}(1)$ after applying $KJ_K^{-1}$. For instance a kernel difference with factor $R+L$ costs at most $C_\tau(R\langle k\rangle/K+1)$ before this normalization, using the near-diagonal estimate and for $L\ge cR$ the additional edge powers. The shifted projection uses only bounded fixed derivatives. Y11 gives the other specified errors, proving the first line of (Y.22).

For the transverse output first subtract the two source constants at the observation **together** against their common homogeneous principal term. This cancels exactly as noted in Y10. Any remaining terms involving the differences at the observation from the mean $P$ thus use only the $O(L^{-2})$ remainder with finite powers of $1/R$ at the innermost scales, and fixed inverse powers of $R$ otherwise. The differences and their required angular derivatives are smaller than every power of $R$ by Y3. This gives an arbitrarily small power in the resulting operator. The local scalar kernels can now be used with (Y.9). Remote matrix kernels acting on unprojected pressures are smooth with the product edge gain of Y5; they give $O_\tau(K R^{3/2})$ by direct integration with angular integrations by parts for high $k$. Indeed the retuning terms have bounded derivatives at fixed separated scale and the profiles can be integrated in $s$ with all needed polynomial weights. The same estimates apply to terms from any remote chart interpolation of the analytic velocity.

The errors after (Y.9) use the $j=1,2,3$ sums, since $|Q|\le C\ell$ and $R+s\le C(R+\ell)$ on small shells. They cost $O_\tau(R^2+KR)=o(K)$ at fixed $\tau$. For the linear angular term (Y.12) gives this same error, and (Y.13) uses (Y.27) followed by the $D_K^{-1}$ convention in Y10. For the radial term the error in (Y.13) carries $(R+L)^2 L$ because of the radial difference, also $o(K)$, and (Y.12) is smaller. The quadratic angular term in (Y.9) has coefficient $-3\lambda$ and uses just the $j=2$ bound. Put its entire scalar contribution in $K\lambda B(a)$, using the uniform logarithmic estimate there. All these arguments allow the finite angular differentiations of the multipliers in Y10. Together with Y11 they prove (Y.22).

For a fixed finite list of circles the mapping estimates persist on an open neighborhood in sufficiently many fixed derivatives of the real and shifted graphs. Indeed the direct subtraction using the current mean $P$ remains exact. The resulting order-zero transverse operator and the longitudinal operator measured with $J_K^{-1}$ depend continuously by the proof: the resolvent and frozen-kernel estimates apply to differences by analytic coefficient variation at fixed radii, and the pressure evaluations are continuous by the inverse and local regularity bounds. At fixed radii one may use $K^{-1}\|\,\cdot\,\|_\nu$ for transverse errors. The derivative comparison with an initial graph is in the coordinates of (Y.21) using the continued **current** projections; in particular a change of $P$ need not act as a bounded operator mixing the two output norms. It is the complete derivative evaluated in its own projections that varies continuously. Uniformity in the varying width parameter follows from the same estimates. For a fixed smooth graph with reserved strip all the stated neighborhoods can be chosen on a compact interval of available $d$ values. For the subsequent limiting arguments we will preserve finite strict operator margins on these charts. This concludes the proof of the new-circle inverse.


# Recovering all readings in the seam iteration

## Y14. Finite lists and the scalar correction

We use also the version of the preceding estimates with a fixed integer $p$ extra derivatives in the norm (Y.4) and the input $L^2$ norm of Y8, chosen as described below. The proof is unchanged using $p+4$ simultaneous derivatives in Y10: convolution after the Sobolev weights costs at most an extra factor $C_p(1+|m|)^p$. In (Y.23) take the same weights. The multiplier bounds of Y3 require the corresponding finite angular norms, available at the fixed starting member; the smallness choices, including $\tau$, can depend on $p$. Write $\mathcal L$ for the list of **unprojected** discrepancies $(p_Q-p_E)/(2R_i)$ with this angular norm on each corresponding strip. The projection and the norm (Y.21) are used to solve its derivative. In particular finite analogues of the same formulas can be used for data in the ordinary unprojected norm, paying fixed powers of the inverse radii.

We insert a new smallest $R$ at a solution to all seam orders and all previous readings. Maintain the following two strict conditions, empty or immediate by W2 before the first insertion.

* The full derivative on the finite list of lines has a bounded right inverse using the positive controls (Y.19) and the actual retuning. We retain the bounds in the projected norms as in Y13.
* The real basis direction $i B$ of W2, corrected by line controls so as to preserve the readings to first order, has for its degree-two response $D(c_E-c_Q)$ a nonzero value of
$$
           \mathcal P_c(X)=\int_0^\pi \det(c,X)|\det(c,c')|^{-2/3}
                                                        \,d\theta,
                     \qquad c=(c_E+c_Q)/2 .                        \tag{Y.28}
$$
The direction includes the graph and retuning parts of the correction. In this statement $c$ is the **seam** coefficient, distinct from $P$ at a reading. W2 shows nonvanishing for the bare basis direction at the initial solution. We require a uniform margin over the current compact range of $d$ parameters used for the derivative, allowing it to depend on the finite list.

We detail the estimates for extending these properties. For the old controls modified by the new factor in (Y.20) the old-to-old operator change tends to zero, uniformly in $d$. At any fixed old reading the new factor and its derivatives converge to one. The kernel estimates with the same principal cancellation give the assertion there. On the rest of its support one can first remove a small collar by an error small uniformly in $R$: the old profiles have rapid flatness there even after multiplication by a fixed power of $1/s$. Integrate by parts in the angular kernel at fixed separation to absorb the polynomial frequency factors in the shifted profile. The estimates work also for cross terms between distinct old circles, since each direction vanishes to order sixteen at the other readings. More explicitly near another circle the kernel differentiated six times at the source is bounded by $C\ell^{-9}$, integrable after multiplication by $|s-R_i|^{16}$ with uniform high-frequency gain sufficient for the $O((1+|l|)^4)$ factors. For the additional $p$ derivatives use simultaneous angular derivatives as above. On compact parts outside the collar the exponential damping of the physical profile or the separated-kernel argument of Y12 applies. Thus the old right inverse is retained with bounded norm, for instance by a Neumann correction on the original chosen input subspace.

The new-to-old operator has norm $O(R^{2+3/4})$. For $s\asymp R$ this uses the $s^{3/4}$ edge factor in the kernel at fixed separation, the $O(s)$ actual pressure and the width $O(R)$ of the integrated profile. The tail calculation is the same after $s=R v$, paying fixed powers of $v,1/v$ against its rapid weight. At each old circle use (Y.20) and the six integrations just described. Conversely the old-to-new operator has norm $O(R^{-5/4})$ in (Y.21). Indeed before dividing by $2R$ or taking the transverse norm it is $O(R^{3/4})$ by the same kernel bound. One can see uniformity at the new reading by separating $s>2R$ and $s\le 2R$. In the first part, any inverse powers of $s$ from the separation or the angular integrations are absorbed by the old profiles. In the second, the factor $|1-R/s|^{16}$ gives integrability even after those integrations, and all fixed inverse powers are absorbed by the old flat weight. These estimates use shifted kernels as in Y12. The normalized output of the bare basis direction on the new line is bounded before taking the transverse norm, by (Y.5). All constants can depend on the old list. The off-diagonal product is $O(R^{3/2})$. Block substitution with Y10 therefore gives a simultaneous right inverse with cost at most a fixed power of $1/R$. When correcting the old basis direction, the new control amplitudes have norm $O(R^{-5/4})$, and the additional changes to the old amplitudes tend to zero. Indeed first recover the old equations for the old, slightly modified profiles by a small correction, then use the block estimates.

We prove that (Y.28) retains its margin. For the new control with input of norm one,
$$
            |\mathcal P_c(D(c_E-c_Q))|\le C R^{3/2} .               \tag{Y.29}
$$
This estimate uses the starting all-order geometry. Use the leading calculation G2–G3 and H2 for independent wall motions. To recall why it applies, on an annulus at radius $\delta$ of fixed relative width, for any bounded scalar height $h$ in the physical signed graph coordinates, the two leading contributions when $c_E=c_Q$ and $d_Q=0$ are linear combinations of
$$
                  c\,X,\qquad
             L_0(cY)/4-Y L_0c/12 ,
$$
where $X,Y$ are the real moments of orders $2,0$ of its two ray values. This is the degree-two extraction in (H.3) without a basis velocity. It uses **only** those moments, as follows by the pairing in G3 before specifying them. A vanishing moment of order one is unnecessary at this degree: neither the leading wall field nor the degree-two dual expansion has a relative order one. Unchanged higher signed jets are automatic with annular supports. By the identity in W2 both displayed contributions are annihilated by (Y.28), since in the second case the projected expression is a constant multiple of $\omega_cY'+\omega_c'Y/3$, $\omega_c=\det(c,c')$, and $|\omega_c|^{1/3}Y$ vanishes at both ends.

For an annular height bounded by $H_0$ the remaining error is bounded by $C\delta^{3/2}H_0\|\psi\|_{C^{k_0}}$ against an angular test $\psi$: (G.5) uses the $L^2$ size of the boundary datum $O(\delta H_0)$ and (G.9) gives an even smaller face remainder $O(\delta^2(1+|\log\delta|)^C H_0)$. These estimates admit any fixed number $j$ of simultaneous angular differentiations if $H_0$ bounds also that many angular derivatives of the height. For detail, rotate the collar in the angular parameter, cutting back to the original charts away from it. Use the adjoint $L^2$ volume test in the moved coordinates. The zero-wall inverse and its adjoint have bounded derivatives as operators on the form scale by differentiating the inverse identity in those coordinates. Their local $H^2$ estimates on $L^2$ tests in G2 persist after those differentiations: on a nested collar each differentiated coefficient acting on the preceding local $H^2$ solution has $L^2$ divergence right side, and the energy bound holds on the larger collar. The volumes and boundary densities differentiate with bounded factors. Hence the small $L^2$ bulk estimate persists for the rotated Eulerian variation in this pulled-back sense. The angular derivatives of the residual in (G.9) obey the same estimate with differentiated coefficients when the test in the rotated coordinates is held fixed. The faces, extracted responses and moments are all translated in the core, so this gives the stated differentiated error against the same test. Coordinate pullback of the wall **speed** uses the translated annular height in physical graph variables, and no large radial derivative is required. The retuning derivatives use the same estimates as G2 at fixed geometry.

Take $j>k_0+2$, test against the Fourier characters and sum their bounds. This gives $C\delta^{3/2}H_0$ in supremum norm, now sufficient for the integrable weight in (Y.28). In (Y.19) choose $p$ larger than $j+8$ and any fixed extra angular costs in this argument. The angular derivatives of the graph height on $s\asymp\delta$ are then bounded by $C_N\min((\delta/R)^N,(R/\delta)^N)$ for each fixed $N$, by the profile bounds, even including the fixed reparametrization to physical graph coordinates. For this reparametrization the angular derivatives of any radial argument in the small collar are bounded by constant multiples of that argument, so use scaled radial derivatives of the profiles as well. Factors from differentiating the exponential in $|l|s$ are bounded by reducing its constant. A dyadic radial partition and summation gives (Y.29), with the compact remainder rapidly small. One may first truncate away from zero and then pass to the limit in all fixed real norms by flatness.

Combining (Y.29) with the correction cost $O(R^{-5/4})$ gives an $O(R^{1/4})$ change in (Y.28), in addition to changes tending to zero from the old profiles. This proves both strict conditions for the enlarged list. The same right inverse can be used to correct any analytic line data in the specified $p$ norms. All the estimates hold on a neighborhood of the graph at the insertion; the required neighborhood sizes in fixed derivatives can be chosen as fixed inverse powers of $1/R$, i.e. $c R^L$. Indeed the inverse norm is polynomial, (Y.19) has polynomial real smooth costs, and the projected differential in the fixed-radius estimates of Y13 is locally Lipschitz with polynomial cost. To see the last dependence, use the scaled estimates with the minimum fixed separation or radius comparable to $R$ at the new observation, and the uniform inverses in physical units. Near each observation subtract the common homogeneous transverse term before taking differences, as in Y13. In the other regions a finite number of derivatives and integrations by parts suffice. All inverse lengths and the density, projections and shifted coefficients in those estimates have only polynomial costs. The functional (Y.28) varies Lipschitz-continuously under small fixed low-norm changes since $\det(c,c')/\sin\theta$ stays uniformly bounded away from zero. Thus a previously selected direction at the insertion can be corrected at any nearby point by the line inverse so as to retain its scalar margin. These estimates also give uniform choices simultaneously over the compact range of $d$ in use.

## Y15. Analytic estimates for the combined finite-grade iteration

We explain in detail how to use these inverses with M3 and N. Work in the chart of U10 and V, adding the controls of Y8 without changing the reference. Use the integer $p$ fixed in Y14. At each step of a finite-grade iteration keep the maximum of the following errors, or their sum:
$$
         E_*=\|\mathcal F_n\|_\infty+
                  \sum_i\| (p_Q-p_E)/(2R_i)\|_{\chi(R_i),p}.       \tag{Y.30}
$$
Here the second norm is (Y.4) with $p$ derivatives, before projecting. Start with a margin for $d$ and spend a small part of it at each update. For example in one iteration with indices $N,N',\ldots$ as in M3 one may decrease $d$ after each update by a fixed small budget times $2^{-j-1}$ at step number $j\ge0$. This is at least $c N^{-1}$ along the iteration. In each use with a family of starting indices the budget is fixed before those indices are taken large. Finite working norms now include the required fixed real graph norms and shifted graph norms at the current width. Shifted estimates for a control from the line inverse use the **next** width, so by Y8 they cost at most fixed powers of $N$. The estimates of the linear response on the old shifted lines use Y10–Y14 on the current width, by continuity from interior shifts. All changes are actual real perturbations followed by the retuning in U7. Small shifted-graph neighborhoods and energy estimates at finitely many fixed derivative orders suffice for the line inverses; we fix enough orders for those estimates and their stated continuity. The higher norms for each new seam grade are separate.

We use three observations about the estimates. Constants and the fixed exponents may change from one finite list and grade to another.

1. Insertion at $N_{\rm in}$ given by (Y.32) permits polynomial bounds in $N_{\rm in}$ for every fixed required real or shifted derivative cost. The line inverse followed by real graph implementation, basis correction and true differentiated seam extraction has such bounds in these norms (without loss of width for the **real** outputs). Its actual shifted output after decreasing $d$ has just the additional polynomial costs described above. The true nonlinear remainder for (Y.30) in a small ball of the working norm has the usual quadratic estimate with polynomial cost. For the line part this follows directly from the analytic form inverse in the shifted charts of Y2, its prescribed remote retuning and local regularity at each fixed positive reading. In more detail one can first compute the real-parameter retuning analytically from the forms in the original charts. Use the same parameters in the shifted chart systems. On the real shift these are the same solutions, and the evaluations continue to the shifted lines. At a reading radius at least $R$ the scaled smooth open-face bounds require only fixed derivatives of these shifted forms in a neighborhood of size $cR$. Their conversion to unscaled norms and the factor $1/(2R_i)$ cost only fixed powers of $1/R$. Small complex balls in the chosen chart norm give the claimed Taylor estimate by the inverse identity and Cauchy's estimate. The unprojected data are used for the Taylor estimate, avoiding any order-one mixing of the two projections. For the seam outputs we use K4 in real charts as in M3. All estimates apply with fixed radii thereafter, allowing the polynomial high-norm factors of the last paragraph of M3. The low neighborhoods for the line inverses are then maintained by keeping the corresponding graph orders bounded and close.

2. The central moment and jet updates of K2 and V2 at scale $\delta=N^{-D_0}$ have very small direct effect on the line outputs when their basis increment is zero. Use bandwidth at most $M=\lceil N(\log N)^2\rceil$ for those updates. Their actual shifted norms cost at most fixed powers of $N$, as in V3, since $M\sqrt\delta$ can be made arbitrarily small by increasing $D_0$. For the **linear line response**, if $\delta$ is sufficiently small compared to the smallest reading radius, the operator norm on the angular amplitudes through fixed norms is bounded by
$$
          C N^{L_0}\delta^{1/2}(1+|\log\delta|)^C,                \tag{Y.31}
$$
with $L_0$ independent of $D_0$, including fixed polynomial costs in $R^{-1}\lesssim N$ if needed. To see this, cut the direction at a fixed small fraction of the smallest circle radius. On the inner piece the velocity vanishes near the readings. Against a test kernel at any such reading use $s^{3/4}$ at the source from Y4 and the pressure size $O(s)$, or even just bounded pressure. The remaining costs are polynomial in the inverse separation and the input angular bandwidth. The largest velocity has size $O(\delta^{-1}(1+|\log\delta|)^C)$, with rapid decay on $s>\delta$. The decay is retained on shifted charts since $\chi(s)\le C s$ in the collar and $e^{C M s}$ is absorbed by the large-argument decay of V. The same proof covers the unshifted buried input, by the kernel estimates for opposite faces of the chamber, which use $\chi_2=0$. This gives at least (Y.31) by integration. The remote tuning terms obey the same estimate. On the outer piece use the first observation with the exponentially small tail in all requisite shifted norms. When $R^{-1}\lesssim N$ this tail is still smaller than all needed inverse powers for $D_0$ sufficiently large. This reasoning uses the kernel for the actual chamber and exterior; the line error is not inferred from the size of the seam coefficients.

3. We retain the true angular tail estimates at the seam. In each finite M3 iteration the initial angular truncation is made as in U10; then the central terms are of finite angular bandwidth at each step. The new line corrections may be infinite in angular frequency. To estimate the seam tails at the current index $N$, replace those corrections for this estimate only by their truncations at $\lfloor\sqrt N\rfloor$ when the radii are fixed. At an insertion one must allow for the new small radius, so take
$$
                        N_{\rm in}=\lceil R^{-4}\rceil             \tag{Y.32}
$$
at such an insertion, and still truncate at $\lfloor\sqrt N\rfloor$. All upper polynomial bounds above remain valid with $R^{-1}\le N_{\rm in}$. Indeed the real tail for the line profiles at the new radius is bounded in every fixed required norm by a polynomial in $1/R$ times $C\exp[-c(R\sqrt N)^{1/3}]$ times their summed amplitude norms, using the minimum of $c\sqrt{R/s}+d_{\min}|l|s$ in Y8. For $N\ge N_{\rm in}$ this beats the required $\exp[-c'(\log N)^2]$. The amplitudes are bounded by fixed powers in the initial index during the iterations, by the small update estimates below. With the same truncation for line **directions** and polynomially bounded basis directions the estimate also holds for the differentiated seam data. Apply the real K4 analytic estimates to transfer these small errors to the responses. After this auxiliary truncation use U8 and F6 on the current finite-band chart; the largest input bandwidth is at most the larger of $\lfloor\sqrt N\rfloor$ and the preceding $M$. The true output at modes beyond $N$ is thus bounded by $C\exp[-c(\log N)^2]$ in every fixed required seam-data norm. The differentiated version follows on the finite-band chart by a Cauchy estimate in a small perturbation parameter, with only polynomial losses from the working norms. This argument applies to the individual free data, the true differentiated seam outputs from the line directions and the modified basis direction. It does not truncate the line equations. On the fixed negative side outside the finite-band core use U8 unchanged.

For clarity, (Y.32) is the starting index for all applications involving initial insertion. The preliminary polynomial bounds in item 1 only used $1/R\lesssim N_{\rm in}$. At the **start** of a finite iteration, all smooth central and line components from previous stages can be truncated at $\lfloor\sqrt{N_{\rm in}}\rfloor$ as part of the moving graph, as in U10. Use the same signed truncation near the seam on the negative wall by the cutoff prescription there. Truncate over the full positive rotational reference. In real and shifted fixed smooth norms this costs arbitrarily high inverse powers by the available derivative bounds and angular Fourier summation. Angular projection commutes with the parameter shift using $\chi(s)$; for radial derivatives in the shifted chart take derivatives of those shifted functions. On the positive arm the complex norms of V3 and Y9 see an error tending to zero by absolute convergence, which suffices. The smooth starting solution is fixed as the starting index tends to infinity in each such application.

## Y16. The finite-grade update

We give the order of operations at the current true geometry for (Y.30). First use the linear line right inverse to cancel the exact current unprojected line discrepancy. To do so project its negative by (Y.8) in the corresponding current frames and solve the projected derivative equations. At each line the projections are invertible, so this is cancellation of the **full** discrepancy to first order. Call the resulting control $H_0$. Also take the modified basis direction $H_1$ of Y14, including its basis velocity, annihilating all line outputs to first order. Use the true derivatives $D\mathcal F_n H_i$ at this geometry. The control $H_0$ and its derivatives in the working estimates have bounds of a fixed power of $N$ times $E_*$. Those for $H_1$ have the same bounds without $E_*$. The scalar in (Y.28) for $H_1$ stays away from zero.

Now use exactly the central moment and jet principal solve of M3, with the following substitutions.

* Subtract $D\mathcal F_n H_0$ on all right sides. Use the degree-two scalar of $D\mathcal F_n H_1$ in place of the bare $-i c_Q$ in W2. As usual truncate the current input data and these additional response functions at $N$. The W2 elimination works because its only compatibility is the integral in (Y.28), whose denominator is nonzero by Y14. The truncated denominator retains that property by Y15 and the regularity at the simple endpoint zeros as in W2. More explicitly the small change in $c$ controls $\det(c,c')/\sin\theta$ through its first derivatives. Factoring $\sin\theta$ leaves the fixed integrable weight $|\sin\theta|^{-2/3}$. The same angular strip estimates of W2 apply to the modified right sides with polynomial prefactors. This yields the scalar $\mu$.
* Subtract the known effect of $\mu H_1$ on **all** further rows. The remaining central directions have zero basis velocity. Use H5, J and L with these right sides, including the differentiated low individual data when they are needed. In particular the homogeneous freedoms used later in the triangular solve do not require a second independent basis direction. In the first equation it is exactly $H_0+\mu H_1$ that is used, so those contributions must not be repeated in the central formulas. All remaining coefficient products and errors from (L.1) are handled exactly as in M3. The other scalar matrices are unchanged.
* Truncate **only** the solved central amplitudes at $M$, implement them at $\delta=N^{-D_0}$, and add $H_0+\mu H_1$ with the corresponding basis change. Compute the actual retuned chamber and exterior fields for the summed update. In the linear comparison the complete line changes from these last two directions exactly cancel the old line residual. Only the central contribution (Y.31) remains at first order. No separate solve on the old physical fields is substituted for the evaluation at the updated geometry.

In estimating the errors first bound the angular amplitudes, $\mu$ and the line directions in the stated costs by fixed powers of $N$ times $E_*$. These exponents **before** radial implementation are independent of $D_0$. In particular the line inverse sees the original residual and the basis direction, not a central motion with large $C^1$ norm. Choose $D_0$ for M3, (Y.31) and the analogous low-frequency error to cost in total $C N^{-4} E_*$. Use item 3 of Y15 for the new terms in the truncations. At the next narrower angular width the total changes in the working norms have bounds $C N^L E_*$ for a fixed finite $L$ after the choice of $D_0$, so the nonlinear remainder is bounded by $C N^{2L}E_*^2$ after enlarging $L$. This gives the same recurrence as M3,
$$
               E_{\rm new}\le C\big(e^{-c(\log N)^2}
                              +N^{-4}E_*+N^{2L}E_*^2\big),\qquad
               N'=\lceil N(\log N)^4\rceil .                       \tag{Y.33}
$$
The dependence of the open operator margins and costs on the initial inverse radius or on an initial polynomial high graph bound has been absorbed in the fixed powers as in M3. The required order of differentiated data can be chosen before the exponents; the polynomial inverse estimates for a given norm do not require a bound at orders depending on the exponent. The line analysis only used a fixed finite extra number of derivatives on the shifted and real charts and the fixed $p$ in Y14.

Starting with superpolynomial errors, choose the initial induction exponent and threshold in (Y.33) for all required fixed tolerances as in M3. The changes stay within the required neighborhoods. The estimates give summable corrections in every fixed real graph norm, and in the fixed shifted graph norms with a remaining positive width, by allowing the indicated decreases. For any further fixed norm the degree of its costs may be larger, but the one-step improvement of an arbitrarily high inverse-power bound in (Y.33) gives faster than all powers convergence along the iteration. The real high-derivative bounds for profiles follow from V and Y8; the shifted higher ones follow using $d-d'$ and the same absorption for V. The complex positive graph sums of Y9 are controlled by fixed polynomial costs times the amplitude norms, so the total changes can be made arbitrarily small there too. For the complex norms of V use V3, weakened on the new line functions only to Y9. Thus we recover the exact finite seam rows and all current readings together. For any prescribed fixed working norms the final change tends to zero faster than all inverse powers in the starting index on a family of such starts. For the complex domains, convergence to zero of the initial truncation error is enough and is the only rate claimed for that truncation.



## Y17. Raising the grade while keeping the observations

Fix the current finite list. Take the initial retained even grade $n\ge12$ sufficiently large that $n-5$ exceeds the fixed low shifted and real graph orders needed to preserve all the line estimates, the scalar margins, the previously requested finite pressure and geometry tolerances, and the usual low data of N. The required fixed orders for the line estimates are independent of the number of circles; their **bounds** may depend on the finite list. In each step from a lower exact grade to $m$ use N2–N5. We specify the uniform estimates and substitutions, because restoring readings only after altering all the jets would not prove the result.

In the notation of (N.1) add the two outputs
$$
                \mathcal L(\mathfrak b+P_\epsilon(V)),\qquad
                \mathcal L(\mathfrak b)
$$
to $\mathcal G_\epsilon,\mathcal G_0$ respectively. The lower equations at $B_0$ already include the readings. Thus (N.2) still holds with the same new high pulse $V_0$. The line outputs at the two arguments differ by $O(\epsilon^{1/3})$ through the fixed $p$ angular derivatives in the shifted norms, for the finite-band pulses used in N4. Their variations in the background and pulse directions in that iteration differ by $O(\epsilon^{1/6})$ times the working bounds. To check this, the real and shifted form changes from the pulse at $z=1$ in (N.4) are small in $C^1$, with bound $C\epsilon^{m-7}(1+|\log\epsilon|)^C$ using a fixed high angular input norm. In fact the total bandwidth of the pulse list is at most $\epsilon^{-\sigma_1}$ times fixed log powers with $\sigma_1<1/4$, as in V3 (we write $\sigma_1$ for the exponent $\sigma$ of N4). Hence $e^{C|l|s}$ on the shifted positive chart costs only a fixed fraction of the large-argument damping. The negative chart uses the unshifted scalar. The two real wall formulas inside the reparametrized charts were specified in Y2. Near each fixed reading all fixed derivatives of the pulse are rapidly small. The uniform shifted energy inverses and localized regularity at these readings give the comparison directly. Differentiating the inverse identity gives the same estimate for the first variations in the indicated working norms. For background and pulse directions with polynomially increasing norms use these bounds times those norms. In particular a second derivative bound independent of inverse powers of $\epsilon$ in the separated variables follows as well. The comparison requires the shifted derivatives near each reading and low shifted form norms, not large global high radial norms of the new pulse. For the seam components the original N3 estimates on the real working ball apply unchanged.

In N4 use $E_*$ including the true line residual of the first enlarged map. Compute $H_0,H_1$ of Y16 at the **background**, using that residual. For the seam part subtract the appropriate terms from
$$
      D\mathcal F_m(\mathfrak b)H_i+
                         [D\mathcal B_m(\mathfrak b)H_i]V .
$$
The second term affects only high rows by N2. Its true differentiated value is known using the individual low responses to $H_i$ and the current pulse list. Estimate the truncations as in Y15 and N4. At degree two solve for $\mu$ using the same modified scalar, which is unaffected by this second term. For the remaining background and pulse directions use (N.7) in the original order, without a second basis velocity. Thus all the additional terms just displayed occur once and the substitutions in (L.1) are still made only after differentiation. In the line part the principal update cancels the full residual, up to the small central term (Y.31) and the comparison error just estimated.

For the background truncation and the initial list $V_0$ use N4 with Y15. At fixed $m$ the current smooth solution is fixed as the starting index grows. All shifted sums are finite through each fixed order on a reserved width, so the initial truncations have the requisite arbitrary inverse-power bounds. In particular the initial line error is bounded by those errors plus $C\epsilon^{1/3}$. All extra line costs at each subsequent update are polynomial in $N$ in the separated variables with exponents independent of $A,\sigma_1$ in N4. The background and pulse field tail arguments for the real seam data still use the polynomial prefactors in $\epsilon^{-1}$ of N3. In applying item 3 of Y15 to those estimates the fixed-radius line tails beat the same powers. Hence (N.8) holds for the enlarged residual:
$$
    E_{\rm new}\le C\left[e^{-c(\log N)^2}
             +N^{-4}E_*+N^{2L}E_*^2+\epsilon^{1/6}N^{L'}E_*\right] .
$$
Choose the small $\sigma_1$ and then large $A$ as there. The finite iteration reaches its stopping index with superpolynomially small true errors. The summed physical graph then has the required low-norm closeness, also in the shifted charts: the high pulse has cost $O(\epsilon(1+|\log\epsilon|)^C)$ in $C^{m-7}$ by the estimates above, with enough fixed angular input derivatives. Its complex cost in Y9 tends to zero by V3. All fixed higher graph bounds are polynomial in the stopping index. New line components in the graph remain admissible in the auxiliary tail estimates, so full trigonometric bandwidth of those components is not required to start the final iteration. Apply Y15–Y16 on the full graph with $n$ there replaced by $m$, and retain the low margins as in N5. This gives exact enlarged rows at the new grade, including the original unprojected readings on every one of the fixed circles.

The changes in $C^{m-7}$, also on the reserved shifted charts at the corresponding reduced widths, in the frame and in the low individual angular norms of N5 can be taken arbitrarily small. The same holds in the complex positive convergence norm of Y9. The controls do not move the first six signed jets. Repeat over all further grades. Use the tolerance allocations of N5 for the previous pivots and for the two conditions of Y14. Choose summable additional tolerances for the shifted low graphs, increasing the order of controlled derivatives with $m-7$, and for the complex norms. Give consecutive grades positive summable width decrements leaving any preassigned smaller width, splitting each decrement between the finite and final iterations and their preliminary truncations. All constants for a grade can depend on its budget. This gives an actual smooth limit with all seam orders and the exact finite list of readings. On the remaining shifted charts the graph bounds hold at each fixed order, since the late changes are summable there. For the positive component series retain the sum of the absolute angular complex bounds. In particular a new angular truncation later is legitimate. The endpoint graph can be taken arbitrarily close in each previously selected finite norm to the starting lower-grade graph, and the two strict conditions of Y14 remain valid.

## Y18. Inserting arbitrarily many circles

At the fixed starting member take $d_{\max}$ sufficiently small for the form estimates and Y7, choosing the initial seam collar small as well. Keep a positive $d_{\min}<d_{\max}$ and allocate positive summable width losses with total strictly smaller than the difference. All shifted graph bounds for summing changes may use the supremum through each indicated width, including the intermediate values of the shift and all smaller values of $d$. This convention makes summation at a narrower width immediate. The estimates for V and (Y.19) apply directly with this supremum. In bounding a real direction by the inverse it is still only the output norm at the current full width that is used. Retain the original low-form neighborhood throughout by summable smallness. The widths can be fixed this way independently of the number of readings: only the bounded graph orders for the form inverse and the geometric smallness of the shear enter this initial choice. Every new insertion starts below the preceding reserved width with a strictly positive margin.

At one step the previous all-order solution is fixed. Choose $n$ as in Y17, increasing it also for any desired finite accuracy at this step. Use (Y.6) at a new $R\to0$, with the reserved margin just described. Every seam row and all the old readings are already zero. Obtain the two strict conditions by Y14 and perform the initial angular truncations at (Y.32). The superpolynomial bounds at the new reading and all other required starting errors persist: the untruncated initial graph is fixed in this limit, angular truncation on a reduced width is superpolynomial in the required finite real and shifted norms, and all the additional physical and extraction costs in these norms are polynomial in $1/R$. Hence Y16 applies through $n$ with arbitrarily small changes, smaller in the fixed smooth norms than the inverse powers required to keep the operator margins. The changes in the analytic convergence norms tend to zero as well. Now fix this finite $R$ and use Y17 to all further grades, with changes as small as needed in the specified norms. The enlarged list holds exactly on an actual finite pair, and it can thus be inserted below any prescribed positive radius.

Repeat this step, keeping $R_{j+1}<R_j^2/2$ and using any extra required upper bounds. Allocate summable real smooth tolerances through increasing orders, including all initial low conditions for U, the displaced nonrotation witness in V, and the fixed low norms of the real and shifted graphs required for further inversions. Each step can retain every previously chosen strict neighborhood by a further summable allocation. The frame costs and retuning costs are summably small by the actual inverse estimates. The sum of all complex changes converges in the norm of Y9. The limit is one legal finite pair: the signed graph, including the zero-jet extensions of the new positive profiles, joins smoothly, and the positive open arm is analytic with (NC1) by Y9. The argument of V4 still excludes a rotational patch. There is no new chamber or degeneration of clearance in this **inner sequence** starting at one fixed member of U. The physical fields and the modes converge in energy after the smooth changes of charts by the same inverses. The complete doublet is retained. All seam identities persist by E, and (Y.1) holds on each fixed curve by smooth open-face estimates and the continuous parameterization, since every later endpoint already satisfies it. All observations concern the same limiting basis. This proves the reading assertion.

For the sequence of U begin with an arbitrarily small tolerance margin in U9–U10 for each required finite order. The new construction can preserve it by Y17–Y18 and the continuity observation of U9 at the all-order endpoints. For the original volume, collar, gap, support and normalization limits use the same arbitrarily small finite perturbations as in U10. In particular one can leave (U.13) intact as a limit after these changes. U11 then applies verbatim to the resulting sequence. This proves Theorem Y.

The radii obtained here can be forced to have a convergent Blaschke sum, with $R_1<1/2$. At each fixed angle the physical positive coordinate on the $j$th curve is $s_j=R_j+o(R_j)$ in scaled units. Even for a bounded holomorphic scalar in the right half-plane these zeros with all smooth real jets zero at the endpoint would not imply identical vanishing. For instance
$$
                   e^{-1/\sqrt s}
                     \prod_{j=1}^{\infty}\frac{s-s_j}{s+s_j}
$$
is bounded there, is not identically zero, and has these properties. The product converges on compact subsets away from zero by $\sum s_j<\infty$, and the exponential gives flatness with all derivatives on the positive ray by Cauchy's estimate at relative radius $1/2$. This scalar is not claimed to be a physical pressure. Nor have we inferred from (NC1) any right-half-plane continuation of the pressure itself. The geometric insertion argument needs very small next radii depending on existing margins and prior high derivatives. It provides no divergent-density selection and no exact whole-face identity. A zero of the Robin loss does not follow.


# Extra sector weights for the added circle profiles

## Y19. Bounds for the new analytic summands

For each of the added positive circle controls (Y.19), on the reference disk of (NC1) one can strengthen Y9 to include any **fixed** positive inverse power $|u|^{-A}$ and any fixed number $J$ of angular derivatives in the sum of the angular suprema. In particular use $A=4$ and $0\le J\le3$. This statement concerns the circle controls, which are flat, not the low Taylor polynomials of the original graph. It applies also after taking any angular truncations of these individual controls.

Here are details addressing the order of supremum and sum. In the proof of Y9 reserve fractions of the angular damping and of the two radial exponential factors. On the small reference disk, the $l$th summand in (Y.19), including the weight, has absolute value bounded by
$$
 C R^{-B}\sum_j |a_{j,l}|\,
   |u|^{-A}(1+|l|)^{J+4}
       e^{-c |l| |u|^2}
       e^{-c_\tau(\sqrt{|u|/R}+\sqrt{R/|u|})}.
$$
The profile polynomials, denominator $s/R$ and factors in (Y.20) have been absorbed by reducing $c_\tau$ and increasing $B$. For the latest insertion, $B$ is fixed independently of the new $R$, with constants allowed to depend on older radii. At a fixed finite list all constants are finite. The angular estimate holds on $|\Im\theta|\le c'\Re u$ as well, for a sufficiently small common $c'>0$ by the reserved positive lower bound of $d$. Indeed $\Re s\ge\Re u/2$ and the logarithm of the reference radius correction is exponentially flat, so after reserving half of the damping one still has $e^{-c |l|\Re u}\le e^{-c D |l| |u|^2}$. Use
$$
   (1+|l|)^{J+4} e^{-c |l| |u|^2}
                      \le C_J (1+|l|)^{-2}|u|^{-2(J+6)}
$$
on the small disk. The remaining radial supremum costs at most $C_{\tau,A,J} R^{-A-2(J+6)}$. Thus even the sum of the weighted suprema has polynomial cost. By Cauchy's estimate on a slightly smaller disk, any fixed number of ordinary $u$ derivatives can also be included, charging two additional inverse powers for each one.

Use this stronger norm in the allocations for the circle terms of Y15–Y18. Its cost exponents before the starting index is selected are fixed. The initial angular truncations converge in the norm by absolute convergence, and each newly inserted circle costs only the additional polynomial above, absorbed by choosing the starting thresholds and the smallness allocations accordingly. Subsequent grade corrections at the fixed list have finite such costs and may be required summably small as well. In particular the sum of the new terms in that norm can be made arbitrarily small. If needed the estimate holds also for evaluating this sum at the inverse positive parameter on a slightly smaller disk. Indeed that parameter differs from the identity by an exponentially flat term from V1; its required derivatives there are bounded by Y9 and Cauchy estimates on disks at scale $|u|^2$. The statement refers to the composed summands and does not split any nonlinear physical pressure into a sum of independent responses.




# A finite pressure slab inside a large sound-soft sphere

## SP1. Statement

Take the original unit wave number and coefficient-one incident plane $p(X)=e^{i d\cdot X}$, $d=e_z$. Let $U_R$ be the true total for the sound-soft sphere of radius $R$ centered at the origin. The letter $R$ in this chapter always denotes a **large physical radius**. The statement is local near a cap, and is used in CI for approximating satellite caps. No angular order is used as a separate incident wave.

Fix **any** $D\ge1$ and $P\ge1$. Let $\mathcal A$ be a nonempty open subset of the sphere of directions, with closure contained in
$$
                   -1/(2D)<d\cdot\omega<-1/(4D) .              \tag{SP1}
$$
For example take a small region with $\omega_x<-1/2$ and $\omega_y>1/3$, away from both the attachment and the axis of a negative satellite. For every sufficiently large $R$ there exists $\omega_R\in\mathcal A$ such that the actual total admits a Helmholtz continuation inward and
$$
  |U_R((R+s)\omega)|\ge c_D |s|
       \qquad(-D\le s\le0,\quad |\omega-\omega_R|\le P/R),       \tag{SP2}
$$
with $c_D>0$ independent of $R$. A translation of the sphere along the $x$ axis has exactly the translated field because the prescribed incoming plane is unchanged.

The point is that $D$ need not be small compared with the wavelength. The proof uses the exact outgoing radial factors, approximation of their action on the specified incident trace, and then a choice of patch on which the approximation is strong in physical coordinates.

## SP2. Exact normal transfer

Use the orthogonal decomposition by spherical harmonics on the **unit** sphere. Write $P_n$ for the projection at degree $n$, so the eigenvalue of $-\Delta_{S^2}$ is $L_n=n(n+1)$. For the scaled operator $A_R=-R^{-2}\Delta_{S^2}$ use the spectral numbers $a_n=L_n/R^2$. Put
$$
                  t(\omega)=d\cdot\omega,\qquad p_R=e^{iR t}.
$$
All $L^2$ norms on angular functions in this chapter use unit sphere measure.

On the $n$th degree the outgoing radial solution is proportional to $y_n(r)/r$ with
$$
 y_n''+(1-L_n/r^2)y_n=0,\qquad
 y_n=e^{ir}\sum_{m=0}^n c_m r^{-m},\quad
 c_0=1,\quad c_{m+1}=\frac{m(m+1)-L_n}{2i(m+1)}c_m .
$$
The recursion follows by substitution and terminates. The conjugate is the independent incoming solution, since $\Im(\bar y_n y_n')=1$ by the ODE and the limiting value at infinity. Thus there are no real positive zeros. For $S_n=|y_n|^2$ one has
$$
    S_n=\sum_{m=0}^n A_{nm}r^{-2m},\qquad
    A_{n0}=1,\qquad
    A_{nm}=\frac{2m-1}{2m}\big(L_n-(m-1)m\big)A_{n,m-1}.
$$
Indeed the odd powers cancel by the phases in the recursion, and the equation
$$
            S_n'''+4(1-L_n/r^2)S_n'+4L_n r^{-3}S_n=0
$$
gives the displayed coefficients. All are positive. The normal multiplier of an outgoing solution on the sphere, in the direction of increasing radius, is therefore
$$
 \begin{split}
 m_R(n)&=y_n'(R)/y_n(R)-1/R\\
       &=-\frac1R\left(1+\frac{\sum_m m A_{nm}R^{-2m}}
                                          {S_n(R)}\right)
                   +\frac{i}{S_n(R)}.                           \tag{SP3}
 \end{split}
$$
In particular $|m_R(n)|\le1+(n+1)/R$. For any fixed $0<\delta<1$, uniformly where $a_n\le1-\delta$,
$$
                  m_R(n)=i\sqrt{1-a_n}+o(1).                    \tag{SP4}
$$
For each fixed $m$, $A_{nm}R^{-2m}$ differs from $\binom{2m}{m}4^{-m}a_n^m$ by $o(1)$ uniformly in this range, setting an absent term to zero. This follows from the finite product, also when $n<m$ since $n$ is then bounded. The terms and their first moments in $m$ are dominated by the corresponding geometric bounds $(1-\delta)^m$ and $m(1-\delta)^m$. The series in the limit equals $(1-a_n)^{-1/2}$, proving (SP4).

Write $M_R$ for the angular multiplier $m_R(n)$. The true exterior Dirichlet trace of the scattered wave is $-p_R$. Projection of the actual equation in the exterior and the outgoing condition select precisely the factors in (SP3), so the physical conormal is
$$
                      q_R=i t p_R-M_Rp_R .                     \tag{SP5}
$$
For displacements $|s|\le D+4$ let $B_R(s,n)$ solve
$$
 B''+\frac{2}{R+s}B'+\left(1-\frac{L_n}{(R+s)^2}\right)B=0,
                      \quad B(0)=0,\quad B'(0)=1.
$$
For every fixed $K$, uniformly on $n\le K R$ and the indicated interval,
$$
 B_R(s,n)=B(s,a_n)+o(1),\qquad
          B(s,a)=\sum_{m=0}^\infty
                       \frac{(a-1)^m s^{2m+1}}{(2m+1)!}.        \tag{SP6}
$$
Indeed the first-order systems differ from those with $B''=(a_n-1)B$ by $O_{K,D}(1/R)$, so their integral equations and the exponential bound for a linear system give the assertion. For arbitrary $n$ the solution and its derivative have bound $C_D\exp(C_D n/R)$, using the pair $((1+n/R)B,B')$ whose matrix norm is $O(1+n/R)$.

There is an exact Helmholtz continuation, given on the annulus by
$$
               U_R((R+s)\omega)=
                       \sum_{n=0}^\infty B_R(s,n) P_n q_R .       \tag{SP7}
$$
Indeed for $n\ge K R$ with $K$ a sufficiently large constant,
$$
      \|P_n p_R\|_2+\|P_n(t p_R)\|_2
                        \le C\sum_{m\ge n-1} R^m/m! .
$$
Every polynomial of degree below $n$ on the sphere projects to zero there. The bound follows by the actual exponential series, and this tail beats any polynomial in $n$ times the stated growth of the radial functions, for large $R$. For fixed $R$ the decay as $n\to\infty$ is factorial up to exponential and polynomial factors. Differentiating radially by the ODE and using arbitrary spherical Sobolev powers proves smooth convergence on the annulus. Equality for $s\ge0$ follows by the two true Cauchy data. Analyticity of the Helmholtz solution gives the asserted continuation.

## SP3. Approximation for the actual incident trace

For $a(\omega)=1-t^2$ and any fixed polynomial $P$ we have
$$
       \|P(A_R)(h p_R)-P(a) h p_R\|_2\longrightarrow0,
                        \qquad h=1,\ t.                         \tag{SP8}
$$
Indeed conjugation of $A_R$ by $p_R$ gives multiplication by $|\nabla_{S^2}t|^2=a$ plus a first-order operator with coefficients $O(1/R)$ in every fixed smooth norm and $-R^{-2}\Delta_{S^2}$. The estimate follows by the finite product rule.

Fix $K>10$. For every continuous $P$ on $[0,(K+1)^2]$, (SP8) holds if the spectral multiplier is set to zero on degrees $n>K R$. Use uniform polynomial approximation and the tail bounds of SP2 for each polynomial. On compact families of continuous functions the convergence is uniform by a finite net. In particular the $L^2$ norm of the projection of $p_R$ onto $a_n\ge1-\delta$ is small in the limit as $\delta\downarrow0$. For this take a continuous cutoff equal to one for $a\ge1-\delta$, zero for $a\le1-2\delta$, with values between zero and one. Its limiting norm is bounded by the square root of the area where $|t|\le\sqrt{2\delta}$. The part above $K R$ is already negligible.

Apply this continuous multiplier assertion to $B(s,a)$ and $i\sqrt{(1-a)_+} B(s,a)$, with $s$ in the compact interval of SP2. Use (SP4) and (SP6) first on $a_n<1-\delta$ for the $M_Rp_R$ term and then the small norm just proved on the exceptional region, since the products are uniformly bounded through $K R$. For the other term of (SP5) use (SP6) directly. The high tail obeys the estimate of SP2. We obtain
$$
 \sup_{|s|\le D+4}
       \left\|U_R((R+s)\,\cdot)
                -i(t-|t|)B(s,1-t^2)\,p_R\right\|_2=o(1).         \tag{SP9}
$$
The main term on the illuminated set $t<0$ equals $2i\sin(ts)p_R$.

## SP4. A patch in physical units

Use as possible centers a smaller open region of positive area with closure inside $\mathcal A$. Integrate the squared error of (SP9) over the physical portions
$$
         |s|\le D+3,\qquad |\omega-\omega_0|\le(P+10)/R .
$$
Their average over the possible centers $\omega_0$ tends to zero. Indeed $(R+s)^2=O(R^2)$ in the volume element and each direction is used for centers in a set of measure $O_P(R^{-2})$, so (SP9) and Fubini apply. Choose a center $\omega_R$ achieving an error tending to zero.

Compare on this portion with the exact Helmholtz solution
$$
 V_R(X)=e^{id\cdot X}
      -e^{iR t_R}\exp(i(d-2 t_R\omega_R)\cdot(X-R\omega_R)),
                   \qquad t_R=d\cdot\omega_R .
$$
This is an estimate by a tangent-plane expression. Both wave vectors have unit length. At $X=(R+s)\omega$ the second exponent including the prefactor, after removing the factor $i$, is
$$
             Rt+st-2t_R\big((R+s)\omega_R\cdot\omega-R\big)
                              =Rt-st+O_{D,P}(R^{-1}),
$$
also with the first derivative of the error in $s$. This follows by $|\omega-\omega_R|=O_P(R^{-1})$. Thus $V_R=2i\sin(ts)p_R+O_{D,P}(R^{-1})$ with this derivative. The chosen portion has bounded volume, so the local $L^2$ norm of $U_R-V_R$ tends to zero. This difference solves the homogeneous Helmholtz equation on both sides of the sphere and across it. The harmonic lift times an extra exponential and the interior ball estimates give uniform convergence of its first derivatives to zero for $|s|\le D$, $|\omega-\omega_R|\le P/R$. Each point of this smaller portion has a unit ball inside the larger one for large $R$.

Since $U_R$ and the main term both vanish on the sphere,
$$
           |U_R((R+s)\omega)-2i\sin(ts)p_R(\omega)|
                                  \le o(1)|s|.
$$
By (SP1) and the strict margin on the centers, $|2\sin(ts)|\ge c |s|/D$, proving (SP2). The entire calculation of (SP8)–(SP9) used the specified unit plane. The tangent-plane expression was used only after the actual outgoing solution and its inward transfer were fixed.


# A stable cap that forces arbitrarily high chamber index

## CI1. Result

Use the one-room mirror model with $Q$ in $x<0$ and no hidden common fluid. We state a local condition on the actual envelope and its true exterior solution $Z$ for $e^{iz_{\rm phys}}$. It involves no chosen chamber modes or conormals.

**Theorem CI.** Fix any positive integer $m$. Choose a sufficiently large but finite physical radius $R$ as below and use a negative satellite center $C=(-L,0,0)$ with $L>3R$. There is a cap on the sphere $|X-C|=R$, away from its axial poles, with the following property. For envelopes sufficiently close to the sphere on the cap in the analytic graph norm of CI2 and with $Z$ sufficiently close on its outer collar in the real norm of CI2, **any matching completion has at least $m$ chamber Dirichlet eigenvalues strictly below one**, counted with multiplicity. The closeness requirements can depend on $m$ and $R$, but are uniform in the buried completion and the axial translation of the satellite. The portion of the envelope at the cap is the exposed interface $\Sigma$. The local cap conditions include the absence of other envelope sheets in the stated box.

In particular $m=2$ excludes every completion in which $\lambda_2(Q)=1$, including the complete doublet $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$. The mechanism is continuation of the physical pure wave through the cap, forcing a whole nonzero slab into the chamber. The local continuation does not involve a bound on the size of the room modes. A version for a fixed smaller sphere and a sufficiently thin layer appears in CI5.

## CI2. An analytic patch with a radius independent of the scaled frequency

Here is the topology used on the caps. In coordinates $Y=(X-C)/R$ use the outward unit normal of the selected spherical center direction as the last coordinate direction and an orthonormal frame on its tangent plane for $y=(Y_1,Y_2)$. A cap is given by the graph
$$
          Y_3=P(y),\qquad P_0(y)=\sqrt{1-y_1^2-y_2^2}.
$$
Fix for example $a=1/100$ and suppose $P$ is holomorphic close to $P_0$ in supremum on $|y_i|<4a$. Assume the real box $|y_i|<2a$, $|Y_3-P(y)|<2a$ has no other envelope sheet and its upper side is fluid. Compare solutions on the upper side in $L^2$ after the flattening $Y_3=P(y)+t$, with $|y_i|<2a,\ 0<t<2a$. The ideal solution is the outgoing sphere total of SP evaluated on the corresponding side of $P_0$. The graph and comparison conditions will be used on open pieces of larger real analytic patches.

We justify a uniform radius assertion. For any fixed $R$, as the analytic graph and real solution data converge to the indicated ones, the exterior fields extend across their graphs and converge with first derivatives to the continuation of the limiting field on a common smaller central box, including a distance $cR$ into the solid in **physical** coordinates. Here $c>0$ is independent of $R$. The extension and convergence constants and the accuracy required can depend on $R$.

In scaled coordinates a field $Z$ solves $(\Delta+R^2)Z=0$ and vanishes on the graph. Its product with $e^{R\tau}$ in one additional variable is harmonic, at the cost of a possibly large but finite norm for this fixed $R$. Flatten the graph by $t=Y_3-P(y)$ and use $z=(y,\tau)$ as tangential variables. The new divergence matrix $A$ is real uniformly elliptic and independent of $t$. It and the coefficients after solving for the second $t$ derivative are analytic with uniform derivative bounds $C_0 C_1^k k!$ on smaller boxes. This follows directly by the graph change, the positive normal coefficient and the graph norm. It holds for an entire small fixed analytic neighborhood of $P_0$, independently of $R$.

Here are details of the local analytic estimate. Use nested half boxes $D_s$ with a common bottom $t=0$ and all side lengths proportional to $s$, for $1/4\le s\le 1$, inside this smaller region. Write $V$ for the flattened harmonic lift and $M$ for its $L^2$ norm on the largest box. For a tangential derivative indexed by $\alpha$, $k=|\alpha|$, set $G_k(s)=\max_{|\alpha|=k}\|\nabla\partial_z^\alpha V\|_{L^2(D_s)}$. For $s<s'<1$ a cutoff energy estimate gives
$$
 G_k(s)\le C\left[
   (s'-s)^{-1}\max_{|\alpha|=k}\|\partial_z^\alpha V\|_{L^2(D_{s'})}
      +\sum_{j=1}^k\binom{k}{j} C_0 C_1^j j!\, G_{k-j}(s')\right].
                                                                    \tag{CI1}
$$
Indeed the tangential derivatives have zero boundary values, and differentiation puts the commutators with $A$ in divergence form on the right. Testing against the differentiated lift times a squared cutoff and using ellipticity yields (CI1). Smoothness here follows from the ordinary real smooth Dirichlet boundary regularity on the open patch. For $k=0$ the sum is empty and $s'=1$ is allowed. It follows by induction that
$$
                G_k(s)\le M H^{k+1} k!/(1-s)^{k+1}.
$$
For $k\ge1$ take $s'=s+(1-s)/(k+1)$ in (CI1), and bound the first norm by $G_{k-1}(s')$. The ratios to the proposed bound are at most $C/H$ for the first term and $C\sum_{j\ge1}(C_1/H)^j$ for the others, using $(1+1/k)^k\le e$. Choose $H$ large.

On $D_{1/2}$ the equation expresses $\partial_t^2 V$ by derivatives of total order at most two having at most one $t$ derivative. Induction on $j$ gives
$$
     \|\partial_t^j\partial_z^\alpha V\|_2
                    \le M H_1^{k+j+1} B^j (k+j)! .               \tag{CI2}
$$
The two initial orders follow from the previous bounds by enlarging $H_1$. In the induction use independence of $t$ in the coefficients. When $l$ tangential derivatives hit a coefficient the factorial ratio after Leibniz is bounded by $\binom{k}{l}l!(k+j-l)!/(k+j)!\le1$. The remaining ratio costs at most $C B^{-1}(C_1/H_1)^l$ because the normal order has dropped. Choose $H_1$ and then $B$ large. Sobolev embedding with a fixed finite number of extra derivatives gives uniform pointwise analytic bounds on a smaller box, up to $t=0$, of the form $M C_2^{k+j+1}(k+j)!$. The extra fixed factorial shifts have been absorbed in $C_2$.

Consequently the convergent Taylor series give a common analytic extension through a box about the central point whose scaled size is a positive constant depending only on the fixed cap chart bounds. Equality with the real field on the upper side follows from Taylor's theorem there, and the Helmholtz equation persists by identity after removing the extra dimension and the flattening. If $R$ is fixed and the real solution norms stay bounded then $M$ stays bounded. Normal family compactness on a smaller complex box and uniqueness from the real upper box show convergence of the continued fields with all fixed real derivatives under the comparison convergence. One can take a common physical scaled box after undoing the flattening because the graphs converge analytically. This proves the assertion, and shows why the radius, unlike the bounds, does not shrink with increasing $R$.

## CI3. The nonzero slab on every sufficiently close cap

Use SP with $D=24$, $P_{\rm size}=40(m+1)$ for the angular size parameter in (SP2), and $\mathcal A$ as in SP1 with $\omega_x<-1/2$ and $\omega_y>1/3$. We can choose a smaller such region with fixed angular margins also from the two axial poles. Take $R$ sufficiently large that SP holds and the physical patch $|\omega-\omega_R|\le P_{\rm size}/R$, $|s|\le D+1$ in
$$
                          X=C+(R+s)\omega
$$
is strictly inside the common continuation box of CI2, also with a small extra margin. This is possible because its physical dimensions are bounded in terms of $m$ while the box dimensions are proportional to $R$. Fix this $R$ for the rest of the argument.

For close caps their actual graph on this smaller patch has the radial form $s=\gamma(\omega)$ with $\|\gamma\|_{C^1}$ small, by real transversality. Denote the continued solution by $\widetilde Z$. By (SP2) and CI2, with sufficiently accurate comparisons,
$$
       |\widetilde Z(C+(R+\gamma(\omega)+s)\omega)|
                         \ge (c_D/2)|s|
       \qquad(-24\le s\le0,\ |\omega-\omega_R|\le P_{\rm size}/R).
                                                                    \tag{CI3}
$$
Indeed both the continued solution on its own shifted radius and the sphere total on the unshifted radius are zero at $s=0$. Their derivatives in $s$ converge uniformly on this patch, by CI2 and smoothness of the limiting continuation. For the limiting field (SP7) identifies the same continuation by analytic uniqueness. Integrate the derivative difference. These assertions hold in an open neighborhood in the two norms of CI2, by the sequential convergence just proved.

## CI4. Returning to the physical completion

Suppose now that there is a matching completion of such an envelope. The common exterior field on $E$ equals $Z$ by the true incident plane, the exterior zero traces, Rellich and exterior uniqueness. Along each radial line of (CI3), points just inside the interface are in $Q$. The continued function equals the actual $U_A$ there since the open face is interior to $G_A$ and the fields agree on its exterior side. Follow the radial line inward to the first exit from $Q$ or to the depth in (CI3), whichever is earlier. Until an exit the equality continues by analytic uniqueness on the connected piece of the open fluid traversed by that line. An exit cannot be the seam or a further exposed sheet, by the position and local box assumptions. Thus it would be on $I$, the actual complete Dirichlet wall of $A$. Its physical value is zero by continuity, contrary to (CI3). The reasoning follows the line only in the known fluid up to a proposed first contact. It assumes no continuation through an unknown buried wall and no global bound on the chamber energy.

Hence $Q$ contains the full open inward slab. For $R$ sufficiently large choose $m$ centers
$$
          C+(R-12)\omega_R+w_j,\qquad
           w_j\cdot\omega_R=0,\quad |w_j|\le9m,\quad
                 |w_j-w_l|\ge9\quad(j\ne l).
$$
For instance take successive multiples of nine along one tangent line. The closed balls of radius four about them lie in that open slab. To check it, their radial displacements from $R$ lie between $-16-O_m(1/R)$ and $-8+O_m(1/R)$ by the radial norm formula. Their directions differ from $\omega_R$ by at most $2(9m+4)/R$ for large $R$, and we may require $|\gamma|<1$. The balls are disjoint. The first Dirichlet radial mode on a three-dimensional ball of radius four has eigenvalue $\pi^2/16<1$ by the sine solution divided by radius. Its zero extensions on these disjoint supports span an $m$-dimensional trial space with Rayleigh quotient $\pi^2/16$. Min–max proves CI.

## CI5. A thin layer at any fixed radius

If only one short nonzero slab is needed, there is no lower bound on the satellite radius. Choose an open spherical patch away from the axis and attachment. For the isolated sphere there is always a point of that patch at which the complex conormal is nonzero. Otherwise the zero trace and zero conormal give a local zero by zero extension across the smooth patch and interior uniqueness, impossible by the unit plane at infinity. The exact sphere solution extends through the sphere on an annulus by the radial proof of SP2 with a sufficiently short interval. Thus some smaller open patch has (SP2) with some positive depth by the nonvanishing derivative and continuity. CI2 applies with the fixed radius and yields (CI3) with a possibly smaller depth and constant on a smaller patch. Consequently a completion in which a buried wall meets this slab cannot match, irrespective of chamber spectrum. This applies in particular to radius twelve. Unlike CI4 it requires a contact-depth hypothesis on the completion.


# The slab and index obstruction on members with full seam and circle readings

## CU1. Result and scope of the selection

Use Theorems U and Y, with the underlying V charts and the U changes to those charts. In particular all pressures and eigenfunctions are computed for the **same** actual geometry at a step. Work in physical model units at wave number one. Write $B$ for the satellite radius denoted $R$ in SP and CI, and $L$ for the distance of either satellite center to the origin. They correspond to $R_b$ and $R$ in U2. The small circular seam radius is still $b$. Reading radii in Y are unrelated to $B$.

**Theorem CU.** Fix any positive integer $m$. In U and Y one can select the two reference end radii equal to a sufficiently large **fixed finite** $B$, and make the choices below so that all the conclusions of U and Y hold and every final envelope has the following additional property:
$$
 \text{every matching one-room completion of this envelope has }
                              \lambda_m(Q)<1 .                 \tag{CU1}
$$
Here the negative outer face $\Sigma$ and the positive reflected face are held fixed, with the physical pressure of that envelope. The estimate is independent of the topology and clearance on a proposed replacement buried side within the one-room hypotheses. In particular, taking $m\ge2$, none of the actual constructed rooms can match, since their full spectrum has $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$. The same exclusion applies to every replacement having fewer than $m$ Dirichlet eigenvalues below one. There is no prescribed nonzero pressure mismatch and no angular marker of AR2 in this selection. We impose control of a remote analytic cap.

For the original $B=12$ one can instead select the common layer and the same type of analytic controls to exclude each constructed member by CI5. This last version uses the thin layer at a specified location and does not carry the arbitrary index assertion.

We use SP and CI directly. The remaining issues are admissibility of these choices in U, control of the actual exterior near the cap and uniform analytic control through the infinite circle construction. In particular smooth approximation alone on the cap would be insufficient. The statement concerns the specified selections, without a claim about all allowed choices in U or Y.

## CU2. Separation and the physical exterior before analytic approximation

First choose $B$ and the direction patch as in CI3, for $m$ replaced by $\max(m,2)$ if desired. The cap on the negative satellite with center $(-L,0,0)$ is on its far side. Take the direction with fixed margins from the axis, for example in a small open region of (SP1) around $\omega_x=-3/4$ and $\omega_y>1/2$. We may decrease the fixed constant $a$ of CI2 at the outset and use that smaller value in the choice of $B$. The rotational belt swept by the cap about the $x$ axis then stays a fixed fraction of $B$ away from the axis and from the pole of attachment of the tube. Use the reflected belt on the positive reference as well. Fix strict margins in both norms of CI2, available by CI3.

The changes from radius twelve in U2 use only fixed-size estimates before the choices of the central scales. Namely a larger ball houses the same strictly internal isolated reservoir of U3 and leaves room for the receiving patches, paths, separated windows and web of U4–U6. The two small receiving patches can be chosen near the pole toward the origin but away from the attachment as in U4 and disjoint from the cap. The post-construction gap proof for the limiting layer uses the thinness of that layer and the actual reservoir spectrum. The sphere of radius $B$ is a geometric part of the **outer** template, never the limiting Dirichlet reservoir. In particular no nonresonance assertion for the large ball is required. The initial scaling comparison of U2 uses the local two-component arc solution and the true exterior incident background. At each fixed $B$ that background still has $C\to1$, $D_z\to i$ at zero as $L\to\infty$, by the following estimate. These are the only far-end requirements for the central U2 pivots.

For either isolated ball the outgoing response to a boundary value of bounded $H^{1/2}$ norm has bounded conormal in $H^{-1/2}$ by (SP3) with fixed radius. Its boundary representation on the other ball and on bounded sets near the origin has $C^k$ norm $O_{B,k}(1/L)$ times the boundary norm, for each fixed $k$, by differentiation of the free outgoing kernel. Solve for the two outgoing terms with boundary inputs equal to minus the incident trace minus the other returned term by a convergent Neumann series for large $L$. This proves the assertions about the background, and also convergence on the outer cap box to the true isolated solution as $L\to\infty$. For this last statement the own-ball correction has norm tending to zero locally up to the boundary by the fixed-ball exterior Dirichlet bound. It can also be read from the outgoing radial solution of SP2 since $S_n(r)$ decreases for $r\ge B$. The isolated translation along $x$ leaves the incident plane unchanged. Fix $L\gg B$ giving the desired error with room left in the real norm and the normalization margin for U2.

As $b$ and then the connecting tube radii are taken small in the selection of U2, the actual cap of its smooth template is still exactly spherical and the true exterior tends locally, in the needed sense, to this two-ball solution. Here are details of the small-set argument in this use. The central shapes and the controls supported in their charts have diameter $O(b)$ and the straight passages shrink to the connecting segments, with the tube attachments confined to shrinking pole neighborhoods. Thus compact subsets of the ball interiors are eventually inside the envelopes and compact subsets outside the balls and segments are eventually in their exterior. This applies after the U2 local corrections as well. The passage radii can be taken arbitrarily small after each fixed $b$. The argument is sequential and permits those choices and the compact families in U2.

Use one fixed enclosing ball for this $B,L$. Extend the truncated total fields by zero in the envelopes. Their variational problems have the form with principal term $\int|\nabla Z|^2$, mass term $-\int|Z|^2$ and boundary operator minus the outgoing spherical Dirichlet-to-Neumann map, with the usual fixed incident forcing $\partial_\nu p-Tp$ at that sphere. The map is bounded from $H^{1/2}$ to $H^{-1/2}$ with nonpositive real part by (SP3). If the $H^1$ norms were unbounded, normalize to one and pass to a weak $H^1$ and strong $L^2$ limit. It has zero trace on the limiting balls by zero extension. Tests supported off the segments and the closed balls, allowing the enclosing sphere, give the homogeneous limiting equation including the exterior map. Such tests are dense in the limiting energy test space. Indeed use ordinary smooth approximation for the two smooth balls, then cut off about the segments. For a finite segment take a function of the distance to it, zero at distance $\le\epsilon^2$, one at distance $\ge\epsilon$ and linear in the logarithm in between. The energy of this transition is $O(1/|\log\epsilon|)$ by integrating over the cylindrical part and the two end half-balls. Multiplication into each fixed smooth test and then ordinary approximation give the assertion. Exterior uniqueness for the two balls forces zero limit. Testing the normalized equation against its solution and using the real part then forces the gradients to zero as well, a contradiction. The same limit argument without normalization identifies the strong $L^2$ limit of the true totals with the two-ball total. This gives the required real comparison in CI2 because the cap itself has not moved. The argument does not charge the fields in the inaccessible internal reservoir to the real exterior norm.

Choose and fix the small scales and U2 template with these strict margins. The smooth construction up to U9 uses the same exposed belt. All metric and spectral choices in the fixed larger housing have their own finite constants. Its layer can still be taken sufficiently thin for the lower Dirichlet bound of U4, the receiving and local targets are as there, and the separated interior room can be positioned with positive clearance as in U3. For instance the attachment and the available internal reservoir neighborhoods remain separated by a larger distance on increasing $B$ at fixed relative patch angles. The finite interior tubes and screens use the construction at fixed geometry in U5 and U6, whose costs may depend on their finite lengths and the chosen accuracy. The complete spectrum, spectral retuning and subsequent inverse arguments of U7–U9 use those same gaps and the common layer, with no spherical eigenvalue assumption.

## CU3. A fixed complex belt for U10

Take the real spherical belt from CU2 slightly larger than the selected patch and all its rotations, still away from the attachment and the axis. We describe the estimates on its reflected copy used by the positive scalar chart of V1. Use fixed relative widths, shrinking the initial $a$ in CI2 if needed. For the above direction choices one may use a real belt with axial relative coordinates about $3/4$ and a small fixed margin, for instance $| (x-L)/B-3/4|<1/10$ on the positive copy, restricting the center directions in SP1 first. Its tubular neighborhood of a sufficiently small fixed fraction of $B$ is separated from all nonspherical attachments and has $\rho\ge c B$. All complex chart widths below are fixed before the choice of $B$ in SP and CI, small enough in these relative units.

We need the analytic convergence on this belt under the Gaussian approximations in V1 and V4. In the notation of S2 choose the local defining function $F$ to be the actual spherical polynomial (or a fixed positive multiple of it) on an open real tube there. The partition forming the global smooth defining function can be identically one for this prescription on a smaller tube. Then the function $B(X)$ of S2, which is divided by the seventh power of the axial coordinate, is analytic throughout that smaller tube with a complex extension to a fixed relative width, since the axial coordinate stays of order $L$. Here $B(X)$ is the defining-function quotient of S2, distinct from the constant satellite radius. Its compactly supported smooth extension agrees with this prescription on a still smaller tube. Such choices are compatible with the rotations in V1 by using the entire belt. Local analytic estimates need this prescription only on that belt. The charts near the seam and near the junction to the tube may still be nonanalytic in the original smooth reference.

For clarity, if a compactly supported smooth function agrees locally with an analytic function in this manner, its Gaussian regularizations converge on a fixed smaller complex tube to that analytic function. Cover a compact subbelt by finitely many small coordinate cubes in the analytic neighborhood with a common positive buffer. In the convolution with $\exp(-\sum_i(z_i-t_i)^2/\epsilon^2)$ and its real normalizing constant, the part outside a local cube is exponentially small for real parts in its middle and imaginary part smaller than a fixed fraction of the buffer. In the cube replace the function by its analytic expression and translate the three integration intervals successively by $i\Im z_i$. The added faces are exponentially small by the same real quadratic bound. The translated kernel is a real Gaussian centered at $\Re z$ applied to the analytic function at the shifted arguments, giving uniform convergence by uniform continuity. Cauchy estimates yield differentiated convergence on a smaller tube. This proof is independent of smoothness costs at the edge of the original belt beyond finiteness for each fixed approximation problem.

Thus the analytic rotational references of U10 converge on the required belt to the exact sphere in complex coordinates. This follows also for their graph presentations by the analytic implicit function theorem, since the spherical normal derivative has a fixed margin on normalized charts. The V4 positive scalar target is supported in the central chart before its approximation, as specified in U10. Its ambient extension after division by the seventh power can vanish on this belt with buffer, so its Gaussian regularization tends to zero there exponentially. The finite angular projection in V4 preserves this control. Indeed we can bound each projection on the smaller complex tube by integrating the Gaussian over rotations of that tube, all in the same buffered region. The sum up to bandwidth $M$ then costs at most $2M+1$, paid for by taking the Gaussian width sufficiently small after fixing $M$. Equivalently start with a larger angular strip at this same belt and sum the exponentially decreasing Fourier tails on smaller charts. The rotational reference change and the evaluation of the scalar on the new surface preserve a smaller common margin. The V1 patterns on remote ends used in earlier constructions are absent here. U10 uses the three buried controls on the internal reservoir, which have no effect on the exposed belt.

The further finite-grade and high-pulse changes of V3 and U10 can all be made arbitrarily small in the absolute complex norm on these fixed belt charts. To check the scale, in the physical positive reference variables denote by $X=x/b$ and $R_c=\rho/b$ the two scaled coordinates. On the belt and on the complex neighborhood just chosen,
$$
       |R_c|\asymp B/b,\qquad X=(L+O(B))/b,\qquad
       \Re s\asymp L/b,\quad |\arg s|<\pi/4,\quad s=U_* .        \tag{CU2}
$$
Use the branches from positive real values. These inequalities follow from $L\gg B$, the separation of the transverse radius from zero, and the formulas of S2 and V1 for $R_*,U_*$ with exponentially regularized radius. The regularization is bounded by one in modulus there. In particular $R_c,R_*$ and the chart vector $\mathcal D$ are holomorphic on a belt tube of fixed relative width. For the regularized angular factors in (V.1) there is a fixed $C_*>1$ with $|T_l|\le C_*^{|l|}$ throughout these charts. The growing angular width does not have to shrink with the order of the controls. In V3 this growth is absorbed by the large-argument decay $\exp(-c/\sqrt\delta)$ on compact sets since the band $M$ of a pulse obeys $M\sqrt\delta\ll1$. The same proof as (V.3)–(V.4) applies on the belt by (CU2). The other compact charts may have their own smaller widths. The finitely many starting controls are small by choosing the starting index, and for the subsequent absolutely summed controls one includes this belt with the available successively small bounds on the compact remainder. Cauchy estimates on smaller charts control the derivatives needed for graph changes.

The resulting cap of the true positive surface and its reflection may therefore be kept arbitrarily close in the analytic norm of CI2. To pass from the reference parameters to that graph, project onto the original tangent chart. Its derivative on a slightly larger center patch is close to the invertible spherical chart derivative by Cauchy estimates. For example in the original spherical graph coordinates the new projection has the form identity plus a uniformly small holomorphic perturbation with small first derivative. The equation for its inverse is a contraction on a smaller patch with the prescribed margins. No other sheet enters the real comparison box by the smooth real control and initial separation. This proves the needed cap preservation for U.

The real solution comparison persists as well. One may use the real exterior continuity estimates of U, or argue by pulling the bounded exterior truncation back to the smooth U2 envelope. The right-angle charts have uniformly Lipschitz identifications by matching the two graph defining functions and the angular parameter, extended away from the edge by the real small smooth changes and fixed near the truncation sphere. The maps tend to the identity in Lipschitz norm. The pulled-back variational forms converge in operator norm on the fixed energy space, whose limiting exterior problem is invertible by Gårding's inequality and outgoing uniqueness. Thus the outer solutions converge in the local $L^2$ comparison of CI2. This comparison uses the envelope, so no inverse bound in a narrowing internal passage is required. Choose the tolerances with strict margins throughout, including for each finite member of the approximating sequence.

## CU4. The circle controls with the same fixed complex belt

We give the modification for Y, since the original freedom in Y9 to choose small complex neighborhoods away from the seam does not by itself guarantee the required width when $d_{\min}$ is very small. Use this one change in **Y**, beginning after the U member is fixed. In (Y.19) replace the angular factor and in the continued shifts (Y.3) replace $\sigma$ as follows:
$$
 \begin{split}
         \psi(s)&=D_* \exp(-1/\sqrt s),\\
           \widetilde T_l&=T_l\exp(-|l|\psi(s)),\\
           \widetilde\sigma(s)&=\sigma(s)+\psi(s),\qquad
           \widetilde\chi(s)=d s+\widetilde\sigma(s).
 \end{split}                                                     \tag{CU3}
$$
Here $D_*$ is a large **fixed** constant. Use the positive-root branch from the real arm. Keep the actual reference parameter $s=U_*$, the functions $R_c,R_*$ and the chart and central controls of V unchanged. The parameter used for all readings is unchanged. By (CU2) we may require $\Re\exp(-1/\sqrt s)\ge1/2$ on the belt. Choose $D_*>2\log C_*+2$. Then on those fixed complex charts
$$
                   |\widetilde T_l e^{-d|l|s}|\le e^{-|l|}.        \tag{CU4}
$$
This holds regardless of small positive $d$.

Here are the checks for this substitution in the Y construction.

* On the real positive collar the angular factor times the damping is exactly $e^{il\theta-|l|\widetilde\chi(s)}$. The added function in the shear is smooth, nonnegative and exponentially flat with every derivative as $s\downarrow0$. We choose a sufficiently small fixed collar after fixing $D_*$. Its contribution and that of its transverse cutoff have arbitrarily small first derivatives, and the derivative of the full shear there is below $1/4$ as required in the line calculation. The chart shifts can be cut off to zero away from the collar as before. The unchanged initial central profiles and future V controls admit these shifts, since $d s+\widetilde\sigma(s)=O(s)$ and their allowed angular growth in V3 is $\exp(C |l|\sqrt s)$. All fixed derivative estimates for the flat part used in the angular Taylor argument of Y2 and the shifted kernel analysis remain valid. For instance derivatives of order $j$ of $\psi$ cost at most a constant times $(1+s^{-1})^{2j}\exp(-1/\sqrt s)$ near zero. In the parameter comparisons the difference of two shifts at the same $s$ is still exactly $(d-d')s$ before the common cutoff. Thus the same coercivity neighborhood, Taylor estimates, losses in $d-d'$ and uniform bounds of Y2–Y6 are available, allowing changed fixed constants. At high grades the arguments require each derivative to be bounded at that grade, not one common bound for all derivatives.
* The table (Y.18) is unchanged. In the actual shifted integral (Y.24) the damping is now exactly $\exp(-(|l|+\delta l)\widetilde\chi(s))$ for the two signs $\delta$. In (Y.25) the remaining extra exponent after moving the angular contour is $-|l|(\widetilde\sigma(s)-\widetilde\sigma(R_{\rm read}))$, where $R_{\rm read}$ denotes the current reading radius. This has precisely the estimates used in Y10–Y13. In particular on $s\asymp R_{\rm read}$ it is bounded in modulus by $C_N R_{\rm read}^N |l|\,|s-R_{\rm read}|$ for every fixed $N$, and on the collar the difference divided by $|s-R_{\rm read}|$ can be made arbitrarily small. More generally the bound by $C_N(s+R_{\rm read})^N |l|\,|s-R_{\rm read}|$ follows by the mean value theorem. In the flat-kernel contour transfer one retains the strict slope gap for the decaying Fourier factor. The original $\sigma$ difference was estimated by exactly these flatness and slope bounds. Hence the leading inverse and output norms of Y10 use the new $\widetilde\chi(R_{\rm read})$, with the same small relative errors. No additional scalar factor at the reading frequency is being discarded.
* On the full real arm, derivatives of the extra factor at fixed orders cost at most polynomials in $|l|$ and in the reciprocal collar parameter, with its nonnegative damping retained. On shifted charts the cancellation just checked and the difference of shift widths continue to pay for angular tails. Off the small collar $s$ is positive and bounded away from zero. The added factor is analytic there even at the poles because $s$ is a regularized analytic scalar on the reference. On the positive complex disk of Y9, $\psi$ and fixed derivatives are exponentially flat since $\Re(1/\sqrt s)\ge c |s|^{-1/2}$ for the complex $s$ there. In particular $|\psi(s)|\le (d_{\min}/4)\Re s$ on a sufficiently small disk of the prescribed tangent form. Thus all estimates of Y8–Y9 and Y19, including the stronger fixed derivative and power costs, persist after reserving a possibly smaller fraction of the same positive lower bound of $d$. This uses $d_{\min}>0$ as in Y. The other compact pieces outside the collar can use suitably small complex neighborhoods by continuity. On the selected belt use (CU4) instead. The radial parts $\phi_j$ are the same polynomial combinations of $t^p W_\tau(t)$ in Y7 with coefficient bound $C(1+K|l|)^4$, where $t=(s-R_{\rm read})/K$ and $K=\tau R_{\rm read}$. By (CU2) the real parts of both $\sqrt{s/R_{\rm read}}$ and its reciprocal are bounded below by fixed positive multiples of their moduli. Thus $W_\tau$ supplies the same rapid bounds, and the products (Y.20) have only fixed polynomial costs in the newest insertion with the old list fixed. Summing (CU4) against these factors gives the required polynomial bound in the Y9 complex norm on the entire chosen belt. It allows any fixed derivatives on smaller charts as well.
* The zeros and their orders at the current and earlier readings in (Y.19)–(Y.20) are unchanged, as are the vanishing seam jets of every line control. The global real and shifted derivative bounds entering the off-diagonal and retuning estimates of Y14–Y16 have just been preserved. Their high-degree tail in fixed real norms still has the estimate from minimizing $c_R/\sqrt s+d|l|s$ in Y8, and all fixed shift-loss bounds use the unchanged difference $d-d'$. Thus the correction and insertion steps of Y14–Y18 apply with the same power allowances and with absolute convergence in the enlarged collection of compact chart norms. Angular truncations in the reference parameters can still be made by deleting terms in the absolutely bounded series. In particular for each finite member the tolerance on this additional belt norm can be made arbitrarily small, by using the starting-index smallness and the summable later tolerances of those steps. This changes the actual directions before solving the equations. It does not damp a previously solved output without recomputing the true chamber and exterior problems.

This choice needs neither a lower bound for $d_{\min}$ uniform over the sequence nor a corresponding loss of belt width. The number of prescribed readings and grade parameters can grow as in Y. We make no assertion here about other interpolation schemes with additional complex profiles.

## CU5. Application

At the resulting actual pairs the hypotheses of CI2 hold with the fixed margins. The large cap retains (CI3) regardless of the normalized mode growth or collapse of internal passages. CI4 therefore proves (CU1). In particular every actual member, even when all of Y's infinitely many full-circle pressure readings are imposed, is excluded as an exact match. For a fixed bound on the count below one, $m$ can be chosen larger than that bound before choosing the reference end size. The end size is not varied along the sequence. The proof has not supplied a universal spectral-index bound for every possible replacement.

For the original radius twelve choose an isolated cap with nonzero conormal as in CI5, away from the attachment and the axis. It may also be placed on a far-side belt since the physical conormal cannot vanish on any open patch. Take the same separation, central small scales and the analytic cap controls above with a sufficiently small fixed width. This gives a fixed shorter slab from CI5, before selecting the layer for U4. Choose the common layer with a smooth normal thickness smaller than, say, one quarter of that slab depth on a smaller cap. This only improves the first-level requirement as one shrinks the layer. Keep the receiving patches, tubes, web and reservoir away from this subcap and its inward slab, possible by using a still shorter slab and the attachment-side placements. The inner wall of the layer on this subcap is a true buried face and remains strictly within the slab under the real small perturbations of U10 and Y. In particular choose a point on its interior radial normal away from all transitions, then use the strict depth and aperture margins. The U10 buried interpolation at the seam and the three spectral controls are disjoint from this subcap. Small perturbations can be implemented by extensions in the outer collar of the layer or by smooth small changes of this inner wall. Thus the actual layer makes the contact excluded by CI5. This proves the fixed-radius assertion for the selected members, without any claim for arbitrary replacement depths in this version.

All exclusions concern the actual fixed plane and the entire physical comparison. The arbitrary index in (CU1) is obtained by a finite change of the reference geometry for each prescribed bound. It does not settle the existence or impossibility of a matching envelope of unbounded allowed spectral complexity.


## DT2. Uniform control at the exact spectral anchor

Use the physical Helmholtz equation as well as the auxiliary Robin problem. In both cases the field restricted to the room obeys, for $t$ its trace on the exposed face,
$$
            \partial_\nu u=G+Lt .
$$
For the two auxiliary solutions use $G=g_k$, $L=-C$. For the true total use $G=q$ and $L$ the actual outgoing exterior Dirichlet-to-normal map in the same direction, with zero extension of $t$ on the opposite face, restricted back to $\Sigma$. This identity follows by subtraction of $Z$ and the converse by transmission uniqueness, since the trace is continuous with zero opposite-arm data. The field outside the envelope is the sum of $Z$ and the corresponding outgoing correction. For its reflection the complete far field is reflected on the sphere, since $p=e^{iz}$.

Here $a=a_j$, $E_k$ are the unamplified modes of U and $N_k$ their conormals divided by $a$; $d_j$ denotes the $L^2$ distance of this pair of conormals from the true pressure pair. The following are the precise inputs to the proof. In either construction the rooms lie inside a fixed or smoothly identified bounded Lipschitz housing, with the buried part available for zero extension into that housing. They have the common exposed collar up to the seam in quadrant coordinates. Smooth face charts and ambient corner identifications converge. The limiting layer $S$ has no Dirichlet eigenvalue one and the separated internal reservoir $\Omega$ has exactly its two-dimensional eigenspace at one. The support and compact interior convergence are those of Z5 or U10, and $E_k$ converge after zero extension to a mass-orthonormal basis there. In particular the energy norms are bounded. The three reserved buried controls are supported in fixed open neighborhoods on the smooth reservoir wall away from the passages. Their symmetric energy-minus-mass splitting derivative in the $E$ basis has a uniformly bounded inverse. Indeed the forms can be differentiated on the fixed supported charts and their integrals converge by the strong frame convergence; the limiting differential is the one selected on the interior reservoir. No other eigenspaces are omitted.

Use $X=\{u\in H^1(Q):u|_I=0\}$. The trace in $H^{1/2}$ with zero extension onto the other exterior face is uniformly bounded by the energy norm, by the fixed collar and the quadrant trace argument. The traces are compact into $L^2$ in the face identifications. We have
$$
 \Re\langle t,Lt\rangle\le C\|t\|_2^2,\qquad
 \Im\langle t,Lt\rangle=
 \begin{cases}
        -\langle t,Ht\rangle &\text{(Robin)},\\
        \|\mathcal F\tilde t\|_2^2/(16\pi^2)&\text{(physical)} .
 \end{cases}                                                    \tag{DT.4}
$$
The pairing conjugates the first argument, $\tilde t$ denotes zero extension and $\mathcal F$ the outgoing boundary-data to far-field operator on the exterior. These are the exterior pairing estimates in Z6 or U11. The exterior form and far-field maps are uniformly bounded and converge on the identified energy trace spaces by the truncated inverse on the fixed or converging exterior. In particular weak trace convergence suffices for weak convergence of the corresponding far fields.

Let $X_0$ be the $L^2$ orthogonal complement in $X$ of $\operatorname{span}\{E_1,E_2\}$. Decompose
$$
                    u=z+a^{-1}\sum_k c_k E_k,\qquad z\in X_0 .
$$
Use the same scaling on test vectors $(w,b)$, with $b\in\mathbb C^2$. The exact pulled weak form at the anchor, linear in the solution and conjugate-linear in the test, is
$$
 \begin{split}
 \mathcal A_0[(z,c);(w,b)]={}&
    B(z,w)-\langle\gamma w,L\gamma z\rangle
       +\langle\gamma w,Nc\rangle +\langle Nb,\gamma z\rangle,\\
 \ell[(w,b)]={}&\langle\gamma w,G\rangle,\\
 B(z,w)={}&\int_Q(\nabla z\cdot\nabla\bar w-z\bar w),\qquad
                 Nc=\sum_k c_k N_k .
 \end{split}                                                    \tag{DT.5}
$$
Both signs of the mixed terms follow from Green's formula with the same normal. No orthogonality of $\gamma z$ is imposed before solving. The equation in $b$ at the anchor imposes precisely $N^*\gamma z=0$.

We claim that $\mathcal A_0$ and its inverse have bounded norms on $X_0\oplus\mathbb C^2$ and the corresponding anti-dual with **uniform** constants. Boundedness follows from the displayed expression. Invertibility member by member also follows directly by undoing the scaling: (DT.4), the compactness of the individual $L^2$ trace and bulk embeddings, and a coercive shift including these two terms give Fredholm index zero. In the homogeneous case the imaginary part and either coercivity or the exterior flux and Rellich give zero trace. The remaining homogeneous equation gives zero derivative too on an open patch and hence zero solution.

To prove uniformity suppose normalized $(z,c)$ of product norm one have residuals tending to zero in the anti-dual. The imaginary part of testing with themselves gives $t=\gamma z\to0$ in $L^2$ for the Robin case. In the physical case pass to the weak limit on the identified exterior trace space, also strong in $L^2$. By (DT.4) its outgoing far field vanishes, so the trace is zero by Rellich and exterior uniqueness. In either case extend $z$ by zero into the housing. Extract a weak energy and strong mass limit. This limit has zero trace on the housing and is supported on the two closed, separated limiting pieces by the support convergence, so it belongs to $H^1_0(S\cup\Omega)$. In particular any bounded-energy mass in the disappearing passages vanishes, by volume convergence and the strong mass compactness on the housing. To see the limiting interior equation, take any smooth compact test $\varphi$ in either piece, available unchanged in the rooms eventually. Write it as $w+\sum \beta_k E_k$, with the coefficients from mass projection. Then $w$ and $b=a\beta$ stay bounded in the indicated norms. The full test in (DT.5) has zero trace and its bulk pairing with the resonant part vanishes, so $B(z,\varphi)\to0$. Thus the limit solves Helmholtz in both pieces, and vanishes by the complete spectra and orthogonality to the limiting doublet. Test (DT.5) with $(z,c)$ again. The real part bound in (DT.4), vanishing mass and $L^2$ trace, and bounded $N,c$ give $z\to0$ in energy. Finally take lifts of two smooth compactly supported patch tests giving invertible pairings with the limiting true pressure vector, as supplied by real independence on an open patch. They have bounded energy. Use the same decomposition into $(w,b)$; their projected parts have zero trace so the $Nc$ term uses the actual lifted tests. The other terms tend to zero, implying $c\to0$. This contradiction proves uniformity.

At the anchor choose $c^0=(1,0),(0,1)$ for the respective Robin inputs and $c^0=(1,i)$ for the true physical input. Substitution of $(0,c^0)$ into (DT.5) has residual norm at most $C d_j$. Thus for these three problems
$$
                \|z(0)\|_{H^1}+|c(0)-c^0|\le C d_j.             \tag{DT.6}
$$
This argument does not assume a bound on the unscaled inverse of the complete chamber.



# Arbitrarily many simultaneous exact halvings with the entire resonant eigenspace retained

## AF1. Result on physical rooms

Use U with its own reference envelope $O^0$, shell layer $S$ of first Dirichlet level above three, and internal reservoir $\Omega$. Use the **same** model coordinates, $J$ symmetry and real pair order as U. All modes below are at wave number one. The only incident field in every physical problem is $e^{iz}$, coefficient one. In this chapter $g^0$ and $g_j$ denote the true exterior pressure pairs at the reference and constructed envelopes. Moving faces $\Sigma_j$ are identified with the fixed reference face by the smooth converging charts, with the actual area form used in norms on each member.

Use the positive four-power prescription in the question with one fixed small $\epsilon$ and smooth invariant collar cutoff, transported on the common face charts using actual distance to the seam. Put
$$
 X_1=\Phi,\qquad
 X_2=\Psi=\min_{D\in\mathbb R^{2\times2}}\|N D-g_j\|^2_{L^2(\Sigma_j)},
 \qquad
 X_3=\|U_A|_{\Sigma_j}\|_2^2,\qquad
 X_4=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$
Here $N$ is the pair of actual conormals on $\Sigma_j$ of a real basis of the **complete doublet** in the room, with the right matrix action on row pairs. The third and fourth losses use the genuine radiating problem on the actual smooth material. The second is independent of basis.

**Theorem AF.** There are positive constants $p_1,p_2,p_3,p_4$ and $s_*>0$ with the following properties. Given any sequences of positive numbers $\epsilon_j\to0$ and integers $n_j\to\infty$, one may choose the U anchors and a path of real buried motions for each sufficiently large $j$ with these features.

* The anchors have the properties of U, including the two-phase all-order rim identities, vanishing full-face discrepancy in every fixed smooth norm, analytic open exposed face without a rotational patch, and complete even doublet. Throughout each path the envelope and its true exterior pressure, wave and auxiliary operator are **fixed**. The path and anchor use one and the same narrow passage system.
* On the whole descending path, with $s$ running **down** from $s_*$ to $s_*2^{-n_j/2}$, one has **exactly**
$$
                    X_l(s)=p_l s^2\qquad(1\le l\le4).            \tag{AF.1}
$$
The paths start from finite legal materials. Thus the four squared losses have the same successive halving times. The complete room eigenvalues satisfy $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$ with uniform neighboring gaps. The two modes are even under $J$. All topology and one-room assertions of U hold, with a common lower bound on the symmetric difference. In particular $MA$ is also the half-turn of $A$ about the incident axis.
* Use fixed smooth graph charts on five pairs of patches or fewer, with a reflected motion where needed. The paths are smooth, with height and $s$-speed in every $C^m$ norm at most $\epsilon_j$ for $m\le j$. Heights are measured from the corresponding resonant anchor. Hence at loss level $X_1$ the entire change **along the path from there on** costs at most $\epsilon_j\sqrt{X_1/p_1}$ in any such norm. A uniform open neighborhood in these graph coordinates is geometrically safe. The motions are away from the rim. No approximate spectral constraints are used.
* One may additionally require any fixed finite list of real $L^2$ observations of the moving frame pressures to be exactly the observations of $g_j$ throughout the path. Use fixed functionals on pulled-back pairs, for instance. With this refinement the constants may depend on the list. The powers and the physical loads do not change on a path.

The all-order assertion concerns the anchors. The path need not preserve these infinitely many observations. A stronger selection below will exclude completion with the retained spectral index for **any** motions at each selected envelope. There is no positive lower bound asserted uniformly in $j$.

We prove a separate full-face approximation statement en route. For any fixed finite list of real, $J$-even $L^2$ pairs $Z_i$ on the reference face, the pressures of a real frame on true resonant rooms with such tiny motions can converge to
$$
                        g^0+\sum_i \xi_i Z_i                     \tag{AF.2}
$$
in the **whole** $L^2$ norm, uniformly with any prescribed finite number of parameter derivatives on a fixed bounded parameter ball. Here $\xi_i$ are real and $\xi=0$ gives the U anchors. One can take convergence in every fixed derivative order by diagonalization. No uniformity is asserted over the unit ball of choices of the $Z_i$.

## AF2. A local field which can pay for motion

We specify the additional data to approximate in U4. The earlier local target near the seam cannot simply be used on a fixed collar as the accuracy increases: its pressure need agree with $g^0$ only in jets. Use instead two separate small planar disks on the **buried inner face of the layer**, together with their $J$ images. Choose them in the open spherical end far from the seam, the receiving disk, routing collar and all passages. For instance use sites far from the attachment and the small receiving region on the far hemisphere. The layer's inner surface can be flattened there as at the receiving sites by arbitrarily small $C^1$ changes before fixing $S$. Keep positive depth and first eigenvalue above three. Keep small disjoint neighborhoods of these disks on both sides free of all routing and later changes. The embedded web can be confined away from these neighborhoods: its contact disk on the layer is the one near the receiving sites, and its middle portion follows the separate radial segment of U5. All changes to make the exposed face analytic away from the rim can be supported in its own smaller collar. These choices leave the spectral tests and the independent reservoir controls intact.

For each of the four patches take a small half-ball $D_l$ of the layer based on the disk. In a slightly larger half-ball use signed distance $r$ **positive into the layer**. Prescribe the local real pair
$$
                   -M\sin(r)\,e_l,\qquad l=1,2,                 \tag{AF.3}
$$
with $e_l$ the two row coordinate vectors, the same prescription on the reflected copy and $M>0$ a large number. The desired outer conormal on the plane is $M e_l$. These homogeneous local fields are observations of interior modes only. They are never used as incident waves.

Include the $L^2$ observations on the four half-balls in (U.3) and (U.5), with targets (AF.3). We justify simultaneous density. The open remainder of the layer after deleting these closed half-balls and $\bar V_a$ is connected. The new balls lie in disjoint plane charts and paths can detour along slightly larger interior hemispheres. In (U.4) add the corresponding volume terms supported on these half-balls. Exactly as there the transposed solution vanishes near the receiving patch by the two zero Cauchy data and then on the open remainder. In the lifting used after (U.4), let the lift equal the prescribed solutions near the half-balls by cutoffs supported in their larger plane charts. They vanish at the flat boundaries and their supports miss the other lifts. The resulting right side vanishes on neighborhoods of the closed half-balls; near the other part of the plane where a cutoff is needed one can use a tangential cutoff extended constantly in the normal coordinate near the plane. If needed for the $H^q$ approximation, correct the finite jets of its right side there exactly as in U4 by adding multiples of successive normal powers starting at degree two. These terms can be supported off the closed half-balls since the cutoff is one in a larger neighborhood of each. Thus the same test proves annihilation of the augmented target. Average for parity. Point kernels converge in the added observations by the same argument as in U5–U6, since the half-balls are a fixed distance from the ports. In particular a point kernel there is the restriction of a smooth homogeneous solution up to a flat Dirichlet patch; uniform local estimates follow from its $L^2$ bounds on slightly larger patches and odd reflection. In Z4–Z5, every use of the observation on $V_a$ as a separated volume observation works unchanged on this finite union. Equivalently the observations use the same point kernels and finite quadrature into the product norm, followed by the same screen and handle limits. The window multipliers can be large. They are fixed for each finite layout before choosing how small the windows are.

Fix $M$ first at each stage. The small number $a$ in U4 and the required comparison accuracy are still selected as in U9. Refine the approximations so the normalized physical modes on the four half-balls approximate (AF.3) to any specified finite accuracy on smaller closed half-balls in any fixed smooth norms. Before the rim corrections this follows by the homogeneous equation, odd reflection and interior estimates. During U9 the estimates (U.9)–(U.10) apply since the seam observations and uniform gap satisfy the same requirements. In the new charts away from the controls, a change small in the scaled global energy norm is small in every prescribed local order. A separate basis change is multiplied here by at most $C_m M$ for fixed $M\ge1$; it can be chosen correspondingly small. The costs of the low-order initial corrections can be made as small as required by increasing the approximation accuracy, and the later high-order and analytic changes in U9–U10 have arbitrarily small costs in the selected finite orders. In U10 the member can first be fixed and each further comparison required in a neighborhood preserving the new local bounds. Thus we may diagonalize with $M=M_j\to\infty$ at will, and, in notation $a_j=\alpha_j$ of (U.13) (not the radius in U4), with $a_j M_j\to0$ as fast as desired. The choice of $a_j$ is made sufficiently small **after** selecting the finite layout for $M_j$. At the anchor let $E_j$ be the two actual modes in (U.13) before division by $a_j$, $v_j=E_j/a_j$ the frame used for its full pressure approximation. We have on the new smaller half-balls
$$
                       v_j/M_j\longrightarrow-\sin r\, e_l       \tag{AF.4}
$$
in every fixed smooth norm. These additional observations do not assume bounded normalized energies on the entire layer.

## AF3. Actual tuning and the limit of the frame

For $l=1,2$ take smooth real heights $h_l$ compactly supported on the smaller plane patches, even under reflection to the partner patch. Allow linear dependence on finitely many parameters $\xi$ in a fixed bounded ball. Use the true normal graph heights
$$
                               h_l/M_j                            \tag{AF.5}
$$
with sign out of the room and a fixed transverse cutoff, and the three remote spectral controls of U3 on a single patch pair. At first the velocities **before** division and their parameter ball are fixed. The estimates below hold also on a larger complex parameter ball by complexification of the pulled forms.

Use (F.7) of U7 with both reservoir tests and prescribe the same moments as those of $E_j$. The two unit-moment solutions are uniformly bounded combinations of $E_j$ initially. With the spectral controls frozen, their change is $O(a_j)$ in the global energy norm since the initial local norm on the supports in (AF.5) is $O(a_j M_j)$ by (AF.4), the form changes by $O(1/M_j)$ there, and the bordered inverse is uniformly bounded. The local norm thus stays $O(a_j M_j)$ on the segment. Integration of (F.8) gives a matrix change $O(a_j^2 M_j)$. The control derivative of this symmetric matrix has uniformly bounded inverse at the anchor. Its second derivatives are uniformly bounded by the bordered equations and the fixed form charts as in U7. Consequently the same inverse argument gives **exact zero** of this matrix by a parameter $\tau_j$ of the three controls, with
$$
              |\tau_j|\le C a_j^2 M_j,\qquad
             \|v_j(\xi)-v_j(0)\|_{H^1}\le C .                    \tag{AF.6}
$$
Here we pull back to the initial room and use the same moments after division by $a_j$ for $v_j(\xi)$. The extra form forcing for this scaled frame is $O(a_j M_j)$ by the first estimate. The matrix and form estimates imply the complete doublet and both adjacent gaps, with parity as in U7. The physical assertions apply on real parameters. Cauchy bounds give the corresponding estimates in every fixed parameter derivative on smaller balls. The unscaled bases retain the mass and support convergence of (U.13).

Let $W_j$ be the pulled increment of the scaled frame in (AF.6). In the original Dirichlet problem its right side tends in dual energy norm, in the sense of restriction of fixed local sources, to the negative of the first variation of the form acting on $w=-\sin r\,e_l$ with vector extension $V_h$ of the heights **before** division. Indeed this follows by subtracting the weak equations. The Taylor error is $O(M_j^{-1})$ using (AF.4), the form difference on the bounded increment is $o(1)$, and the other forcing is $O(a_j M_j)$. This holds also after any fixed parameter differentiations. Extend the increments by zero into a containing ball and take weak energy and strong mass subsequences. Support and compact-interior convergence in U10 give a limit in $H^1_0(S\cup\Omega)$. On the reservoir it vanishes by the zero test moments and completeness of the reservoir doublet. On $S$ the limiting equation is unique since $\lambda_1(S)>3$. Subtract $V_h\cdot\nabla w$ there to obtain its Eulerian version. In fact on compact interior tests the first variation of the form on $w$ is minus the form on this transport term, by the coordinate change on a local homogeneous solution. The pulled limit has zero boundary data. The resulting Eulerian field solves
$$
   (\Delta+1)W_h=0\ \text{on }S,\qquad W_h=-h_l e_l
        \ \text{on disk pair }l,\qquad W_h=0\ \text{elsewhere on }\partial S .
                                                                    \tag{AF.7}
$$

On the common exposed collar the increments solve the homogeneous equation with zero data. The pulled and Eulerian limits there agree. A cutoff energy estimate and the initial degree-two DD expansion with higher remainder of E as in F1 bound the conormals uniformly by $C s$ near the rim (here $s$ denotes face distance). Quadrant charts converge smoothly. Off the rim the ordinary smooth estimates give convergence. Thus for $N_j(\xi)$ the conormal of $v_j(\xi)$,
$$
         N_j(\xi)\longrightarrow g^0+\partial_\nu W_h|_{\Sigma^0}
                         \quad\text{in }L^2(\Sigma^0).           \tag{AF.8}
$$
The same local estimates work for parameter derivatives, since each entire exposed collar stays fixed on its family. Uniqueness of limits, the bounds on slightly larger balls and subsequences give uniform convergence with all fixed parameter derivatives.

The increments on the right of (AF.8) are dense in the even $L^2$ pairs. For one coordinate use the zero-boundary inverse on $S$. It maps $L^2$ to $H^2$ by the right-angle estimate. For clarity in signed distance and arclength coordinates the weak matrix $A$ is identity at the edge. Near side $x_i=0$, $i=1,2$, correct each other coordinate $x_k$ by
$$
      -x_i\zeta(x_i/x_{3-i})
               A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0})
$$
with $\zeta$ one near zero supported below $1/3$ on the positive axis. The two collars are disjoint. The quotient is $O(x_{3-i})$ with bounded derivatives, giving a $C^{1,1}$ near-identity change tangent to identity at the edge. Conjugation by the derivative kills mixed normal entries on the planes. Reflecting both matrix indices gives a Lipschitz matrix in the doubled coordinates. The doubly odd extensions of solution and source satisfy the equation by testing against the doubly odd part, with mass reflected evenly. Interior difference quotients give the estimate.

An even test on $\Sigma^0$ annihilating the responses gives by transposition the solution with those Dirichlet data and zero on the other face. More explicitly its pairing with a volume source is minus the integral of the test against the corresponding inverse conormal. For smooth compactly supported approximations on the face this is the ordinary solution by Green's formula. They converge in volume by the $H^2$ estimate and in all local orders on smaller separated control patches by homogeneous estimates. Pairing with (AF.7) now gives zero normal data on the control patch by parity. The zero value and derivative force the solution zero in connected $S$ by continuation. Test the defining identity on sources $(-\Delta-1)\psi$ for zero-boundary smooth $\psi$ with arbitrary compactly supported normal derivative on the open face. The original test is zero. The two control pairs give the two coordinates independently.

For each desired finite accuracy approximate the $Z_i$ by such responses. **After** these velocities have been fixed, choose a sufficiently late term of the fixed-velocity sequence of (AF.8). Changing the velocities as accuracy increases and using these consecutive choices proves (AF.2). Any prescribed finite movement costs can be made as small as required on the diagonal by (AF.5)–(AF.6). Each graph support has a fixed smooth chart strictly inside the opposite material and a fixed clearance from the seam and passages. The reflected motion respects the partition. Thus small Lipschitz motions preserve all topological assertions and a common ball in the chamber. This is not uniform control of the rest of the geometry.

## AF4. The limit of the four experiments

Write $N=g^0+\sum \xi_i Z_i$. Restrict to a small fixed ball where the two columns of $N$ are independent. We identify actual limits of the losses, locally smoothly in parameters. The limit of $X_2$ uses $N,g^0$ directly, by the Gram formula. For the others the limiting problem is on **the layer with two additional scalar unknowns**. Let $X=\{w\in H^1(S):w=0\ \text{on the buried side}\}$. Use either $G=g_l^0,\ L=-C^0$ for the auxiliary problems, or $G=g_1^0+i g_2^0,\ L=T^0$ for the physical problem, where $T^0$ is the outgoing Dirichlet to normal map on the full reference exterior with zero extension from the negative face, then restriction back. Use the actual law of the question also in the limit. The finite-rank perturbations converge in operator norm in the smooth face identifications since the loads converge in $L^2$ and the four distance powers and area densities converge. The small fixed $\epsilon$ can be chosen by
$$
    0<\epsilon\le
    [4(1+\sup_j\sum_{p=3,4}\|a_{p,j}\|_2\|g_{i(p),j}\|_2)]^{-1}
$$
including the reference, giving imaginary part at least half the identity by the rank-two norm bound. The real profiles are cut off in a common geodesic collar. Here $a_{p,j}$ denotes the impedance powers, distinct from the aperture scale.

With conjugation on tests, the equations for $z\in X,c\in\mathbb C^2,t=\gamma z$ are
$$
 \int_S(\nabla z\cdot\nabla\bar w-z\bar w)
      -\langle\gamma w,Lt\rangle+\langle\gamma w,Nc\rangle
                =\langle\gamma w,G\rangle\quad(w\in X),\qquad N^*t=0 .
                                                                    \tag{AF.9}
$$
Use ordinary surface integration for $N^*$, with conjugation on its columns. In the physical case the trace space uses zero extension. Use $t$ in $X_3$, and for $X_4$ use the difference of its outgoing far field on the reference exterior and its reflection. The common reference total is even under $M$. For $X_1$ use the sum of the two trace energies with the imaginary part of $C^0$.

Here are details of convergence and invertibility. The fixed-layer form in (AF.9), with the constraint paired against arbitrary scalar tests, is Fredholm of index zero by (DT.4), the trace inequality with arbitrary small gradient coefficient, a coercive shift and the two finite-dimensional summands. In the homogeneous problem the imaginary part gives zero trace in both cases, using the exterior flux and Rellich in the physical case. The Dirichlet gap on $S$ then gives $z=0$ and the independence gives $c=0$. At each actual parameter the scaled system is (DT.5), using the **current** complete frame $E_j(\xi)=a_jv_j(\xi)$, its conormal $N_j$ after division and orthogonality in the current mass. The assumptions of the uniform inverse proof there hold along any converging parameter subsequence: the limiting $N$ is independent, the common collar, gaps and volume limits are preserved, and the unscaled frame converges to the reservoir pair. For the last test in that proof choose two patch tests with an invertible pairing against the limiting columns, or smooth tests on the open face by density. All other steps of that inverse proof use only boundedness and convergence of the conormals.

Consequently for the physical right sides $z_j,c_j$ are bounded in the scaled norms. After extension by zero across the buried surface into the identified housing, take a subsequential weak energy and strong mass limit with strong $L^2$ convergence of the exposed trace by the common collar. The limit is supported in $\bar S\cup\bar\Omega$. The reservoir component vanishes by the interior equation and orthogonality, as in DT2. Compact interior tests and smooth lifts near any compact open part of the exposed face give precisely (AF.9). For a test not orthogonal to the frame subtract its mass projection, whose trace vanishes and whose pairing with $z_j$ in the bulk form is zero by $N_j^*t_j=0$. Density up to the edge follows by truncation in value, then a logarithmic cutoff vanishing near the smooth edge with Dirichlet energy tending to zero, then ordinary smooth approximation on each remaining chart. For the exterior maps use the uniform form convergence of U11 on the energy trace spaces. The far fields actually converge strongly: the truncated exterior solutions are bounded in energy, with the indicated weak limit, and converge in all fixed orders near a surrounding sphere by interior estimates on an annulus. The far-field representation there gives strong convergence on the sphere of directions. Thus the four claimed limits hold.

These limits hold with all fixed derivatives on smaller parameter balls. To see the uniformity, identify the current complement in (DT.5) with the initial one by the mass projections in the pulled-back forms. Those projections differ by $o(1)$ in energy operator norm, even on the larger complex parameter balls, by (AF.6), the mass forms and the invertible Gram limits. For the inverse use the Neumann series on the two complementary subspaces, or apply $P'P+(1-P')(1-P)$ for nearby projections $P',P$. Pullback is the identity near the exposed face. The resulting systems have uniformly bounded derivatives of all fixed orders by the form estimates, the bounded derivatives of $N_j$ and the projection formula. Their inverses and solutions consequently do too on real compact subballs by the preceding uniform inverse. The exterior does not vary in these derivatives. Uniform convergence with higher derivative bounds implies the claimed derivative convergence by compactness or interpolation in the finite parameters.

## AF5. Independence of the four quadratic responses

Let $\mathcal H$ be the real Hilbert space of even $L^2$ pairs on $\Sigma^0$. Consider the limiting losses at $N=g^0+Z$. At $Z=0$ they vanish. Write $Q_l(Z)$ for their terms quadratic in $Z$, represented by bounded symmetric real operators. The maps are smooth for $Z$ small by the inverse in AF4. For $Q_2$ use the squared norm after projecting both entries off $\operatorname{span} g^0$ (the real span of the two scalar columns). For the other terms use (AF.9) at $N=g^0$ with right sides $-Z_l$ for the Robin solutions or $-Z_1-iZ_2$ for the physical one, and the trace prescriptions of AF4. Indeed at the center $z=0$ and $c$ is the corresponding coordinate vector or the vector $(1,i)^t$. Hence the derivative of the constraint contributes no forcing. These forms are nonnegative. Each has exactly the finite-dimensional kernel of $Q_2$. For the physical far-field form, if the reflected difference vanishes, the outgoing correction is even by Rellich. Its opposite-face data are zero so the trace is zero. In any of the zero-trace tests the Dirichlet gap on $S$ then gives $z=0$, and the equations say precisely that the data are in the column span. The converse is immediate.

We show that every nonzero real linear combination has infinite rank, even after restricting to a subspace given by finitely many real linear conditions. It suffices to prove the assertion on the whole space, since compression to finite codimension changes an operator by finite rank when extended by zero. Take inputs
$$
                Z=(\chi\cos(k\varphi),0)
$$
on an open spherical patch of the **reference** end of radius $R_b$, together with the reflected copy under $J$, at positive distance from the edge. Here $k$ is a large tangential oscillation parameter, unrelated to the physical wave number. Choose $\chi$ smooth real nonzero with compact support away from the reflection plane and use the reflected functions on the copy. Use a smooth real phase with unit surface gradient there, for instance arclength from a spherical pole away from that pole and its antipode. Write $D_\chi=\int\chi^2$ including both patches. We claim
$$
 \begin{split}
 Q_2&= D_\chi/2+O(k^{-\infty}),\\
 Q_1&=\frac{D_\chi}{2k^2}+\frac{D_\chi}{2 R_b k^3}+O(k^{-4}),\\
 Q_3&=\frac{D_\chi}{8k^2}+O(k^{-4}),\qquad Q_4=O(k^{-\infty}).
 \end{split}                                                       \tag{AF.10}
$$
Here arbitrary fixed inverse powers are available in the indicated estimates. For $Q_2$ this follows by integration by parts.

We verify the next two orders in detail to distinguish the genuine whole-space response from the auxiliary one. Work first with a complex packet $A e^{ik\varphi}$, with real amplitude or its complexification. On the layer side take inward distance $r$ from the sphere into $S$. On the other side take distance into the exterior, still called $r$. In each case the normal derivative **out of that side** is $-\partial_r$. Put $\lambda=-1/R_b$ on the layer side and $+1/R_b$ on the exterior side. The operator is
$$
     \partial_r^2+\frac{2\lambda}{1+\lambda r}\partial_r
                   +(1+\lambda r)^{-2}\Delta_{\Sigma^0}+1.
$$
Write $x=kr$ and use $e^{ik\varphi-x}\sum_{m\ge0}k^{-m}P_m(x)$ with polynomial amplitudes, $P_0=A$, $P_m(0)=0$ for $m\ge1$. At each step $\partial_x^2-2\partial_x$ must give a prescribed polynomial, which has a unique such polynomial inverse with zero constant. In particular
$$
         P_1''-2P_1'= 2\lambda(1-x)A
                - i(2\nabla\varphi\cdot\nabla A+\Delta\varphi\, A).
$$
For a polynomial right side $f$, $-P'(0)=\int_0^\infty f(x)e^{-2x}\,dx$. Thus the normal output after removing the packet factor has first terms
$$
          k A+\lambda A/2
                -i(\nabla\varphi\cdot\nabla A+\tfrac12\Delta\varphi\,A)
                +O(k^{-1}).
$$
The negative packet has the opposite imaginary differential term. The transport series may be used through arbitrary fixed order. Indeed all amplitudes are supported on the same compact surface patches. Cut off normally before leaving their regular collar. The cutoff errors are exponentially small and truncation after $m=L$ gives an $L^2$ volume residual bounded by $C_L k^{1/2-L}$ by Taylor's formula for the radial coefficients and integration of polynomials times $e^{-x}$. Additional terms give arbitrarily small residuals.

For the auxiliary test the trace equation uses the first normal map plus $i\,\mathrm{Id}$, up to a finite-rank term whose input pairings on all packets decay faster than any power by smoothness on the chosen patch and integration by parts. For the physical test the required jump is the **sum** of the two outward derivatives, since $T^0$ differentiates into the exterior. Thus the leading operator on amplitudes is multiplication by $k$ or $2k$. Match input $\chi e^{\pm ik\varphi}$ successively by trace packets beginning with $k^{-1}\chi$ or $(2k)^{-1}\chi$, solving each next coefficient by scalar division. At order $k^{-2}$ the real parts of the two trace amplitudes for the respective problems are $-\lambda\chi/2$ (layer value of $\lambda$) and zero (opposite curvatures). The common minus sign of the forcing can be omitted in these squared forms. The sum of the two half packets weighted by $1/2$ represents the cosine. In the squared integral the imaginary corrections do not contribute at order $k^{-3}$, since cross-frequency terms integrate to arbitrary inverse order. The constraint with $g^0$ and all finite-rank terms in the trace energy also cost only arbitrary inverse powers. This proves the constants of (AF.10) for the approximate solutions.

To check the actual errors, use zero finite coefficients $c$ for these approximate responses. The exterior packets are compactly supported and carry zero far field. Their difference from the outgoing exterior solve with the same trace is bounded in truncated energy, weak normal data and far field by a constant times the volume error, by the bounded exterior Dirichlet inverse with zero values and compact sources, and Green's formula. This inverse follows from the same truncated form, Fredholm argument and uniqueness as for the exterior boundary-data problem. The weak residuals of (AF.9), including the two constraints, are then arbitrarily small to the indicated orders by the transport construction. Its fixed bounded inverse gives the true trace estimates and the actual outgoing far-field estimate. This proves (AF.10).

To infer infinite rank one must allow a prospective finite-rank operator to have rough range. For a proposed rank at most $m$, repeat the construction on $m+1$ disjoint subpatch pairs of the same spherical region. For distinct packets the polarized entries of all four forms are $O(k^{-\infty})$ since all the approximate fields and data have disjoint tangential supports, with arbitrarily small errors, and the finite projections on $g^0$ are negligible. For a combination with nonzero $Q_2$ coefficient the constant terms give an invertible diagonal to leading order. Otherwise the $k^{-2}$ and $k^{-3}$ coefficients distinguish the two remaining trace forms, giving invertibility for large $k$ if either coefficient is nonzero. A nonzero multiple of the far-field form alone has infinite rank by its finite-dimensional kernel. This proves the assertion.

## AF6. Exact tracking, including the four rates

Take any prescribed list as in AF1, keeping only independent tests on $\mathcal H$. Use its kernel $\mathcal H_0$, and write $T_l$ for the four compressed symmetric operators of AF5. There exists $Z_*\in\mathcal H_0$ with $T_lZ_*$ linearly independent. Indeed maximize the dimension of their span over vectors $Z_*$. If it is less than four, by a real invertible recombination take the first operators to give an independent list and a remaining operator $T$ to satisfy $TZ_*=0$. At $Z_*+tY$ for $Y\in\mathcal H_0$ and $t\ne0$ small the same first images are independent, so $TY$ belongs to their span. Sending $t$ to zero puts the range of $T$ in a fixed finite-dimensional space, a contradiction.

Choose four directions $Y_i\in\mathcal H_0$ for which the Jacobian of the four quadratic forms at $Z_*$ is invertible, and put $p_l=Q_l(Z_*)>0$. Choose directions $P_b$ dual to the retained observations in $\mathcal H$. Use (AF.2) on this **fixed finite list**, with increments
$$
                     s(Z_*+\textstyle\sum_i x_iY_i)+\sum_b u_bP_b .
                                                                    \tag{AF.11}
$$
The scaled family uses parameters $s,sx_i,u_b$. At the limit the observation discrepancies are exactly $u_b$. With $u=0$ divide the four limiting losses by $s^2$. They extend smoothly to zero with values $Q_l(Z_*+\sum_i x_iY_i)$ by Taylor's formula, since all have zero constant and linear parts. The inverse function theorem therefore gives a smooth solution $x=x(s)$ near zero to the four equalities with quotients $p_l$, $x(0)=0$, and uniformly invertible derivative in $x$ for $0\le s\le s_*$. Choose a fixed sufficiently small $s_*>0$.

For each prescribed finite $n$ use only the compact interval $[s_*2^{-n/2},s_*]$. The actual observations can first be solved equal to those of $g_j$ by small $u=u_j(s,x)$ converging to zero in $C^1$, by (AF.2) and the identity limit derivative. Then by AF4 the four quotients after this substitution converge in $C^1$ on a common small tube about $x(s)$ to the limiting quotients on this interval. Consequently they attain the four exact values $p_l$ at a smooth $x_j(s)$ close in $C^1$ to $x(s)$. For clarity, in both applications use the inverse of the limiting derivative at the central solution and a sufficiently small uniform radius so the Newton map with this fixed linear part is a contraction with constant below $1/2$ and stays in the radius. Uniform $C^1$ convergence and invertibility then give convergence of the derivatives in $s$ by implicit differentiation. Smoothness for each fixed member follows from the actual smooth form and graph dependence. No uniform division by $s^2$ down to zero on the finite rooms was used.

Choose the approximations sufficiently accurate for $n=n_j$ before taking the diagonal member. We may additionally require any finite-order motion bounds as in AF3. The solved parameters and their first derivatives are uniformly bounded by making the stated $C^1$ errors at most one. Using the bounds for the corresponding finite list of chart directions gives precisely the $C^m$ cost in AF1, decreasing the graph tolerances by a fixed constant if needed. This proves (AF.1). In particular the identity and monotonicity hold also for the full radiating experiment; one has not added the decreases of incomparable auxiliary errors. The shape of the velocity and the corrective retuning on the reservoir are accounted for at every parameter.

## AF7. A selectable test against infinite descent

One may choose the U end-cap variant of CU with $m=2$ (or any prescribed $m\ge2$). Use that fixed finite large radius $R_b$ throughout, including the reference in (AF.10). We require only the U version, **without** inserting the Y circles. The only extra observations of AF2 are on separated plane collars **inside** the layer, chosen away from its mouths. They do not affect the initial external reference or any of the exterior convergence and local analytic tolerances required in CU. For each fixed $M$ impose those tolerances at the same steps as in CU and keep the late changes small for (AF.4) as already proved. No subsequent parameter of AF3–AF6 alters any point of the envelope. Hence for each selected envelope **every** matching one-room completion would need $\lambda_m<1$, regardless of the size of the changes or the spectral multiplicity allowed at one. This is impossible with the complete spectral placement on the paths, and also at their anchors. This selection has no extra prescribed nonzero pressure reading at an anchor. In this selection the constants and choices of paths in AF1 are made with the new reference from the start.

This application illustrates the remaining issue. The true four losses can be paid down at a common rate with arbitrarily small total cost over any prescribed finite number of levels. There is no assertion that the accuracy and cost choices for the inverse in AF6 can be made once on a single smooth room for **all** levels. The additional high-index test demonstrates that the quantifier exchange would be false for the indicated choices. The moving supports remain in regular charts, while the passages of the selected starting rooms have no uniform positive clearance and the amplified modal mass is unbounded along the sequence.


# Angular norm for the translated calculation

For integer $s\ge0$ write $A_d^s$ for the space of holomorphic periodic functions on $\Theta_d$ with derivatives through order $s$ continuous and bounded on its closure, real on the real circle when real functions are requested. Use the sum of the uniform norms. This is a Banach algebra. The complex conjugate on the real circle is extended by $f^\#(\theta)=\overline{f(\bar\theta)}$. Take the real Banach space version for real variables. 

## AS2. Constant angular translations of the two problems

Work at the passage from U9 to U10, after fixing one real finite member and the desired starting grade. Constants in the argument may depend on that member, including its physical inverses and frame normalization. Use a smaller signed collar with a buffer inside the one in U8, U10. The supports of the compact negative pulses are well inside it, and the arbitrary smooth joining of the negative wall to the rest of the geometry is outside the support of the translations. There is no translation of the ports or the chamber form constraints.

Write $A_\kappa^j$ for the closed-strip norm of B2, taking derivatives through order $j$. Use it also for the angular variable in the finite mixed graph norms, with the original radial variables real. Outside the translated charts keep the real graph norms. For each fixed $j$ the norm estimates below use a fixed finite number of input derivatives. All statements concern complexification of real pairs and real bilinear formulas. A conjugate appearing on the real circle is continued by $P^\#(\theta)=\overline{P(\bar\theta)}$.

Use the constant translation $\theta\mapsto\theta+\lambda$ in the core, with the radial cutoff of U8 on the fixed flattened charts. For real $\lambda$ this simply reparameterizes the true solutions. For $|\Im\lambda|\le\kappa$ and small real part the pulled-back forms and the solutions have their analytic continuations as in B2 and U8. Choose $\kappa>0$ sufficiently small for those energy inverses. Indeed the displacement changes under this translation are controlled in the form norm by $C|\lambda|$ times fixed low chart norms with one extra derivative. The cutoff terms have the same bound with a fixed collar constant. The inverse is open in this norm. The actual end retuning is computed in the original unshifted real charts. It stays unchanged in the translated systems under real reparameterization, hence under continuation. The same holds for the fixed moment values and the exterior forcing.

Consequently the coefficient estimates E, F1 and K4 hold with $A_\kappa^j$ in the core. In detail, apply the separate zero-side expansion in the exact quadrant chart with translated coefficients. Its transverse leading operator at zero is unchanged, since the translation is constant there. The complex forms are small perturbations in the energy norm, the angular difference quotient estimates are unchanged, and the finite recurrences are complex linear at the step of inversion. The expansion and differentiated remainder estimates hold uniformly on the closed translation rectangle. One can first work on strictly smaller strips with the same estimates, using continuity up to the boundary. For real $\lambda$ the results are the translates of the actual coefficient functions. Holomorphic uniqueness on overlapping angle disks therefore gives precisely their continuation with the claimed bounds. This is the argument of B2 with separate quadrant walls as in U8. The scaled proof of K4 gives the same polynomial dependence on high graph bounds $D$, since the scaled chart remains controlled on the full translation rectangle. A small complex ball of chart variations in these norms gives the quadratic Taylor estimates by the same Cauchy argument as in K4. The angular cutoff need not be analytic as a function of the radial coordinates. No radius of analyticity for a global motion of the reservoir is used.

## AS3. The singular tests on the strip

For the directions of K2, V2 on the fixed U geometry we have, in place of (K.5),
$$
 e^{\kappa|l|}|\widehat{\mathcal E}(l)|
       \le C(1+|l|)^k\delta^{1/3}
                         \|\mathcal V\|_{A_\kappa^{k'}}.            \tag{AS.1}
$$
Here $\mathcal V$ is the list of angular amplitudes and real scalar, $k,k'$ are fixed at the given grade, and $C$ may include polynomial costs in $D$ as in K4. For (K.7) we likewise have
$$
      \|\mathcal E\|_{A_\kappa^j}
                 \le C\delta^{1/3}\|\mathcal V\|_{A_\kappa^{K_j}}.
                                                                  \tag{AS.2}
$$
The principal expression is exactly the same differential expression as K3.

We detail why (AS.1) applies to the actual error, including the bulk term. Amplitude norms through sufficiently many derivatives give
$$
  \sum_m (1+|m|)^q e^{\kappa|m|}|v_m|
                       \le C_q\|v\|_{A_\kappa^{q+2}}
$$
by shifting to the two boundary lines. Thus V2 on the core has the same costs after translation. The real normal speed formula, expressed at the reference parameter $u$, is the variation in the second graph coordinate minus the ratio of the two current coordinate derivatives times the variation in the first. The denominator remains nonzero. In V1 the first coordinate differs from $u$ by flat terms, also for the translated coefficients, and the derivative is one plus flat terms. The model profile can always be kept at the **real reference** parameter $u$, pulling the Laurent and log factors and the Jacobian back to this parameter. Indeed on the physical side of the graph pairing one changes variables to $u$ before applying the moment identities. For a fixed power and log, replacing $s(u)$ by $u$, and $s'(u)$ by one, has a flat error times the corresponding powers and a fixed log bound. This follows from $s(u)/u-1$ being flat and from the power series for the logarithm about one. It is valid on the translated charts with the same finite derivative losses. For $U_*$ in the profile one uses only the unshifted rotational reference. This gives the error integrals of (V.2) and the same finite parts, since the change of lower integration cutoff by a flat amount has no constant term. On the negative side we use the ordinary graph coordinate. No compactly supported smooth dual is being evaluated at a complex radial argument.

The derivative at fixed physical coordinates, expressed on the translated chart, can be defined as the material derivative minus the chart velocity contracted with the physical gradient written in that chart. It obeys the pulled homogeneous equation, with the differentiated boundary data and moment conditions used in G2. For real translations these are ordinary coordinate identities. For complex translations all terms continue holomorphically in each fixed positive-scale problem. Equivalently one can first use smooth motions off the edge and then the cutoff limit of K3. The shifted traces have the $L^2$ bound
$$
        C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_{A_\kappa^{k'}}
$$
by the pressure factor $O(s)$ with $s$ comparable to the real parameter, and by the scaled profiles. The small end change is the physical one, with the bound of V2 and U7, and the remaining tails away from the core have the same rapid bounds. The derivative therefore has the same $L^2$ bulk estimate on the test collar. For clarity, the transposed bordered and radiation inverses in G2 stay bounded on the translation rectangle. The adjoint $H^2$ bound there follows by the same angular energy argument on nested collars. In the remaining two variables the highest transverse matrix differs from the identity by an arbitrarily small amount on a sufficiently small fixed core, uniformly after translation. For zero face traces one uses the quadrant Laplace estimate by odd reflection and absorbs this difference in the second derivative norm. One can justify the absorption first by solving the localized transverse equation with the small second derivative perturbation by a Neumann series in $H^2$ with a mass term. The lower derivatives and the mixed derivatives with the angle are already $L^2$ data by the energy estimates. On an arbitrarily small fixed core the mass can be taken large enough that the nondivergence perturbation, written in divergence form plus first derivatives, has weak uniqueness there after coefficient extension. For example cut off the perturbation outside the larger core, retaining its small supremum and bounded first derivatives, and use the full quadrant with that mass. This identifies the $H^2$ solution with the localized weak one. Derivative costs can be polynomial as in K4. The conormal trace estimate and duality now give the bulk estimate just as for real translations. Complexification does not change the trace or interior-test supports needed here.

To apply the singular Green computation, put the smooth outer cutoff of the test in the fixed flattened chart, one on a slightly smaller chart. The test can be constructed there by pulling the finite homogeneous expressions back and lifting the final trace errors by interpolation in the fixed quadrant. All the required polar factors in the homogeneous expressions extend after translation. The transverse coordinate pair differs from the flattened one by $O(r^2)$ or less with the scaled derivative estimates of E, so the radius, angle and log are given by their local analytic branches near each real direction, including the endpoints. Cutoff and interpolating factors in the fixed chart need no extension. This gives the same $L^2$ residual bound for the test. More explicitly, for real translations extract the constant of the inner cylinder integral in the original physical radius exactly as in K3. It is a finite differential expression in the translated jets and responses. The arm integrals after removal of their finite Laurent and log parts consist of the higher-order products against the velocities, the flat substitution errors above and the outer tail errors. The higher-order products have the same extra power as in K3 by the uniform E remainders. The cutoff, bulk and remaining integrals can all be expressed over the fixed reference chart, with the just proved uniform bounds. The resulting identity of constants and remainders extends by holomorphic uniqueness in the translation, since those remaining integrals are locally uniformly convergent or bounded $L^2$ pairings. This avoids an interpretation of a physical moving cylinder for nonreal angles. The changes in the lift of the test do not affect the constants, since the trace errors are removed beyond the retained degree.

It follows inductively as in K3 that for the error at a translated argument the pairing with a test $\psi(\theta)$ is bounded by $C\delta^{1/3}$ times the amplitude norm and a fixed finite derivative norm of $\psi$. Lower response errors enter after integration by parts against the finite translated coefficients. For the character $e^{-il\theta}$ on the two boundary lines this gives (AS.1). For the restricted high motions of (K.7), the strong bulk argument uses instead the small first derivative of the movement and its angular derivatives. All are bounded with the same powers on the translated chart. The strong argument of K3 therefore gives (AS.2).

## AS4. Finite and infinite seam grades

Here are the quantitative changes to the iteration. They use a single $\kappa$ at every grade on the fixed member.

* Replace each measured supremum error for the seam rows by the supremum in $A_\kappa^0$. At finite angular bandwidth $M$ the maximum estimate for a trigonometric polynomial still gives the factor $e^c$ on increasing the strip from $\kappa$ to $\kappa+c/M$. Apply it separately from each boundary line, and to each fixed derivative. The graph and translation estimates at this slightly larger width used for F6, K4 remain valid: the change from the boundary of the smaller strip costs $O(c)$ times a low norm by the derivative bound with one bandwidth factor. Take $c$ small for the physical inverses. Thus the Fourier tails in (W.6) have the same $C\exp(-c_1(\log N)^2)$ estimate **including** $e^{\kappa|l|}$ in the sum. The retained polynomials and all fixed derivatives cost powers of $N$ on width $\kappa+a/N$. The low pivot conditions concerning scalar functionals are real. The nonvanishing divisions use the low strip closeness to $1+i\cos\theta$ and the continued $\omega/\sin\theta$ condition of W2.
* In W2, J8 and L6 do the finite solves on this enlarged strip. The near-endpoint factors and the subtraction of Taylor coefficients for the regular primitive are bounded there by the same powers of $N$. Indeed the segments from a zero to a nearby point stay in the same strip, the regularized integrands after subtracting the finite Taylor polynomial use only finitely many derivatives, and the primitive formula extends exactly as in (W.4), L3 and B2. The subtracted terms use the original scalar compatibility or the endpoint tests, including the allowed homogeneous terms. On the rest of the strip one continues along bounded paths avoiding the zeros. Cauchy estimates use fractions of the **extra** width $a/N$. All scalar matrices and normalization choices are made on the real circle. This gives the same polynomial bound on width $\kappa+a'/N$ with $a'>0$, hence the truncation at $M=\lceil N(\log N)^2\rceil$ has the same superpolynomial tail on width $\kappa$ as (W.7). No differentiations require decreasing $\kappa$ itself.
* For the true error up to $N'=\lceil N(\log N)^4\rceil$, sum (AS.1) instead of (K.5). The finite angular losses are paid by powers of $N$ **before** choosing $D_0$ in $\delta=N^{-D_0}$. Thus choosing $D_0$ sufficiently large gives the same $C N^{-4}E_*$ linear term as M3. The quadratic estimate follows from AS2 and the finite formulas. Here and below $E_*$ uses the enlarged error norm. The high tails of the new graph use the preceding bandwidth estimate at $M$. This proves the M3 recurrence in the new norms, with the same freedom in fixed inverse-power thresholds. The V3 complex estimates are retained, since summing the absolute angular terms with $e^{\kappa |l|}$ leaves the same allowance for growth $e^{C|l|\sqrt{|u|}}$ in the regularization factors under $M\sqrt\delta\ll1$.

The initial choice at U10 need not assume that the smooth U9 output already has a strip. Choose its V4 finite Gaussian and angular approximations as there. All finite-grade threshold estimates just described can be made uniform for sufficiently small $\kappa$ as long as the prescribed finite input bounds and low margins hold. In particular the primitive and test estimates use only derivatives on the translated rectangles and the extra widths $a/N$, never $1/\kappa$. The core and cutoff are fixed. Take the initial real errors below the required inverse powers at $N_{\rm in}$ with strict margins and all required finite real norms bounded as in V4. Then choose $\kappa$ sufficiently small at this finite starting graph. The same finite bounds and errors hold up to a fixed safety factor on the closed strip by U8 and continuity. Also take $\kappa\sqrt{N_{\rm in}}\le 1$. This retains the finite starting bandwidth argument. The complex meridian sector for the Gaussian reference can be chosen after that approximation, however small its radius must be. The smallness of all later costs with a fixed finite number of derivatives preserves the initial low margins.

For the high-grade passage use N2–N5 in the closed-strip norms. The principal pulse list at the initial exact lower-grade graph is smooth with bounded derivatives of each fixed order on the closed strip by the same regular primitives. The high-pulse motion bounds in (N.4) hold there by the angular coefficient inequality of AS3 and V3, including the summable tails off the core. The real retuning parameters on the disk in (N.4) mean their analytic continuation from the physical parameters, with no translation of the test functionals. The translated systems have the same $O(\epsilon^2)$ material energy change on the core by the proof of N3, since the unperturbed local fields and angular derivatives on the translated charts start in degree two by AS2. The scaled coefficient estimate, Cauchy bound for the nonlinear part and the use of (AS.2) in place of (K.7) give (N.3) in $A_\kappa^j$. The derivative interpolation in N3 still applies: use the real ball in the new norms, the complex-ball polynomial bounds of AS2 and the same real finite differences followed by the complex Cauchy remainder estimates. In particular the second derivative and first derivative bounds of the difference still cost $C\epsilon^{1/6}$ on a smaller ball. No derivative of a singular finite-part limit is assumed.

The initial angular truncations of N4 now converge faster than every fixed power in the chosen finite **strip** norms, by integration by parts on the boundary lines using all fixed derivatives of the previous solution. The negative scalar is truncated only where the common collar is protected, and joined by a fixed cutoff outside the translated support as in U10. On the positive arm keep its global component representation. On the translated collar the high pulse has the polynomial costs before (N.5) with the same powers, since the finite angular lists have the closed-strip bounds. For the high pulse in the additional complex meridian charts the extra angular factor is still bounded by $\exp(C |l|\sqrt{|u|})$ after the strip weights, so (V.3) still suffices. The separated-variable correction (N.7), including the individual low responses, now uses (AS.1) on the strip. All polynomial exponents before the choice of background radial scale are finite and independent of that exponent, as in M3. Thus the N4 recurrence and the N5 final correction apply with the strip retained. At each next grade require all the same summable tolerances in the corresponding fixed strip norms, with successively increasing orders. In particular each fixed derivative is bounded up to the closed strip at every completed all-order solution.



# The unused logarithmic moment on the buried arm alone

## LM1. A fixed-envelope derivative

Use the notation of F1 and K1–K4 for the actual U room. In the chamber $p=-u,\ q=a$ in the scaled coordinates, with polar variables $r,\varphi$ from the $p$ axis towards the $q$ axis. The equation is
$$
   \Delta_{p,q}W+[b^2+(1+(q-p)/\sqrt2)^{-2}
                     (\partial_\theta^2+1/4)]W=0 .
$$
The two walls near the vertex are $q=h(-p,\theta)$ (buried) and $p=-h(q,\theta)$ (exposed), with the fixed first six coefficients of F. In particular their common cubic and quintic coefficients are $-1/4,-b^2/120$. The chamber uses the true normalized real mode pair and $y_m=y_m^Q$ is its free coefficient as in K1, in the notation identifying pairs with one complex coordinate. The superscript $E$ designates the actual fixed exterior calculation. Use a log-free exterior at all orders, as in U. It suffices to hold the exterior geometry fixed. The pressure rows to impose are now simply
$$
                   y_m-y_m^E=0,\qquad m=2,4,6,\ldots              \tag{LM.1}
$$
since the exterior obstruction equations are already solved. In particular $y_m^E=0$ at multiples of four. All corrections in these chapters are on the **buried** side including the retuning. The inequalities on $c=y_2^E$, $\omega=\Im(\bar c c')$ used below are those of W2 and L3, namely $|c|$ and $|\omega/\sin\theta|$ bounded below. Graphs and pairs are $J$-even. A derivative or step uses the same real frequency and the entire even doublet of U, with the odd gap untouched.

Let $F(s,\theta)=\dot h(-s,\theta)$, $s>0$, supported on $\delta<s<2\delta$, with **zero** positive variation. Thus $P=U=F/2$ in (K.6); $F$ here is a graph speed. Use the ordinary real moments $V_i=\int s^{-i}F\,ds$ and the additional real ones
$$
                             D_i=\int s^{-i}\log s\,F\,ds .
$$
The remaining log powers through the required finite order will be zero. Use any needed moment table of K2 with the indicated nonzero entries. The same construction works with nonzero $D_i$: after scaling, prescribe the moments for the powers of $\log t$ by the triangular inverse of the binomial change $\log s=\log\delta+\log t$. At index $i$ the profile costs $O(\delta^{i-1}(1+|\log\delta|)^C)$ times the amplitude. There are no changes of graph jets at zero.

**Theorem LM.** For every even $m\ge8$ the principal variation of the $m$th row of (LM.1), using (L.1) as in K–L, is onto the full pair of smooth even functions **while fixing all preceding rows**. Only the indices $D_{m-6},V_{m-2},V_{m-3},V_m$ are needed. The inverse is real linear with a finite angular derivative cost at each fixed grade, including on small closed complex strips with the stated nonvanishing margins. This is a principal variation with the *actual* errors of (K.5), not a zero-error assertion for the nonlinear variation. A second fact needed below is that the principal responses of these directions below $m$ vanish even **before** (L.1) provided $V_{m-2}$ is chosen as specified below.

## LM2. The singular coefficient at relative order four

Take the singular test of K3 starting with $r^{-m}\sin(m\varphi)\psi(\theta)$. For $m\ge8$ its first possible logarithm is at relative order four. Its log coefficient there is
$$
          L_m r^{4-m}\sin((m-4)\varphi)\psi,\qquad
       L_m=\frac{4}{\pi}\frac{b^2 m(m+2)(m-6)}
                                {120(m-1)(m-3)} .                 \tag{LM.2}
$$
Also $L_6=0$. We give the sign calculation, since the corresponding *regular* exterior coefficient alone does not justify this formula.

Temporarily use degree $\lambda=-m$ with initial angular function $\sin(\lambda\varphi)$, hence the negative of the desired test. Put $k_3=-1/4,k_5=-b^2/120$, $Y=\partial_\theta^2+1/4$ and $L_0=b^2+Y$. The relative first term is absent. At relative two the angular expression is
$$
      -\frac{\sin(\lambda\varphi)}{4(\lambda+1)}L_0\psi
         -\lambda k_3\cos((\lambda+2)\varphi)\psi .
$$
It cancels both traces and uses no free sine. The relative third problem is nonresonant. It has no effect at relative order four. At this order the residual in the first trace after particular inversion equals
$$
 \lambda\left[
      k_5\psi-\frac{k_3 L_0\psi}{2(\lambda+1)(\lambda+3)}
             -\frac{Y\psi}{8(\lambda+1)(\lambda+3)}
         \right]
    =-\frac{b^2\lambda(\lambda-2)(\lambda+6)}
                  {120(\lambda+1)(\lambda+3)}\psi .              \tag{LM.3}
$$
In detail, use the transverse ray variable $p$. The first two degrees give $\lambda k_5\psi-\lambda k_3 L_0\psi/[4(\lambda+1)]$. The cosine from inverting the lower operator on the relative second term gives $\lambda k_3 L_0\psi/[4(\lambda+3)]$. The quadratic part of the lower operator is $3(1-\sin2\varphi)Y/2$ times $r^2$. Its contribution on the ray is
$$
         \frac34\left[\frac1{12(\lambda+1)}-
                        \frac1{4(\lambda+3)}\right]Y\psi
$$
from cosines at $\lambda-2,\lambda+2$. The other terms have zero trace. All the indicated divisors are nonzero also for $\lambda=-6$. If $d$ denotes (LM.3), the opposite residual is $-d\cos((\lambda+4)\pi/2)$ by the relative even parity. Add the harmonic correction with suppressed radial factor $r^{\lambda+4}$,
$$
    -d\cos((\lambda+4)\varphi)
      +\frac{4d}{\pi}\{\log r\sin((\lambda+4)\varphi)
                              +\varphi\cos((\lambda+4)\varphi)\}.
$$
Its traces cancel the two residuals. A free sine can restore the parity convention. Negating the whole expression for the desired leading sign gives (LM.2). In particular the logarithm starts in a definite real scalar multiple of a lower singular test.

The test corrections can be chosen to have exchange parity $\tau_m(-1)^j$ at relative order $j\le6$, $\tau_m=(-1)^{m/2+1}$. Indeed $p\leftrightarrow q$ changes the sign of $q-p$. The two arm coefficients of degree $i$ differ by $(-1)^{i+1}$, and Taylor substitution of each has relative degree $i-1$. Thus the right sides and endpoint traces in each angular problem have the claimed parity, and we may project onto it. At relative five there is no log term since relative one vanishes in the equation and graph corrections. At relative six the log terms are exactly $L_m$ times the relative-two correction of the singular test of order $m-4$, in this parity convention. The log forcing and log traces are obtained by passing the relative-four log through the relative-two equation and graph displacement. The null sine at order $m-6$ has the **opposite** parity, and the forced problem has no kernel in the indicated parity. In particular no squared logarithm is needed at that order. These claims use only negative degrees through $6-m\le-2$.

## LM3. Two transport exponents on one face

Denote the operators of (L.3) at index $m$ by $M_j^m$. The increasing derivatives on the buried ray give the signed terms $-(-1)^j M_j^m(V_{m-j})$ in $(m\pi/2)\dot y_m$ after (L.1), as in (L.2). We need their log analogues at relative four and six. At relative four only the singular test logarithm contributes, by ordinary regular polynomials through six. The result at index $m$ is
$$
                     -L_m\, 2(m-4)y_2 D_{m-4} .                  \tag{LM.4}
$$
This holds before (L.1). At relative six, after (L.1), the regular solution has no log through degree eight. Indeed $d_Q=0$ makes the chamber recurrence through that order the negated reflection of the exterior recurrence, permitting its own sixth free harmonic: that harmonic with cubic graph corrections is compatible at degree eight by the relative-two calculation for a regular degree six. A free eighth harmonic does not affect compatibility. By LM2 the retained log term at relative six gives
$$
                       - L_m M_2^{m-4}(D_{m-6}).                 \tag{LM.5}
$$
The order-two expression also holds for $m-4=4$ by the singular correction of LM2 and regular degree-four term with $d_Q=0$, which give (L.3) directly. Differentiating a log factor itself gives no log, as does the correction in replacing $\log r$ by $\log s$. The log coefficient uses exactly the derivative product of the log coefficients of the test with the regular field, including the metric factors. A regular degree-eight log for $d_Q\ne0$ must be kept before (L.1), but its contribution at the top grade is proportional to this low discrepancy.

Set $D=D_{m-6}$ and
$$
                 V_{m-2}=-\frac{m-6}{m-2} L_{m-2}D .            \tag{LM.6}
$$
In degree $m-2$ this cancels (LM.4) with the parallel leading ordinary moment. $V_{m-3}$ does not enter that row by the missing relative one. All lower rows are untouched: the first log of a test is at least four relative powers down and that of a regular field at least six. For the small tests, the singularity $-2$ has no relative-two resonance at zero because the angular Dirichlet operator there is invertible, and the relative-two calculation for $-4$ is compatible. Thus no lower cylinder term changes in the principal map. These cancellations do not require (L.1).

In the top equation the principal terms after (L.1) are
$$
   -M_0^m(V_m)+ M_3^m(V_{m-3})-M_2^m(V_{m-2})
                                   - L_m M_2^{m-4}(D).          \tag{LM.7}
$$
Project by $\Im(\bar c\,\cdot)$. The parallel term disappears and $M_3^{m,\perp}=-\sqrt2 M_2^{m,\perp}$. By (L.3) and (LM.6), changing variables by an invertible scalar triangular matrix on $(V_{m-3},D)$ gives
$$
      \mathcal L_{\gamma_m} Z_1+\mathcal L_{\gamma_{m-4}} Z_2,\qquad
      \mathcal L_\gamma Z=\omega Z'-\gamma\omega'Z,
              \quad\gamma_k=(k-4)/6 .
$$
Here $L_m\ne0$ for every $m\ge8$. The difference of exponents is $2/3$, so a further constant invertible change gives
$$
                            \omega X'+\omega' Y .                \tag{LM.8}
$$
Given an even right side $f$, interpolate $Y=a+b_1\cos\theta$ so $\omega'Y=f$ at $0,\pi$. Both simple zeros have nonzero derivative. Then $(f-\omega'Y)/\omega$ is smooth odd periodic and has an even periodic primitive $X$. The same formula on a sufficiently small closed complex strip gives bounded estimates through any fixed derivative count using finitely many additional derivatives, by simple division and integration on bounded paths. The prescription is linear, and the remaining parallel component is solved by $V_m$ since $|c|>0$. Thus no high-grade scalar compatibility remains to be supplied by the exposed arm.

## LM4. A single pulsed high row

For $m\ge16$ even let $\mathcal P_\epsilon$ realize the four labels of LM, supported in $\epsilon<s<2\epsilon$, with (LM.6) imposed. Write $\mathfrak b$ for a smooth background, including the frame, $V$ for the three independent amplitudes. Let $\mathcal F_m^I$ denote (LM.1) through degree $m$ on the **retuned actual** doublet. On a sufficiently regular bounded neighborhood as in N3,
$$
  \mathcal F_m^I(\mathfrak b+\mathcal P_\epsilon V)
       =\mathcal F_m^I(\mathfrak b)+(0,\dots,0,\mathcal B_m(\mathfrak b)V)
                                         +O(\epsilon^{1/3}).      \tag{LM.9}
$$
Here $\mathcal B_m$ is the actual top K3 principal expression **before** (L.1), including the factor $2/(m\pi)$, with log moments as above. The estimate is in any fixed output order on choosing sufficiently high finite input orders. It applies as well in translated angular norms as in AS2–3, for strip widths with the stated margins. For small complex perturbations of the two real components use complexification, with $c,\omega$ in the inverse taken from the fixed exterior.

Indeed the smallest radial index is now $m-6$. The energy bound in the strong version (K.7) uses $\epsilon^{m-8}$ times fixed logs instead of $\epsilon^{m-7}$. The nonzero log moments only change the explicit finite part in the arm integral. The remainder and bulk bounds of K3 still give $O(\epsilon^{1/3})$ at first order. For nonlinear terms repeat N3 with the complex scalar disk
$$
             |z|\le c_1\epsilon^{8-m}(1+|\log\epsilon|)^{-C}.
$$
The annular displacement and scaled derivatives are small there as in N3. Its unscaled first derivative is bounded by a small constant. The background local energy in norm on the enlarged annulus is $O(\epsilon^2)$ and the same bound for the increment follows from the form, bordered inverse and retuning estimates. Angular derivatives satisfy the same bounds on nested charts. Extraction therefore gives $C\epsilon^{2-l}(1+|\log\epsilon|)^C$ for the actual coefficient of degree $l\le m$ on this disk. Cauchy bounds at parameter one charge the nonlinear part by
$$
                 C\epsilon^{2m-14-l}(1+|\log\epsilon|)^C
                  \le C\epsilon^{m-14}(1+|\log\epsilon|)^C .
$$
The coefficient extraction and energy estimates use only ellipticity and upper coefficient bounds as in K4, also for the translated problems where the annular shape and its fixed angular derivatives obey the same smallness estimates. In (LM.1) no nonlinear exterior test is formed from the upper rows. The lower principal changes vanish by LM3. This proves (LM.9).

The estimate makes no assertion of good dependence on $m$. In particular (LM.9) alone does not pay for controlling the residual in the open face.


# Restoring all radial grades while fixing the entire outer envelope

## BL1. The problem near the rim

Use LM, the translated angular estimates AS2–3 and the actual two-mode bordered systems of U7. We spell out the hypotheses for using the following local argument. The application verifies them on real materials. Keep the signed graph and coordinates of LM. The positive wall is fixed, giving the same true exterior $Z$, no exterior logarithms, and the real pressure rows $y_l^E$. Use the fixed initial six coefficients on the buried side too, requiring a smooth signed join. The actual complete doublet is retuned by three remote controls. Use two fixed test moments to specify the frame as in U7. The chamber field in coefficient calculations always includes its actual constant normalization as in F1.

On a fixed neighborhood of the rim use a graph and fields with angular continuation to a small closed strip $|\Im\theta|\le\kappa_0$, in all finite orders, in the sense of AS2. Use real symmetry under $J$ and the simple-zero margins on $c,\omega$ in LM1. For directions off that rim neighborhood we also allow four fixed real parameters $v\in\mathbb R^4$, a linear chart for supported buried controls with the retuning included. Write $D_v y$ for their true row derivatives. Additional external parameters $\xi$ in the proof denote choices of the **buried** configuration, never another incident field or a movement of the envelope. One can work on a fixed bounded complex parameter neighborhood of a real compact parameter set. All formulas using two real components are complexified separately in parameters and angular arguments. Use bounds on the chart and the inverse systems there, allowing a decrease of neighborhoods. We require cost bounds only locally about chosen regular doublets. The smallness of angular translations is imposed on the core change used in AS2, not on an unrelated rotation of a large part of the room.

A principal row always includes all smaller responses by the K3 rules. Use (L.1) only for the annular motion part of its derivative. It means replacing the leading two current entries by $y_2=c$, $y_4=0$ in the coefficients, not replacing the measured output. No substitution is made in the four derivative columns $D_v y$.

## BL2. The four scalar tests

For the first three even rows $2,4,6$ use ordinary moment pairs
$$
       (V_2,V_0),\quad (V_4,V_1),\quad (V_6,V_3)
$$
in increasing order. Each pair affects its own and subsequent rows only, since relative one vanishes. Its first entry controls the parallel component through $-2m c V_m$ before division by $m\pi/2$. Its second controls the transverse component by a nonzero constant times
$$
          \mathcal L_\gamma,\qquad
             \gamma=-1/3,\ 0,\ 1/3
$$
respectively. For degree two the term uses $-M_2^2$, directly from (G.8)–(G.9) on one side with the extra fourth harmonic removed by (L.1). For four and six use $M_3^m$ in (L.3). To verify the use at four, relative three of the leading singular test has degree $-1$, with no angular resonance. The three terms $B_+,B_-,B_3$ and their coefficients in L2 apply verbatim: the two divisors at $m=4$ are $1-25,1-9$; adding the $B_3$ term cancels both ray traces. Their derivative at zero has the same ratio $-2$ to the relative-two coefficient of the angular second derivative, before scaling, as in L2. With the regular term of L2 this gives $M_3^{4,\perp}=-\sqrt2 M_2^{4,\perp}$. Real scalar multiples of $cV$ do not enter these tests.

There is one scalar condition at each of $\gamma=-1/3,1/3$ and two at zero. On $(0,\pi)$ solve by
$$
             (|\omega|^{-\gamma}V)'=|\omega|^{-\gamma} f/\omega.
$$
At a simple endpoint write $\omega=x b_0(x)$ in oriented local distance with $b_0$ even nonzero (adjust the derivative sign at $\pi$). The equation reduces by a smooth even multiplier to $xw'-\gamma w=F$. For nonintegral $\gamma$ the regular solution is unique, obtained by dividing the Taylor coefficient of degree $j$ by $j-\gamma$ and integrating the remaining Taylor error with weight $t^{-1-\gamma}$ at $tx$ on $0<t<1$. Agreement at a fixed interior point of the two solutions continued from the ends is one condition. It is nonzero since a forcing of one sign supported strictly inside has nonzero weighted integral. At $\gamma=0$ require $f=0$ at both endpoints and integrate $f/\omega$ with value of the primitive fixed at $\pi/2$. The smooth even periodic extension exists and both endpoint functionals are independent. These operations are bounded in any requested finite order by a higher finite input norm, including on small closed strips. Indeed Taylor subtraction in the endpoint disks and integration along straight segments work with complex arguments, choosing local holomorphic branches of the nonvanishing factors. On the remaining part use bounded paths away from the endpoints. The regular solutions are even at the two ends by the same formulas. This uses only the simple zeros and the indicated strip margins.

At each step extend this solution procedure linearly to arbitrary data by removing fixed smooth even representatives for failures of the conditions. These representatives can be trigonometric polynomials by approximation and finite-dimensional inversion. At the next row first subtract the full K3 principal response to the moments already chosen, including lower-cylinder and arm terms. Record all four removed real coordinates as a linear map $\mathcal D$ on the first three rows (with complexification on the complex parameter neighborhoods). This map has rank four by its block triangular construction, since one can choose each new pair row arbitrarily in the perpendicular direction after prescribing the preceding responses. Its scalar values use only finitely many real derivatives at the given grade, and its coefficients depend continuously in those norms on the actual graph and coefficient data. If $\mathcal D=0$ on a given list of right sides, the procedure solves all three rows exactly in the principal system.

Our only additional rank hypothesis is
$$
       \mathcal D\,(D_v y_2,D_v y_4,D_v y_6)
                  \quad\text{is invertible}.                    \tag{BL.1}
$$
The columns here mean differentiation in the four parameters. First solve for these four directions to remove the four coordinates, subtract their **entire** response, then solve the low triangular system. At every higher even order use LM3 after subtracting all earlier contributions, retaining all needed log powers in the principal formula. The newly added controls have no previous response. This gives a linear right inverse of the complete principal system through any fixed even $m\ge6$. The result does not require that $\mathcal D$ list all possible obstructions for arbitrary choices of the earlier moments. The four displayed tests suffice for the specified choices of primitives.

## BL3. Genuine finite correction

Hereafter $A_\kappa^p$ is the closed-strip norm of AS, using uniform norms through $p$ derivatives. For graphs in the core include real meridian derivatives through the indicated total order, and use real norms off the translated charts. Independent controls $v$ and annular changes use fixed supports or support areas separated from the cutoff of the angular translations. Work uniformly on a slightly enlarged complex neighborhood when parameters $\xi$ are present, obtaining any fixed parameter derivative estimates on a smaller one by Cauchy's formula.

Fix $m$, keeping the inverse hypotheses of U7 and AS and the margins of (BL.1) and LM. There is a finite order $p$ for which the BL2 formal solver $\mathcal R$ maps $A_\kappa^p$ lists to ordinary and log moment labels in $A_\kappa^0$ and four scalars. Indeed there are only finitely many differential operations of K3, LM3 and BL2. Bound the background and four derivative columns in the required finite orders. If these high finite bounds cost powers of some $D\ge2$ and lower margins are fixed, the resulting constants cost at most powers of $D$. Low primitive denominators belong to the fixed exterior and the only new finite matrix denominator is (BL.1). We detail the remaining estimates.

For Fourier number $n$ of the labels implement its moments using K2 as in LM1 at
$$
                           \delta_n=d_1(1+|n|)^{-q} .            \tag{BL.2}
$$
Keep $d_1$ small for the supports. Do not implement the four scalars by annular motions. Write $\mathcal J$ for this total implementation. The annular profile at fixed radial derivative order $j$ costs at most $C_j\delta_n^{-1-j}(1+|\log\delta_n|)^{C_j}$ before its amplitude. For $\kappa'<\kappa$ the full graph cost in any fixed order $r$ is at most $C_r d_1^{-P_r}(\kappa-\kappa')^{-P_r}$ times the zero-order label norm by Fourier summation at fixed $q$. These are genuine smooth changes flat at the seam by absolute convergence with derivatives on smaller strips and the vanishing of each summand on a neighborhood of zero.

For each Fourier input the error after using the K3 principal expression **without** (L.1) satisfies (AS.1), including for nonzero log moments by LM1. The same bulk and arm bounds with powers of logs leave the exponent $1/3$. We use a strengthened output bound with the polynomial factor in $l$ of (AS.1) replaced by $(1+|l|)^{-p-2}$ at the expense of increasing the finite number $k''$ of derivatives on the labels and background. Here are details to avoid a derivative-loss assumption.

Differentiate the weak estimate on the translated circle by rotation, keeping the test fixed. If the weak estimate uses at most $k$ derivatives of its test, take $p+k+2$ additional rotation derivatives, then test on the Fourier character and divide by $|l|^{p+k+2}$ for $l\ne0$. Use the original estimate at zero. These are real translations of the calculation on each boundary line so require no extra width. Their cutoff into the fixed chart is just the change of coordinates of AS2. The rotated coefficients, background solutions and singular test construction have the required extra finite bounds by AS2. The number of derivatives of the fixed test has not changed. Profile derivatives use the same radial estimates times additional angular orders. In particular for the local $L^2$ bound of the Eulerian variation in AS3 one can differentiate its transposition formula in rotation parameters. Hold the local volume input of the adjoint fixed on the pulled chart. The differentiated adjoints stay bounded in local $H^2$ times its $L^2$ norm: first differentiate the weak inverse in energy, then the localized strong equation, whose differentiated smooth second order coefficients acting on a previous $H^2$ adjoint are bounded in $L^2$. Apply the same local estimates with nested collars, inducting through the finitely many derivatives. This applies with the smooth volume density factors and the fixed bordered tests away from the rotations. The conormals of all these adjoints thus obey the $L^2$ bound. The differentiated boundary data of the Eulerian variation retain the $\delta^{1/2}$ estimate times log factors since the differentiated background pressures still vanish linearly. Pairing these data in the differentiated transposition formula gives the same bulk bound for all required derivatives. The arm errors use the differentiated expansion E. Induction in the finite principal extraction then proves the strengthened weak estimate.

Thus for the resulting error operator $\mathcal E$ on labels, with zero error on the four remote columns by using their actual derivatives,
$$
                  \|\mathcal E\|_{A_\kappa^0\to A_\kappa^p}
                   \le C d_1^{1/3}
                         \sum_{n\in\mathbb Z}(1+|n|)^{k''-q/3}.
                                                                    \tag{BL.3}
$$
Indeed the $A_\kappa^{k''}$ norm of an input frequency costs at most $C(1+|n|)^{k''}$ times the full zero-order norm, and one sums the weighted bounds for the output coefficients. Constants have polynomial dependence on the high finite bounds by the same finite estimates and K4. Choose $q>3(k''+2)$ and then $d_1$ sufficiently small for $\|\mathcal E\mathcal R\|<1/2$. We may take $d_1$ a fixed small inverse power of $D$ in the polynomial setting.

For a current discrepancy $e$ through $m$ take
$$
             -\mathcal J\mathcal R(1+\mathcal E\mathcal R)^{-1}e .
                                                                    \tag{BL.4}
$$
The principal response and the error together cancel $e$ except for (L.1). That difference is a finite differential expression containing at least one factor from $y_2-c,y_4$ or their derivatives times the controls or their derivatives. With $E=\|e\|_{A_\kappa^p}$ and $\Delta=\kappa-\kappa'$, the size of the change in any fixed finite norm $r$ at $\kappa'$ is at most $C_r D^{P_r}\Delta^{-P_r} E$, and for sufficiently small increments the next error there is bounded by
$$
                              C D^P\Delta^{-P}E^2.                \tag{BL.5}
$$
Use intermediate strips for extra derivatives of discrepancy and labels. The nonlinear remainder uses the true second derivative estimate in the finite norms of K4 and AS2 for the realized graph changes and four controls. All high powers are in fixed finite bounds.

First fix $p$ from the principal solver, then the differentiated weak estimates of (BL.3), then the finite background orders required for them and the nonlinear remainder through $p$. Choose a working graph order $r$ above those, increasing it for any further desired protection. Estimating the controls in that order by (BL.2) does not demand a new inverse built from higher background norms. Keep a margin in this working norm and in the low chart and pivot neighborhoods. At iteration $i$ take width decreases proportional to $2^{-i}$ with sum less than the available width. The new errors obey $E_{i+1}\le A B^i E_i^2$ and the costs in the protected norm are at most $A B^i E_i$, with $A\le C D^P$ and $B$ fixed after enlargement. The numbers $A B^{i+1}E_i$ decrease at least by squaring. An initial discrepancy below a sufficiently small inverse power of $D$ therefore suffices to keep all margins and to achieve any prescribed small total cost in the protected norms by reducing the threshold further. Any higher fixed order converges by its own estimate on (BL.2) and the double exponential decrease. This proves genuine correction at a fixed grade on a smaller strip. The construction preserves real-even data. For auxiliary holomorphic parameters, all matrix inversions, primitive formulas and the convergent series are holomorphic on the stated parameter neighborhoods, since low denominators from the fixed exterior are fixed functions of angle.

## BL4. Passage between grades

**Theorem BL.** Under BL1 and (BL.1), from exact (LM.1) through any sufficiently high even grade $m_0$ one can impose it through all degrees by buried changes, keeping the same actual exterior, the doublet and its two moment normalizations. Each rim graph change is flat at the edge. To protect prescribed finite orders of closeness, take $m_0$ sufficiently high first. Instead of an exact initial grade one may start with sufficient smallness for BL3 in its indicated finite norms. In a holomorphic family with uniform margins one can retain the parameter dependence on a smaller common neighborhood. Graph costs through the prescribed orders can be arbitrarily small after an exact initial grade. This asserts equality of the entire **jets**, leaving the open-face problem.

Suppose the current exact grade is $m-2$ and $m\ge16$. Begin with smooth angular-analytic background $\mathfrak b_0$. Allocate an arbitrarily small positive strip loss. All constants of this step may depend on this budget and current family. Use unknowns $(\mathfrak b,V)$ consisting of regular graph changes and the four controls about this background, and the high pulse labels. Put
$$
       G_\epsilon=\mathcal F_m^I(\mathfrak b+\mathcal P_\epsilon V),
       \qquad
       G_0=\mathcal F_m^I(\mathfrak b)
                              +(0,\ldots,0,\mathcal B_m(\mathfrak b)V).
$$
Use LM3 at $\mathfrak b_0$ to choose $V_0$ solving $G_0=0$, including the entire current top discrepancy of arbitrary finite size, since $y_2=c,y_4=0$. Use a small part of the width budget to bound needed derivatives. On a sufficiently regular fixed neighborhood of $(\mathfrak b_0,V_0)$ the difference is $O(\epsilon^{1/3})$ by (LM.9) in the required fixed output norms. The same holds for its first derivative on a smaller ball by Cauchy's formula: LM4 applies for small complex perturbations of the regular background and pulse amplitudes in sufficiently many finite orders. Only the pulse is multiplied by the complex scalar in LM4. The background radii do not require bounds on high derivatives **after** the pulse.

At such backgrounds use (BL.4) on grades through $m-2$ of the error of $G_\epsilon$, evaluated with the derivative of the lower part of $G_0$. For the top row compute the full derivative of $G_0$ on that regular change, including the variation of $\mathcal B_m$ multiplying $V$. Subtract it from the desired top change and solve the remainder by LM3 on the amplitude variables using (L.1). There is no amplitude derivative of the lower rows of $G_0$. The extra top derivative costs finitely many further orders. The substitutions contain factors from $y_2-c,y_4$ of size bounded before differentiation by $C(\|G_\epsilon\|_{A_\kappa^p}+\epsilon^{1/3})$, since these are lower entries of $G_0$. Use $p$ covering the lower solver input and intermediate strips for higher derivatives. With $E=\|G_\epsilon\|_{A_\kappa^p}$, the change through the fixed input orders, including those for the derivative estimate of $G_\epsilon-G_0$, costs $C\Delta^{-P}E$ on the narrower strip. Its new error is at most
$$
                  C\Delta^{-P}(E+\epsilon^{1/3})E.               \tag{BL.6}
$$
Indeed use the quadratic estimate for $G_0$, integrate the small derivative for the difference and apply the preceding substitution estimate.

For any **fixed** desired $B_0>0$, (BL.6) reaches $E\le\epsilon^{B_0}$ in a finite number of steps independent of $\epsilon$ for all sufficiently small $\epsilon$. Divide a portion of the width budget evenly among $\lceil4B_0\rceil+4$ iterations. Starting with $E=O(\epsilon^{1/3})$ each gains at least a factor $\epsilon^{1/4}$ for small $\epsilon$. Total change in the protected regular variables is $O_{B_0}(\epsilon^{1/3})$. The finite input orders can include all those needed in a final use of BL3.

Now regard the sum including the pulse as an ordinary smooth background. Its graph bounds in fixed orders cost at most powers of $1/\epsilon$ with exponents independent of the chosen finite iteration count. The translated inverse margins persist by the low-order cost. Condition (BL.1) still has a uniform margin. In fact $\mathcal D$ uses only finitely many low jets and field data for the first three grades and fixed angular derivatives. The graphs have identical jets under the annular changes. The low field coefficients and columns of their four derivatives vary by $o(1)$ by (LM.9) and its differentiated version at the lower grades, and continuity in the regular changes. Higher columns used in BL3 have polynomial bounds from K4. Thus the threshold and cost constants to polish this grade in BL3 involve only fixed powers of $1/\epsilon$. These powers can be fixed **before** choosing $B_0$: they use only the finite orders of BL3 and the pulse size $\epsilon^{m-7}$ times logarithms with a loss of one power per radial derivative. The regular variables are bounded in those orders. Take $B_0$ larger than these powers with strict room and now $\epsilon$ sufficiently small. BL3 on the remaining allocated width makes the enlarged list exact with arbitrarily small polishing cost through the finitely many selected orders.

The pulse itself tends to zero through order $m-8$ by LM1. Thus a step can be arbitrarily small through that order. Allocate summable strip losses leaving positive width. Protect (BL.1), the inverse neighborhoods and the desired finite orders by summable tolerances. The rank test, form controls, translated charts, first three grade estimates and their four derivatives all use a fixed finite number of derivatives independent of the future grade. Choose $m_0$ so the first cost order $m_0+2-8$ covers them. All higher estimates needed for a later step may use that step's current finite bounds, without uniform control across grades. Every fixed order is eventually protected. The same holds uniformly in the auxiliary parameters and then for their derivatives on smaller sets. The graph series converges smoothly preserving joins, envelope and topology in safe charts. The continuous bordered inverse retunes the actual complete doublet; its displacements and parameter derivatives can also be kept as small as prescribed. Each fixed list of exact rows passes to the limit by E and K4. This proves BL.

At an exact sufficiently high initial grade one can also protect a strict tolerance for the pressure in a lower smooth norm on the closed face as in U9. For $L^2$ one needs only the lower DD estimates on the collar and ordinary continuity of the fields. None of the controls changes the incident field or introduces a source.


# A single exterior experiment for all the finite descents

## FA1. The order of quantifiers

**Theorem FA.** Work at $k=1,d=e_z$ with incident coefficient exactly one, and with the one-room geometry, symmetries and four losses of AF1. Use all the smooth physical material requirements of U. One can choose **once**, before specifying any desired number of levels or accuracy,

* one bounded envelope $O$ with one orthogonal circular rim, real analytic on the open exposed faces, with no open rotational patch there, the actual outgoing experiment $Z$ on its exterior and its entire pressure pair $g$ on $\Sigma$,
* one impedance of the four-power prescription, one thin comparison layer $S$, one interior reservoir $\Omega$ and fixed locations of the motion charts,

so that the following statements hold. The exposed wall here includes the entire face outside the rim. No chamber is presupposed on taking the pressure.

1. Let $Z_i$ be **any fixed finite list** of real $J$-even smooth pairs on the closed exposed face, flat on the rim. There are families of finite legal rooms with the common envelope, parameterized by an arbitrary fixed bounded closed real ball of coefficients $\xi$ about zero. The entire eigenspace at one has a real frame whose conormal pair $N$ satisfies
$$
       j_\Gamma^\infty(N-g)=0,\qquad
       N\longrightarrow g+\sum_i \xi_i Z_i
                \quad\text{in every fixed } C^t(\bar\Sigma).       \tag{FA.1}
$$
The jets are **exact for every parameter on every member**, including all angular derivatives. Convergence includes any fixed number of parameter derivatives. For arbitrary $J$-even $L^2$ pairs one has the identical jet assertion and the convergence in full $L^2$. The squared loss $\Psi$ is still computed using the best matrix, not the displayed frame.

2. There are $s_*>0$ and four numbers $p_l>0$ for which (AF.1) holds over **any prescribed finite** interval $[s_*2^{-n/2},s_*]$ with this *same* $O,Z,g,C$. All the jet identities just stated hold throughout the actual descent. Any fixed finite list of real $L^2$ pressure observations as in AF1 can be required exact throughout. The choice of the finite list may precede the choice of $O$ and of the four rates. The anchor for a family is at $\xi=0$, before the choice of initial point of descent. The paths use just buried motions, now also in a rim collar, flat there at the seam. In fixed graph charts the heights from the anchor and the speeds in $s$ can be required below **any** positive tolerance in **any** prescribed finite $C^t$. There is a common geometrically safe open ball for the changes in the charts in a fixed low norm with the indicated join conditions. The cost from any level to the last is bounded by the speed tolerance times $\sqrt{\Phi/p_1}$.

3. All rooms have $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$ with uniform neighboring gaps and both modes even under $J$, no hidden component and a common positive lower bound on the symmetric difference. The frames in (FA.1) have the mass normalization limit (U.13) after multiplication by their small $\alpha\to0$. There is no bounded normalized mass hypothesis. We may further make the CU selection, with any one fixed $m\ge2$ chosen in advance. In that selection no matching room at this envelope can retain the indicated spectral placement. There is no explicitly required nonzero reading of a chamber field in the construction of the anchors.

These quantifiers do not give one starting room supporting all descents. The construction of a finite room depends on the requested accuracy or last level. The exposed pressure in every single formula is computed with the **same** pure wave, with neither a prescribed continuation on the open face nor an extra wave at any stage.

## FA2. Freezing a real envelope and a local target

We explain how to fix the exterior before building the internal passages. Start with U2 including its smooth local target, before any of U3–U10 on actual resonant chambers. Use the two disk pairs of AF2 on the inner side of the thin layer. Keep slack in all depth, separation, chart, web and routing choices of U3–U6 and AF2, and in the lower bound on the layer's first Dirichlet level. In particular we may alter the exposed surface by a small smooth deformation supported in its own collar off the rim and an accompanying signed deformation in a smaller vertex chart. The inner disks and their neighborhoods, collecting and transmitting patches and all other interior objects off that collar can be held fixed. One may initially make these choices on the spherical template and transport the layer by this diffeomorphism. Its first level remains above three by form comparison. The cap balls needed for the fitting and control constructions have strict clearance inside the end. The geometric choices for the layer only require smoothness, depth and freedom to route the web. They do not require that the final exposed end be exactly spherical.

Apply the analytic transfer U10, V1–4 **to the local pair in U2**, not to a resonant chamber. Here and below a fixed finite-hand input to this transfer is available in as high an order as needed, since U2 already gives all orders and the low pivots. Use a sufficiently large initial grade to keep any preassigned finite list of smallness requirements, including proximity to the smooth spherical-ended reference in a high fixed order. We give the details of the changes of hypotheses for this use.

* As in U2, the unchanged artificial data of the local problem are supported away from its corner. Extend the chart change from a fixed small neighborhood of that corner in the local cell and cut it off to zero in a larger one, still away from its data. The actual template and this auxiliary cell need only have identical wall germs. Coercivity on the reference cell, smallness of the form changes and the estimates of U2 apply on real and complex perturbations. Keep the real basis freedom of U2 during this preliminary construction. No remote matrix retuning is needed. The new positive tails in V2 away from the common chart have all required inverse-power smallness on the real supports of this interpolation. For the high pulse the real tail is exponentially small on the fixed interpolation, so that the local energy estimate of N3 is the same as in U2. On the exterior use the actual entire positive arm. The pivots, the high tests and nonlinear passages are thus precisely those of U2 with the approximation and tails of V. The nonrotation witness of V4 is on the positive arm alone.
* Use AS2–4 for this application of V. The translated chart cutoffs lie strictly inside the common core, so that the inverse on the cell has the same estimates as AS2 by coercivity and local regularity, with the arc data unchanged. In AS3 the adjoint is the Dirichlet adjoint of U2, without constraints. The uniform strip at the beginning is chosen **after** the initial finite approximations as in AS4. The initial accuracy for the finite solve follows from the exact smooth solution of U2 through that grade and approximation as in V4. The later steps can then preserve a positive strip and all the low margins. On the positive wall we may work in the parametrized V1 charts: the shift in the meridian coordinate is flat, with all derivatives vanishing at the rim, including throughout the smaller angular strip. The negative wall there uses the ordinary graph. Consequently the angular calculations of AS2–3 are in precisely the charts available after freezing. Where a physical graph is desired the inversion on the positive side is also legitimate: in a smaller positive meridian sector the profile convergence of V3 with the angular weights of AS4 gives the same bounds as on the original sector, after reducing the angular width. The meridian shift is flat there by the regularization factor and Cauchy's formula on a smaller sector. In a disk of radius a small constant times the positive coordinate the inverse of identity plus this shift follows by contraction for sufficiently small coordinate. At the seam the shift has no jet. On the negative side no such inversion is necessary.
* For the optional index selection choose the remote radius first by CU2 and use the fixed analytic belt of CU3 during this transfer. The exterior estimates preceding that step in CU2 are exactly for the U2 smooth template. The belt estimates are for the positive V profiles and remain valid under the stronger angular bounds in AS4, which allow all the same inverse-power and summable tolerances. There are no chamber controls on that belt. The cap criterion CI4 then applies once and for all. No circle insertions of CU4 are called for.

Call the resulting physical local comparison pair $w$, with the final normalization and sign of U2. It solves the homogeneous equation in a neighborhood of the rim inside the fixed layer, with zero values on its two walls. Its conormal agrees to infinite order with the new *true* $g$ by K1. All uses of $c,\omega,y^E$ below refer to that new exterior with the same choice of exterior normalizing matrix as in this transfer. The simple zeros of $\omega$ are protected by the low margins and parity. This freezes $O,S,w$. There is still no global Dirichlet eigenfunction in the argument so far.

## FA3. Securing the four missing scalar columns on the layer

Fix a small radius $a$ of U4. It will be held fixed until an entire approximation to a given accuracy has been made. Compute the BL2 map $\mathcal D$ at $w$ in the coefficient normalization of U7. We claim that we can choose four **fixed** pairs of disk velocities $h^{(j)}$ as in (AF.7) for which
$$
 \big[\mathcal D\, (y_2,y_4,y_6)(W_{h^{(j)}})\big]_{j=1}^4
                      \quad\text{is invertible}.                  \tag{FA.2}
$$
Here the row extraction on the indicated field includes the conversion $-\sqrt{R_c}\,T_b$ and uses the fixed wall jets. It is linear. The $\mathcal D$ used on all four columns is the same. Disk motions in this display designate **limiting Dirichlet data**, not motions on a layer containing the true pair $w$ globally.

First allow arbitrary smooth even **two-component Dirichlet data** on a small annulus of the buried face of $S$, at $\delta<s<2\delta$ in the LM coordinate. The rest of the boundary data are zero and the inverse is that on the layer. For this intermediate test only, set the trace of the converted weighted field on that face equal to a prescribed pair $f$ by dividing by the smooth invertible conversion factor. The free coefficients of this solution are dense in triples of smooth even pairs through any specified finite angular order.

Here are details of this last assertion. Use the chamber singular test of K3 through degree two with fixed cutoffs for each $m=2,4,6$. There is no change in wall jets. The term on the buried face of the Green calculation is now $-f\,\partial_{\nu_{\rm form}}K$ with the form conormal in $ds\,d\theta$ measure. Its leading term is
$$
                       m s^{-m-1}\psi(\theta) f .
$$
Indeed $\varphi$ increases into the room, the buried face is tangent to the positive $p$ ray, and the transverse operator in the chosen scaling is Euclidean. The $s$ coordinate is the graph parameter, not a differently scaled arclength. All subsequent terms have strictly larger integer powers, possibly times logarithms, with differential coefficients on the test. Retain through exponent $-1$. At the inner cylinder, smaller free rows enter by a fixed triangular differential expression exactly as in K3. The contribution removed for the current unknown is $-(m\pi/2)\int\psi y_m$. Prescribe the three ordinary moments of $f$ of indices $3,5,7$ and set all other moments needed here, including all log moments, to zero. Each index $m+1$ first enters its own row with multiplier $2/\pi$ and cannot enter earlier rows. Therefore the principal triangular calculation produces any prescribed smooth triple with fixed smooth moment labels.

By the scaled K2 construction these data are $O(\delta^2(1+|\log\delta|)^C)$ in each required finite angular order, losing one $\delta$ for one meridian derivative. Their lift into a band of thickness comparable with $\delta$ costs $O(\delta^2(1+|\log\delta|)^C)$ in energy by the transverse area bound $O(\delta^2)$. The zero-boundary inverse on $S$ gives this energy bound for the solution. It holds locally with any fixed number of angular derivatives by difference quotients with nested cutoffs as in E, applied after subtracting the lift. The singular residual is square integrable with its smooth coefficient derivatives. Transferring test derivatives in the bulk onto the pulled solution, residual and density factors as in (K.7) thus gives an error tending to zero in any fixed angular order, using one more derivative for uniform bounds. On the arm, terms not retained are bounded by a constant times $s^{-1/2}$ in each fixed order by the finite expansions through degree two of the tests, so their integrals tend to zero too. Earlier errors subsequently meet only finite angular differentiations. This proves the asserted approximation using genuine layer solutions.

Select four triples giving independent scalar outputs by BL2, and take the annulus small enough to keep that rank. On a still smaller vertex collar the four layer solutions are homogeneous with zero boundary data. Their restrictions can be approximated in volume $L^2$ there by solutions with data on the two disk pairs of AF2, using only the volume part of U4. To see that no smoothness at the edge of the target is required here, an annihilator gives the zero-Dirichlet inverse of its volume density. Its derivative is zero at the selected disk. It vanishes on the connected remainder by continuation, so its normal derivative vanishes on the annulus. Green's identity annihilates the target. Use the two disk pairs separately, with the sign of (AF.7), and average for parity. Local energy estimates and E on a smaller collar give convergence of all the required coefficients and their finite derivatives. This proves (FA.2). The smaller collars used only to find the columns need not be the collars used for the primary approximations on $V_a$. The chosen columns have finite bounds on the latter and admit the core translations on a sufficiently small fixed strip by AS2.

## FA4. Simultaneous approximation and scaling of the controls

For a fixed face order $t$ and a strict tolerance use the U4 cutoff between the pressure of $w$ and $g$, denoting the result by $g_a$. Cut the targets $Z_i$ off to zero on $r<2a$ with a transition to their original values by $3a$, calling the results $Z_{i,a}$. The cutoff errors are as small as desired in $C^t$ for sufficiently small $a$ by flatness. Fix such an $a$ and the pivots just proved. Use U4 with target local pair **zero** on $V_a$ and pressure $Z_{i,a}$ on $K_a$, separately by component on the AF2 disk pairs. We obtain finite lists $h_i$ with
$$
        W_{h_i}\to0\text{ in }L^2(V_a),\qquad
        \partial_\nu W_{h_i}\to Z_{i,a}\text{ in } C^t(K_a).        \tag{FA.3}
$$
The norms of the velocities for this approximation need not be bounded. Below an index tending to infinity at fixed $a$ is understood to include a choice of increasingly accurate lists.

For **each fixed list first**, apply U5–6, AF2 before any seam correction, with the local target $w$, remote target $g_a$, and additional targets (AF.3). These passages use the fixed $S$ including the actual new analytic exposed face. Indeed the window and handle arguments use the flat interfaces on the inner face, the interior supports and tests, the layer inverse and local observation estimates. All are on the fixed charts described in FA2. The proof of (U.7) and the half-ball addition in AF2 apply with no change in exposed geometry. We can use increasing $M$ with arbitrarily accurate approximation at each such $M$ and $\alpha M\to0$, where $\alpha$ denotes the aperture multiplier in U6. Use actual graph heights
$$
                  \frac{1}{M}
       \left(\sum_i\xi_i h_i+\sum_{j=1}^4 v_j h^{(j)}\right)       \tag{FA.4}
$$
on the two disk pairs, with all three reservoir parameters retuned. Use the interior moments of U7 with $B=\mathrm{Id}$ throughout. The $v_j$ here are scalar parameters for the four missing columns, unrelated to the Robin solutions. Take parameters in bounded complex balls a little larger than the desired sets, including a fixed neighborhood of $v=0$.

For each fixed list the proof of AF3 up to (AF.8) gives as limits of the continued normalized frames locally in the seam collar, and of their remote pressure on $K_a$, respectively,
$$
 \begin{split}
  &w+\sum_i\xi_i W_{h_i}+\sum_j v_j W_{h^{(j)}},\\
  &g_a+\sum_i\xi_i\partial_\nu W_{h_i}+
             \sum_jv_j\partial_\nu W_{h^{(j)}} .                 \tag{FA.5}
 \end{split}
$$
In the first formula use a collar strictly inside $V_a$, for example $r<9a/10$, with the local energy norm, in the second the $C^t$ norm. Indeed the chamber already has its complete doublet, both gaps, (AF.4), the support convergence of U6 and initial observations tending to the stated $w,g_a$ in the U4 norms. These are the only ingredients concerning its initial fields in the increment proof. Strong local convergence of increments follows from strong mass convergence by a cutoff estimate on the unchanged collar and the remote regularity follows on smooth subpatches. This argument applies on the larger complex balls by the same form inverse proof and limit with fixed local sources in AF3, or by the uniform increment bounds there and holomorphic continuation from the real limits. There is no $C^t$ convergence required across the edge at this intermediate step.

Now take the diagonal after (FA.3), choosing the errors against (FA.5) to tend to zero in the stated norms. We may also require the following.

* The unscaled frames converge to the fixed reservoir frames in the extension sense of (U.13). For each fixed list (AF.6) makes the difference negligible after multiplication by $\alpha$, and we can require this after the new diagonal too. The initial shapes have the support limits, gaps and interior test margins of U6. The charts in (FA.4) and the reservoir corrections tend to zero through any prescribed orders, with all fixed parameter derivatives on smaller balls, by increasing $M$ and decreasing $\alpha$ after fixing the list. Graphs are always kept in a common safe extension with fixed transverse cutoffs.
* On the original fixed smaller half-balls containing the disk control supports, the normalized frames divided by $M$ are uniformly bounded in local energy on the pulled charts for the entire family. This follows by (AF.4), (AF.6), increasing $M$ after fixing the list-dependent constant in (AF.6). Thus a derivative with respect to one of the four $v_j$ retains a bounded energy cost in normalized units on the entire room. Alternatively, subtract the bordered weak equations at $v$ and zero with $\xi$ fixed. The form difference at the disks costs $O(|v|/M)$ against a local $O(M)$ normalized field. The matrix increment is $O(\alpha^2 M|v|)$ in unscaled units by (F.8), uniformly since each of the two factors costs $O(\alpha M)$ on these charts and the derivative inverse is bounded. Retuning thus adds at most $O(\alpha M|v|)$ to the normalized energy cost. The constants are independent of the norms of the increasingly accurate $h_i$.

## FA5. Uniform initial correction on the actual members

At $v=0$ the initial normalized fields converge in local energy to $w$ uniformly in $\xi$ by (FA.3)–(FA.5), including on a fixed complex neighborhood. The column derivatives there have the limits in (FA.2) by Cauchy's formula and E. We detail why the required smallness is also available on a **fixed angular strip**. Choose the translation in a small quadrant neighborhood strictly inside the local convergence collar. The fixed chart there is that of FA2. A real translation with cutoff is a change of coordinates, identical near the artificial outer edge of that neighborhood. On complexifying this change, solve the local transformed DD problem with the unchanged trace on that artificial boundary. Its inverse on zero-boundary fields is coercive for sufficiently small meridian radius by the transverse Poincaré inequality, and stays bounded after small complex translations. For differences use the original local field difference as a lift. Its energy tends to zero, so the translated difference does also. For real shifts this continuation gives exactly the translated original difference. The estimates of E on the translated charts and uniqueness of continuation prove convergence in the required finite strip norms at the rim. This also treats the column derivatives. No estimates on translations of the distant disk velocities are needed. It follows that (BL.1) has a uniform margin on this diagonal, and all required initial errors through a fixed grade tend to zero **at fixed width**.

Here are the remaining uniformity details for BL3. Work with the current charts after (FA.4) as the starting rooms, and use the common quadrant charts on a smaller collar. All estimates on the larger complex balls can be made on slightly smaller ones with a fixed positive buffer.

* The bordered inverse and reservoir derivative inverse stay uniformly bounded since the initial U6 margins hold and the disk and reservoir changes of FA4 are uniformly small in form norm. With the two fixed moments, the unscaled modes on the vertex charts have energy $O(\alpha)$ by (FA.5) and (FA.3). Small changes $H$ supported in these charts consequently satisfy (U.9)–(U.10), with constants uniform for the diagonal and the parameters, by exactly the proof in U7. Translation of the changed chart obeys AS2, with local energy bound by the same fixed lifting argument or by pulling the forms back using the cutoff supported in the small collar. This use of a translation concerns the actual perturbed coefficients and not a Fourier truncation of the remote controls.
* The four parameters can be used together with these changes. Their graph heights have bounded norms, including $1/M$, in every required fixed order. The bounds of FA4 on the disk patches persist by (U.10). Holomorphic variation on the larger parameter balls gives all the fixed derivative bounds on the normalized local fields, including mixed parameter and shape bounds by the local form estimates of U7. The adjoint proof of G2 on the support of the annular motions retains the $\alpha^2$ in the unscaled matrix response as in U7. Thus the bulk and differentiated tests of BL3 are uniform. The fixed finite orders of the graph in all calculations in the vertex charts are controlled by the fixed baseline and the changes there. There is no bound needed on higher derivatives of any remote passage chart.
* The initial normalized pressure on $K_a$ is uniformly bounded by (FA.5) and (FA.3). Its changes with the four columns are bounded in the desired finite orders by (FA.5) on a larger ball. For additional changes on the rim use (U.10) on the unchanged remote charts of $K_a$ and local smooth estimates there. On the vertex collar the normalized field and every fixed finite set of required derivatives of the extracted rows have uniform local bounds by the preceding two paragraphs.

Choose the finite starting grade $m_0$ for BL4 large enough also for the fixed finite face order $t$ in the continuity observation of U9, and for any desired finite graph order. Since $m_0+2-8$ can be arbitrarily large, all those protection requirements can be met. Only then make the initial error small enough for BL3. The constants just established give its threshold uniformly in the approximations at fixed $a$, **even though the sequence of $h_i$ may be unbounded**. The exact initial correction therefore has cost tending to zero in all the fixed protection norms and in $v$, and we can use it holomorphically in $\xi$. Work with even real data and their complexifications. BL4 now applies, separately on each such finite member, to give exact rows in every degree and arbitrarily small further changes in the protected norms. Use a summable choice protecting the same complex parameter neighborhood or leaving a fixed smaller one. The three spectral controls are solved on the actual perturbed graphs. The annular changes are flat at the join. All lower pivots remain in their prescribed neighborhoods. The entire positive wall and the exterior experiment have been untouched.

## FA6. Passage to the pressure and legality

At the endpoint, K1 gives ordinary compatible expansions in all degrees and exact equality of the pressure jets over the whole circle. By (U.10), (FA.3) and (FA.5) the normalized fields approach $w$ in the local energy sense on $r<7a/8$, in corresponding charts. By the continuity observation of U9 they have conormals approaching those of $w$ in $C^t$ on $r\le3a/4$. The same proof works over bounded complex parameter sets by the uniform estimates E and the identical polynomial compatibility equations. On $K_a$ the pressure approaches $g_a+\sum_i \xi_i Z_{i,a}$ by the remote estimates of FA5. Those limits agree in the overlap. All conclusions hold with any prescribed fixed parameter derivatives by Cauchy's formula on smaller sets. Thus we have arbitrary prescribed accuracy at fixed order against the cutoff targets. Sending $a$ to zero with increasing finite orders and accuracy requirements gives (FA.1). For the $L^2$ assertion approximate the desired finite list first by smooth pairs supported in the open face, using parity averaging. All the remaining choices come after that approximation.

The graph costs in this argument can be made as small as desired from the center of the family, including parameter derivatives through any prescribed orders. For the annular changes use a single fixed negative graph coordinate, with the same smaller and smaller supports inside it, measuring **ordinary** derivatives of the graph, not derivatives after magnifying the supports. BL controls these norms. One can also prescribe arbitrarily small heights from the unchanged local template, since the correction estimates include the size at the center. In comparing moving graphs use the very same fixed charts and subtract their scalar height functions. On the chamber supports away from the rim keep the fixed patches and extensions of AF2–3. At the seam a graph displacement flat there and small in $C^1$ is bounded by a small constant times distance to the seam. The two intersecting graphs in a fixed common collar retain the strict order in each half: in the $(x,t)$ notation the wall has $t=x+O(x^2)$ uniformly for the fixed smooth baseline, and the reflected slope is opposite. This argument holds with a small slope error. No new boundary component can appear, as a small graph with these joins deforms continuously through the same ordered charts. One can pull back the room and material in each quadrant by the near-identity boundary charts of V1 with a cutoff to identity before the end of the collar. They have uniformly positive Jacobian. Off the collar the transverse cutoffs are on sets of fixed clearance with no routing. These are common safe neighborhoods independent of the passages. Thus the one-room topology of U, the two complete smooth connected boundaries, material and individual exterior connections and absence of a hidden chamber persist. Symmetric difference stays positive uniformly by keeping, for example, a common interior ball inside the reservoir. All passages have positive but member-dependent clearances. Parity and the full spectral isolation persist by the retuning proof and its form bounds.

The support and mass convergence used in AF4 also persist. Indeed at fixed list these assertions hold before the vertex changes by U6 and AF3. We have retained convergence of the unscaled modes during the diagonal and the remaining changes cost $o(1)$ in energy for those modes by (U.10) after multiplication by $\alpha$. Use the small chart comparison of U10. We can keep support convergence and inclusion of compact interior subsets of $S$ and $\Omega$ by requiring this first for a finite exhaustion to any selected tolerance as in U10. This completes the first assertion of FA.

## FA7. Four exact descents on the one envelope

We specify the finite requirements on the exterior approximation in FA2. They can be imposed **before** all the choices of $a$ and of the actual internal chambers. Use the fixed smooth reference in U2, with its spherical patch and the chosen layer template including the buried disk pairs. Use the optional radius selection here already if required. Use (AF.9) on this layer, with a four-power cutoff in a common geodesic collar and $\epsilon$ sufficiently small as in AF4 with slack in the norm bound. Work with the finitely many desired observation functionals transported on the fixed smooth charts. They can be reduced to independent tests of even pairs. AF5–6 give $Z_*,Y_i,P_b$ there, with invertible four-by-four Jacobian at $Z_*$ and the stated observation constraints. The directions can be taken smooth with compact support in the open face by $L^2$ density. In detail first approximate the dual directions and correct their observation matrix to identity by a small matrix change, then approximate the kernel directions and subtract a linear combination of the new dual directions to enforce the kernel conditions. The Jacobian condition remains strict by continuity.

These **finitely many** conditions on the reference Hessians persist for all sufficiently close choices in FA2. Indeed pull back by the smooth near-identity charts of the template. The fixed-layer forms are continuous in bounded operator norm, including the exterior forms by the truncated exterior inverse proof of U11. The exterior pressure is continuous in $L^2$ by E near the seam and ordinary estimates off it. The distance powers with a smooth cutoff in a common collar vary continuously in $L^2$ by continuous dependence of the short geodesics, or the smooth collar charts there. Hence the bounded inverses and the four quadratic responses of AF4–5 on the finite list vary continuously, including the far fields by the exterior representation. Face density factors are retained. We transport the functionals by pullback of pairs, so dual and kernel conditions persist. This proves the assertion about finite requirements, without requiring an analytic nonspherical face to contain an exactly spherical patch. Fix the envelope thus obtained and take $p_l$ to be the values of the four limiting quadratic forms at the transported $Z_*$ on **this** envelope. They remain positive.

Use (FA.1) on the finite list in (AF.11) and restrict the parameters to a small ball of independent limiting columns. The limiting four full experiments are exactly those of AF4. For clarity about one change, the buried vertex charts can now vary. They are small through all fixed necessary finite orders and equal to identity on $\Sigma$ in the choice of parameterization there. In particular the exposed trace spaces and their zero extensions are fixed. A collar for the trace and for compactness can be taken by pulling back the small vertex chart extension and using the unchanged remote collar. The interior forms differ by $o(1)$ in energy operator norm from those in the initial rooms, as do their fixed parameter derivatives of positive order from zero. The interior mass projections vary with the same smallness by FA4–6 and the Gram inverse. Thus in the compactness argument of AF4 one can pull the tests and solutions back first. The additional form errors tend to zero on bounded energies, and the constraint conormals converge by (FA.1). The convergence and inverse proof of AF4 applies including parameter derivatives. This uses actual Cauchy transmission for $X_3,X_4$ with the outgoing exterior operator, which is unchanged.

Finally apply the contraction and finite-interval argument of AF6 to these families. It gives the four exact equalities and the requested exact observations. The graph speed and height tolerances are available by the parameter derivative bounds and the uniformly bounded solved functions and first derivatives on each prescribed interval. The slope in level time, when $s$ runs down with unit speed, is $-2p_l s$. Integrating the graph speed gives the cost stated in FA1 through the last level. All jets survive substitution of the solved parameters, since they hold on the entire family. This proves FA.

The loss of uniformity is genuine. Even if $m=2$ in the optional cap choice, a completion would require $\lambda_2<1$. No smooth safe limit of this family **retaining the doublet with the same count below it** can give a completion at this choice of exterior. The proof of finite descent at that envelope never required such a limit. At each new accuracy it permitted a new set of internal passages before beginning the descent.


# A real physical jet and the full resonant pair on one fixed envelope

## HA1. Simultaneous result

Work in the units, symmetries and one-room geometry of U, AF and FA. The incident wave throughout is $e^{iz_{\rm phys}}$. Use the signs for $\Sigma$ and the normalized frame of (U.8) with $B=\mathrm{Id}$. Write $U_A$ for the unique actual total field of the single smooth material $A$, $Z$ for the total field of the union envelope $O$, and $g$ for the two real conormals of $Z$ on $\Sigma$. In particular the physical solution of $A$ is **not** obtained by declaring its trace on $\Sigma$ to be zero.

**Theorem HA.** There are a single fixed $O$ as in FA2, a constant $|\eta|=1$, and a sequence of finite legal rooms $Q_j$ such that all of U1 holds on this same envelope and additionally
$$
 j_\Gamma^\infty\Re(\eta U_{A_j})=
 j_\Gamma^\infty\Re(\eta Z)
 \quad\text{on the entire circle }\Gamma .                         \tag{HA.1}
$$
The left side consists of ordinary fluid-side derivatives at the smooth complete wall of $A_j$. The right side is taken from the actual unbounded exterior using its log-free expansion. In particular all (PI.3), the real BG2 conditions, hold at **every** angle. Simultaneously, on each of these very chambers the complete Dirichlet pair at
$\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$
has exact pressure jets of **both** components of $g$, with pressure error tending to zero in every fixed smooth norm on the closed face. All angular data near the rim can be taken analytic in a positive, member-dependent strip. One can make the CU selection of FA2. There is no assumption of an arbitrary auxiliary illumination.

The claim about the single-material field is an exact statement for a fixed real projection. It does not give the orthogonal projection. Neither (HA.1) nor the pair of conormal jet identities gives equality of pressures on an open face. We use FA2 for the fixed positive arm and local comparison, FA4 and AF2–4 for the initial approximations and the limiting transmission system. We do not assume that the correction of FA preserves (HA.1).

## HA2. Equations and a choice of real projection

Choose $b>0$ sufficiently small in U2 and FA2. In LM1 coordinates $p=-u,\ q=a,\ p+iq=re^{i\varphi}$, put
$$
 R_c=1+(q-p)/\sqrt2,\quad Y=\partial_\theta^2+1/4,\quad
 L=\partial_p^2+\partial_q^2+b^2+R_c^{-2}Y .
$$
Use the fixed normalizing matrix $T_b$ of U in (U.8) and write $c=(c_1,c_2)$ for the two components of $y_2^E$. We take $c_1>0$, available from the proximity to the positive zeroth angular component in F3, U2 and FA2. Write $\omega=c_1c_2'-c_2c_1'$ and $\mu_0=c_2/c_1$. In particular $\mu_0'=\omega/c_1^2$ has just the two simple zeros $0,\pi$, with these nonvanishing margins on a sufficiently small complex strip. Use the first row of $T_b$ to specify $\Re(\eta\,\cdot)$ after dividing by its positive Euclidean length.

Use the chamber pair $W_Q$ of (U.8) and the scalar
$$
 W_A=-\sqrt{R_c}\,[T_b(\Re U_A,\Im U_A)^{\mathsf T}]_1 .
$$
The chamber has the two walls of LM1. The smooth exterior of $A$ fills the local half space above $q=h(-p,\theta)$, for **both** signs of $p$. These are weighted solutions of $L=0$ on their respective sides. The polynomial data
$$
                       P(p,q)=-W_E(-p,q)
$$
mean the formal series of the actual $W_E$, not its continuation. By K1 they satisfy both wall conditions order by order and the same equation. The leading term is $2cpq$, there is no degree three, and the fourth sine vanishes. All series computations in this proof use finite orders at a time.

Use all chamber rows of LM1. In addition at **each** integer degree $m\ge1$ require
$$
               y_m^A=y_m(P_1),                                  \tag{HA.2}
$$
where $y_m^A$ is the coefficient of $r^m\sin(m\varphi)$ in the ordinary homogeneous Taylor polynomial of $W_A$. Solely in (HA.2) and in the physical estimates a subscript 1 on a field denotes the first real component. In a smooth half space the difference at the first disagreeing degree is harmonic and vanishes on the tangent line. Thus (HA.2) is exactly (HA.1), including the apex gradients. The target rows imply (PI.3) because the exterior is reflection-even, the weighting is even in $x$, and one may differentiate the expansion to any fixed order. For the chamber pair the implication to pressure jets is K1. Only the buried arm will move near the seam, flat there, so the target series and the graph jets are fixed.

## HA3. Green coordinates for the simultaneous rows

We use triangular coordinates on the right sides of the row equations. For each chamber row take the singular test of K3, leading with $r^{-m}\sin(m\varphi)\psi(\theta)$, where $\psi$ is a scalar even angular test. For $A$ use the same leading term on the half space as constructed in HB1 below. The constants from the inner cylinder in K3 give a fixed triangular differential change of rows. Indeed graph jets are unchanged, solutions satisfy the homogeneous local equation, and the diagonal constants are $m\pi/2$ in the quadrant and $m\pi$ on the half plane. Only lower order coefficients and finitely many of their angular derivatives enter the rest of each row. We absorb the whole triangular change, the common sign of the arm variation and a factor two so that the singular face contribution in these new coordinates is
$$
 \frac12\int F(s,\theta)\,
  (1+f_s^2+R_c^{-2}f_\theta^2)\,\partial_q W\,\partial_q K_m[\psi]
                                                       \,ds\,d\theta ,
 \qquad f(s,\theta)=h(-s,\theta),\quad q=f(s,\theta),             \tag{HA.3}
$$
where $F$ is the variation of $f$ and $s=p>0$. This follows from the Eulerian boundary value $-F\partial_q W$ on the buried wall, as in (K.6). Unchanged boundary portions do not enter. Bulk and remote terms are treated in HE. The triangular change is independent of all buried controls because it uses fixed jets. Hence the new discrepancy rows vanish if and only if the original ones do through the given degree.

Let $G$ be the Taylor polynomial through degree 60 of
$$
       (1+f_s^2+R_c^{-2}f_\theta^2)\,\partial_q P_1(s,f)/(2s) .
$$
It is uniformly positive on a small collar and has a reciprocal on a smaller fixed angular strip since $G(0,\theta)=c_1$. Our labels are moments of $GF$,
$$
 V_i=\int s^{-i}GF\,ds,\quad D_i=\int s^{-i}\log s\,GF\,ds,\quad
 E_i=\int s^{-i}\log^2 s\,GF\,ds,\quad
 H_{j,k}=\int s^j\log^k s\,GF\,ds.                               \tag{HA.4}
$$
The indices can have either sign. Only labels explicitly used will be nonzero. Through any finite even grade $n\ge40$ retain every power in the products after dividing by $G$ from $s^{-n-1}$ through $s^{17}$ and all needed log powers. Use K2 with signed integer indices and the binomial triangular change in LM1, dividing the total profile by $G$. The largest size at $\delta<s<2\delta$ is $C\delta^{-18}(1+|\log\delta|)^C$ times the label norms. Scaled radial derivatives and fixed angular derivatives obey the same estimate with the corresponding angular norms. These large velocities are for a linear inverse only.

At the target the singular contribution to (HA.3) through the indicated orders for the low rows $m\le 10$ uses exactly
$$
           s\partial_q K_m[\psi]\quad(A),\qquad
           s\partial_q K_m[\psi]\,(1,\mu(s))\quad(Q),\qquad
             \mu(s)=\frac{\partial_q P_2(s,f)}{\partial_q P_1(s,f)}
                        =\mu_0+O(s^2).                           \tag{HA.5}
$$
All statements about differential operators on the test $\psi$ are interpreted by transposition with respect to $d\theta$ when acting on a label. In the finite principal solver replace free coefficients of the regular fields through degree 32 by their target values, recomputing their expansions from the fixed graph. Higher free coefficients are retained as measured. This covers all regular coefficients through degree $m+19$ needed for (HA.5). The replacement is used only in forming the inverse, as in BL1. HB–HD calculate this principal system. HE proves the error estimates for using it, including the regular parts of the transposed global inverses.


# Logarithmic rows for one smooth wall and one chamber

## HB1. A half-plane singular test without repeated logs

Continue with HA. Write $z=p+iq$. Starting with $r^{-m}\sin(m\varphi)$ times $\psi$, the half-plane test through any fixed finite order is a sum of

* ordinary Laurent terms $z^i\bar z^j$ with at most one exponent negative,
* polynomials of **positive** degree times $\log z$ or $\log\bar z$, with arguments chosen continuously across the open half space.

Here and below each coefficient is a finite angular differential operator on $\psi$. For the induction, invert $4\partial_z\partial_{\bar z}$ term by term on the source from lower orders. One exponent $-1$ in the source yields a log with positive degree after integration. The two exponents cannot both be $-1$, and integration of a polynomial times one log requires no higher logarithm. On the signed graph $z=p+i h(-p,\theta)$ write
$$
             \log z=\log|p|+i\pi\,\mathbf1_{p<0}
                              +\log(1+i h(-p,\theta)/p)
$$
and use the conjugate formula for $\log\bar z$. The last terms have ordinary signed Taylor series. At degree $d>0$ first cancel the two log coefficients **separately** by harmonic multiples of $z^d\log z,\bar z^d\log\bar z$. This eliminates the argument jump too. Every remaining ordinary Laurent trace on the two rays has just one signed coefficient at a given degree. At nonzero degree $d$ remove it by a cosine of that degree, at zero by the constant. At negative degrees keep freedom to add sine multiples. All constructions can be real on real arguments. Truncating far enough and lifting the final trace errors as in K3 gives a test with zero traces and residual vanishing to any preassigned finite order, also after prescribed derivatives. In particular **there is no log through degree zero and no squared log at any degree**.

## HB2. Coincidences through degree zero

For the chamber singular tests $m=2,4,6$ choose the LM2 exchange parity $\tau_m(-1)^j$ at relative order $j$, where $\tau_m=(-1)^{m/2+1}$. In fact this choice works to all orders in the signed Taylor graph. At degree $i$ the coefficients of $q=h(-p)$ and $p=-h(q)$ have ratio $(-1)^{i+1}$, the relative order of that substitution is $i-1$, and the potential has the same alternating parity. At each stage the angular problem can thus be projected to the claimed parity. The relative first correction is zero.

There is no chamber log at a nonpositive degree in these three tests. At negative degrees the only possible even corrections are relative two, compatible by LM2, and relative four for $m=6$, compatible by $L_6=0$. At degree zero the angular Dirichlet problem is invertible, and no earlier logarithm occurs. For $m=2,6$ the zero-degree coefficient requires **no term linear in** $\varphi$. Indeed a particular inversion to this degree is Laurent by HB1, since a forced log needs positive degree. It may be projected to the exchange parity, which at zero here is symmetric. The remaining endpoint data agree and a constant suffices. For $m=4$ we make no corresponding assertion about $\varphi$.

Consequently for $m=2,6$ we take the half-plane and chamber tests **identical through degree zero**. To see this directly, a Laurent coefficient matching on the positive $p$ ray has the correct trace also across the negative $p$ ray, by signed substitution. At each negative degree the possible sine difference is free in the half plane. At zero the constant is fixed and the chamber uses no $\varphi$ term. For $m=4$ the same choice is available through degree $-1$. These are choices of triangular coordinates in HA3.

## HB3. The first half-plane logarithm for $m=2,6$

Let $A_m$ denote the operator multiplying $s\log s$ in $s\partial_q K_m^A[\psi]$ on the buried ray. With $\lambda=\sqrt2/4$, its highest differential terms are
$$
                  A_2\sim-\lambda Y,\qquad
                  A_6\sim-\lambda Y^3/640 .                     \tag{HB.1}
$$
Here $\sim$ means equality modulo strictly lower angular order. We supply the calculation because a free choice of the lower pole strengths would not suffice in this comparison.

At relative degree $j$ the angular order is at most $j$, and is even in its top possible power count $2\lfloor j/2\rfloor$ for terms obtained before differentiating coefficients. Each potential use adds at least two relative degrees and at most two angular derivatives. Geometry substitutions cost at least two degrees and add no derivatives. The only way to get order $m$ at relative degree $m+1$ is therefore to use the constant $Y$ and **one** insertion of $\sqrt2(p-q)Y$. Through degree zero the lower sine choices are determined by imposing the quadrant traces, with zero free quadrant sine at resonances of permitted parity unless a particular convention is specified. For the calculation at top order take at all negative-degree recursions the convention of direct Laurent inversion followed by harmonic trace correction, leaving no extra free quadrant sine in a compatible step. This convention commutes with exchange after projection. An extra free even sine would itself obey the same estimate at lower pole order. No odd sine is free in the quadrant.

The $q$ term gives no such logarithm. Under $p\mapsto-p$ it retains the antisymmetry of the initial even sine in the flat half plane. Hence the $q$-perturbed Laurent solution can be antisymmetric, imposing the second quadrant trace automatically through zero, and the first log harmonic of degree one is symmetric. For the $p$ term use the first variation of the conformal change $z\mapsto z+\lambda z^2$, whose squared derivative has linear part $1+\sqrt2 p$. Terms with two or more powers of the deformation are irrelevant here. For a flat pole of order $d$ the radial coefficients before resonance are
$$
 R_d(r)=\sum_{h=0}^{d-1}
          \frac{(d-h-1)!}{4^h h!(d-1)!}\,Y^h r^{2h},
 \qquad r^{-d}R_d(r)\sin(d\varphi),                              \tag{HB.2}
$$
by direct inversion. The composed pole of even order $m$ has first-variation trace
$\lambda m(-1)^{m/2}r^{1-m}R_m(r)$ on the positive $q$ axis through zero, since the radial change vanishes there. Add the following odd flat poles to cancel the negative powers on that axis:
$$
 2\lambda K_1\quad(m=2),\qquad
 6\lambda K_5+\frac{6\lambda Y}{80}K_3+
                   \frac{\lambda Y^2}{320}K_1\quad(m=6).
$$
For the latter the successive traces use $\sin(d\pi/2)=1,-1,1$ for $d=5,3,1$, and the coefficients follow from (HB.2). The actual unperturbed and first-variation terms solve the two-ray recursion to the required orders. The linear term alone need not have exchange parity, but its sum with the $q$ term does by uniqueness at the odd degrees in question. Only $K_1$ supplies a degree-one logarithm, with coefficient $-Y/2$ times $r\sin\varphi$. This proves (HB.1).

## HB4. Positive quadratic and cubic logarithms from the chamber poles

Use again $m=2,4,6$. At positive degrees in the chamber tests let $C_j^m$ for $j=2,4,6$ denote the free sine coefficients of the **first log** at degree $j$, as operators on $\psi$. There is no log at degree one by invertibility. There are no squared logs through degree six. Indeed the regular sine of degree two meets its next possible resonance at four compatibly by the relative-two calculation, and at six by (LM.3) with exponent $2$. The degree four sine meets six compatibly. Thus the log coefficients to these degrees are regular Dirichlet polynomials with their free coefficients. For this last statement the coefficient of the highest log solves the regular homogeneous recurrence, and the compatible recursions admit polynomial solutions. More explicitly the transverse Laplacian maps homogeneous polynomials of degree $n$ onto those of degree $n-2$ by monomial inversion, and two harmonic traces solve the remaining two endpoints whenever the odd system is invertible or the even compatibility holds. By parity
$$
              C_4^2=C_4^6=C_2^4=C_6^4=0.                         \tag{HB.3}
$$

The operator $C_m^m$ has angular order $2m$ with principal part
$$
                  -\frac{Y^m}{2m\,4^{m-1}((m-1)!)^2}.           \tag{HB.4}
$$
Indeed the maximal order comes from the flat constant potential alone. Its chain is (HB.2) up to the last step and the radial resonance divisor there is $2m$. For $C_j^m$ with $j\ne m$ the order is at most $m+j-2$. At the possible order $m+j$ the flat sine remains at angular frequency $m$ in $\varphi$, orthogonal to the other even sine, including after its own radial log starts. Lower potential powers and the walls cannot give this order. In this calculation choose zero extra free sine in the flat angular inversion and use orthogonal sine extraction for particular solutions at any stage where a nonpolynomial term occurs. This is consistent with the Laurent choice for nonpositive degrees, and with K1 for the regular polynomial log coefficients.

For $m=2,6$ put
$$
                 B_m\psi=T_{10}(C_2^m\psi,C_6^m\psi),             \tag{HB.5}
$$
using the regular **scaled** exterior polynomial trace and the free-sine convention. No log assumption on the singular test is being extended. The coefficient of $\log r$ in the chamber test from degree two up to the first repeated-log obstruction is a regular polynomial chain, with zero fourth sine. It is the negated reflection of the formal exterior chain with these two free coefficients, by the proof of K1. Thus the regular obstruction at ten is precisely (HB.5), with the common nonzero reflection sign if computed on the opposite ray. The degree-eight equation for this chain is compatible by parity and reflection.

The two principal coefficients $b_2,b_6$ in
$$
 B_2=b_2\partial_\theta^8+\text{lower orders},\qquad
 B_6=b_6\partial_\theta^{12}+\text{lower orders}
$$
are constants satisfying
$$
     b_2\longrightarrow-\frac{1}{16\cdot32\cdot405},\qquad
     b_6\ne0,\quad b_6=O(b^2),\qquad
     b_6-b_2/640\ne0                                             \tag{HB.6}
$$
for sufficiently small fixed $b>0$. Here is a check on the convention. In the ten-trace formula of T, with $B=b^2$, the center coefficient $A$ is the second sine and the center coefficient $L$ at six is minus the sixth sine plus an operator of order at most four on $A$ with bounded constant coefficients as $b\to0$. This follows by recurrence through six with the fixed low wall jets. In $32T_{10}$ the coefficient of $A''''$ is $1/405+2B/567$ and that of $L$ is $-128B/105$. All high wall jet terms use at most two derivatives of $A$. The direct sixth sine coefficient thus equals $4B/105$, in agreement with (K.2). Combine with (HB.4) and the off-diagonal order bounds. In particular the strict separation in (HB.6) does not require uniform estimates on high wall jets as $b\to0$.

We describe the highest powers of logs needed in the face products. For $k=2,3$ we have the following facts.

* In the $m=4$ test the first possible $(\log r)^k$ is at degree $4k$ with coefficient a nonzero numerical multiple (depending also on $b$) of $C_4^4\psi$ times the ordinary sine harmonic of that degree.
* In the two tests $m=2,6$ the first possible $(\log r)^k$ is at degree $4k+2$ with coefficient a common nonzero multiple of $B_m\psi$ times the sine harmonic of that degree.
* A regular chamber correction with homogeneous walls, having no pole, has first possible $(\log r)^k$ at degree $4k+4$ for $k\ge1$ through these orders.
* In each of these statements the next relative degree one is absent. The relative degrees two and three of the leading log power are the usual regular correction chain from that sine, with zero new free sine at relative two in the pole tests by exchange parity.

To verify the assertions, the obstruction for a regular sine at even $d\ge4$ four degrees later has nonzero factor
$$
             -b^2d(d-2)(d+6)/(120(d+1)(d+3))
$$
on the first ray by (LM.3), valid also for multiples of four by the same trace calculation with the opposite trace sign determined by $\cos((d+4)\pi/2)$. At the next resonance a polynomial in $\log r$ gains at most one in degree, and its new top coefficient is the corresponding linear-log multiplier divided by the new log power. This follows by substituting $r^n v(\log r)$ into the angular equation, whose radial part adds $2nv'+v''$ at degree $n$. The relative-two contribution is compatible, relative one is absent, and at odd positive degrees there is no resonance. This proves the assertions successively from (HB.3), (HB.5), and from the regular chain starting with a free sine at four in the pole-free case. A possible added free sine two orders after the first repeated-log harmonic in the pole tests would have the wrong exchange parity. For a regular correction with no imposed parity, only the first possible degree and the absence of relative one are needed. The argument applies to an inhomogeneous residual vanishing to sufficiently high finite order as well.



# Low angular inversion for the simultaneous system

## HC1. Independent shared two-component inputs to the repeated logs

Use HA.5 and first consider the four labels
$$
        H_{4k+2,k},\quad H_{4k+5,k}\qquad (k=2,3).
$$
In rows $m=2,6$ of the chamber they realize the **common** arbitrary input pair $P^b=(P^b_1,P^b_2)$ by
$$
                           B_m^*P^b.                              \tag{HC.1}
$$
The star here is formal transpose on the real circle. In row four there are known additional terms. The four labels
$$
        H_{4k,k},\quad H_{4k+3,k}\qquad (k=2,3)
$$
then give $(C_4^4)^*P^a$ for an arbitrary pair in that row, without affecting the other two rows. All eight labels are invisible to **every** half-space row, by HB1. We prove the assertion in detail.

For either group take $d$ to be the first degree $4k+2$ or $4k$ in HB4, and denote its nonzero scalar multiplier by $\sigma_k$, leaving out $B_m$ or $C_4^4$. The label of index $j=d$ gives $\sigma_k d(1,\mu_0)H_{d,k}$. At $j=d+3$ take the regular correction through relative three in HB4. The common input pair before the operator transpose is the increasing derivative product in L2 with pole index $-d$, the leading test negated to yield $\sin(d\varphi)$, and the odd relative sign reversed for the chamber. Indeed the relative-two and three equations and endpoint solution in L2 use only the two radial divisors there and the odd angular inverse. Those divisors are nonzero for $-d$ and the even-integer endpoint trigonometric identities still hold. The parity convention at relative two is the same. The reciprocal of $G$ changes the product at relative three only by division by $c_1$ and known parallel terms since there is no relative one. Thus, under projection $D\mapsto c_1D_2-c_2D_1$, the relative-three label gives a nonzero constant multiple of
$$
          \omega (H_{d+3,k}/c_1)'
                      +\frac{d+4}{6}\omega'(H_{d+3,k}/c_1) .     \tag{HC.2}
$$
Here the projection is applied **before** $B_m^*$ or $(C_4^4)^*$. The two distinct $d$ give (LM.8), solved by endpoint interpolation and one primitive as in LM3, then one leading label supplies the parallel input. This proves the asserted arbitrariness with bounds by finitely many derivatives on closed strips. The second group does not enter (HC.1) because its indices are below $4k+2$ or just one above it. In the other direction all extra terms in the fourth row are retained.

These calculations use only the displayed log powers at the indicated orders. A higher log in the same branch cannot yet occur through relative three, and $\log(r/s)=O(s^4)$ on this wall. Differentiating a log itself only lowers its power. The pole-free part of a chamber test is excluded by the last two bullets of HB4: the two larger indices in use around $4k+4$ are $4k+3$ and $4k+5$, and the multiplier in (HA.5) has no relative one. The presence of the latter gap is necessary for (HC.1).

## HC2. Real components at two and six

Use $V_1,\ldots,V_6$ successively to satisfy the six real half-space equations. These ordinary moments enter triangularly with nonzero diagonal $m$ by (HA.5). Leave $V_0$ free and include also $D_{-1}=H_{1,1}$ as a parameter in this solve. No other moment is used at this point except the two groups in HC1. The unknowns here are smooth even functions. Since the two chamber poles $m=2,6$ agree with their half-space counterparts through degree zero, subtract the corresponding half-space rows from the first chamber components. The ordinary moments cancel identically. The chamber test has no degree-one log, and the remaining pair of equations is
$$
               -A_m^*D_{-1}+B_m^* P^b_1=F_m,\qquad m=2,6.       \tag{HC.3}
$$
Indeed the coefficient of $s\log s$ on the first chamber component is zero and on the half-space component is $A_m$, by HB1–HB3. In writing (HC.3) we have included all previously prescribed right sides in $F_m$.

This is a finite-codimensional ordinary differential system on the even circle. From the degree-two equation express $D_{-1}''$ using $(P^b_1)^{(8)}$ and lower derivatives. Differentiate this substitution up to four times in the degree-six equation. The coefficient of $(P^b_1)^{(12)}$ becomes $b_6-b_2/640\ne0$ by (HB.1) and (HB.6). Thus we have a regular first-order system in derivatives up to one and eleven, respectively. A standard finite-dimensional matching on $[0,\pi]$ gives a linear solution operator modulo finitely many continuous scalar tests. For clarity, prescribe that all odd derivatives in the state vanish at both endpoints. The reflection symmetry of the equations and uniqueness imply smooth even continuation. Integrate for arbitrary allowed initial values, require the terminal conditions in the cokernel of the homogeneous shooting matrix, and use a fixed vector space complement of its kernel for the initial correction. The same argument works with angular holomorphic extension and derivative estimates on a sufficiently small closed strip by integration on bounded paths, differentiating only finitely many times. The coefficients are fixed independently of the physical room.

## HC3. Transverse components at two and six

Subtract $\mu_0$ times the first component from the second in these two chamber rows. The contributions from $D_{-1},P^b_1$ are now known. The as-yet unused freedom $V_0$ induces the ordinary labels $V_1,\ldots,V_6$ through the homogeneous half-space equations. At angular order $m-j$ in $s\partial_q K_m$ the coefficient of $s^{-j}$ for $m-j=2h\ge0$ is
$$
             P_{m,j}=m\,\frac{(m-h-1)!}{4^h h!(m-1)!}\,Y^h
                        \quad\text{modulo lower orders}.         \tag{HC.4}
$$
For $j\ge0$ this is (HB.2). If $m-j$ is odd the order is strictly below $m-j$ by the degree count in HB3. Choose the same no-extra-free-sine convention for the odd half-space poles when taking the top constant-potential chain. For even $m=2,4,6$ the induced labels have highest terms
$$
             V_2\sim-Y V_0/4,\qquad V_4\sim Y^2 V_0/64,\qquad
                           V_6\sim-Y^3 V_0/2304 .                \tag{HC.5}
$$
In fact summing $P_{m,j}V_j$ to zero gives these entries, and the odd labels have order strictly below their index acting on $V_0$.

The transverse response from a label $V_j$ is the commutator of the corresponding transposed ordinary pole coefficient with $\mu_0$, acting on $V_j$, plus terms of order at most $m-j-2$ on that label from $\mu(s)-\mu_0$. This follows directly from (HA.5), including at $j=0$. Consequently at order $m-1$ on $V_0$ one multiplies each term of (HC.4) by $m-j$, lowers the derivative count by one, includes $\mu_0'$, and composes the principal coefficient of (HC.5). At $m=2$ the scalar is $2(1/2)=1$. At $m=6$ it is
$$
           2(3/10)/64-4(3/320)/4+6/3840=1/640 .
$$
The resulting two equations thus have the form
$$
       B_m^*P^b_2+a_m\mu_0' V_0^{(m-1)}
                  +\sum_{i=0}^{m-2} d_{mi}(\theta)V_0^{(i)}
                      =F_m,\qquad (a_2,a_6)=(1,1/640),           \tag{HC.6}
$$
with updated right sides. The coefficients are fixed and analytic on a small strip.

Use the first equation to substitute for $(P^b_2)^{(8)}$, then its derivatives up to four in the second equation. The coefficient of $V_0^{(5)}$ is $(1/640-b_6/b_2)\mu_0'$. It vanishes simply at $0,\pi$ and nowhere else on a small strip modulo periods. The first-order system for derivatives through seven and four respectively thus has at most a simple pole at each endpoint.

Here are the finite tests and estimates for that system. Near each endpoint in the signed local variable $x$ write it as
$$
                        x X'=D(x)X+f(x)
$$
with holomorphic coefficients and even or odd component parities determined by their derivative orders. This follows also by reflecting the original equations. Keep parity-compatible Taylor coefficients of $X$ through a fixed order $K$ as unknowns, imposing the resulting Taylor equations through that order. Choose $K$ so large that on the chosen endpoint disks $\sup\|D\|<K/2$. Given such a polynomial $X_0$, its remainder equation has source $g=f+D X_0-x X_0'$ vanishing through degree $K$. The unique solution $U=X-X_0$ of order at least $K+1$ is obtained by contraction:
$$
          U(x)=\int_0^1[D(tx)U(tx)+g(tx)]\,\frac{dt}{t}.
$$
Use the supremum norm of $U(x)/x^{K+1}$ on the intersection of the disk and the strip, or on the real interval. Finite derivatives are controlled by differentiating in $x$ in the divided equation; the top unknown derivative has contraction constant at most $\sup\|D\|/(K+1)$ and the quotient of $g$ uses finitely many derivatives by Taylor's formula. Picard iteration gives these bounds through any requested finite order. The solution has the prescribed parities. Continue from each side through the regular interior, equating the states at the center. Together with the Taylor equations this is one finite linear system on the two endpoint polynomials with fixed matrix. For arbitrary right sides one can first subtract the Taylor terms through $K$ from $g$ inside the integral, so the affine endpoint construction is defined even before imposing the finite equations. Fixed projection and inversion on complements give finitely many continuous linear tests and a linear solution whenever they vanish. Analytic continuation in the regular region uses bounded paths within the strip and overlapping regular neighborhoods. This proves the estimates in closed strips without requiring nonresonant indicial eigenvalues.

Finally satisfy the fourth chamber row by $(C_4^4)^*P^a$ after subtracting all other known contributions. This is an ordinary elliptic scalar equation of order eight in each component by (HB.4), with finite tests and solution by the regular argument of HC2. Thus through degree six the simultaneous solve uses a finite list of continuous scalar tests on the smooth even data. All procedures use only a fixed finite derivative loss at a fixed output order, on real intervals and on small closed strips. They can be extended to arbitrary right sides by successively subtracting representatives of independent tests, as in BL2. Trigonometric representatives exist by smooth density. Redundant scalar rows are deleted.


# Later rows using only the buried side

## HD1. Half-space rows and the next chamber poles

At each later degree solve the successive half-space rows first by the single ordinary moment $V_m$. At the target leading gradient zero this has diagonal $m$ and no earlier response, by (HA.3). Even when the current higher data are retained, the replacement of $y_1^A,y_2^A$ suffices for this statement. All the new chamber controls below are log moments of **positive** index. They have zero principal response in every half-space row, by HB1 and the zero ordinary moments. In particular no extra singular exterior test is imposed.

We give the angular inversion on the chamber side. Write $L_m$ for the scalar in (LM.2), and put $\mathcal L_{\gamma_t}X=\omega X'-\gamma_t\omega'X$ with $\gamma_t=(t-4)/6$. In each chamber row the first log of the test starts at relative four with multiplier $L_m$, with zero relative five. Through relative seven, its relative-two and three corrections are $L_m$ times the ones for a pole of order $m-4$. Relative two is LM2, and relative three follows from the odd angular inverse, since a later log coefficient is not yet needed there. For $m=8$, the relative-three computation uses the pole of order four as justified in BL2. Through these relative orders the regular field has no log under the replacement of HA3. Consequently the parallel component is arbitrary using $D_{m-4}$ with nonzero leading coefficient, and in the transverse projection the controls $D_{m-6},D_{m-7}$ give nonzero multiples of
$$
             L_m\,\mathcal L_{\gamma_{m-4}}(D_i/c_1) .           \tag{HD.1}
$$
The notation in (HD.1) means the corresponding index $i=m-6$ or $m-7$ separately. This uses (L.3) with the chamber sign and division by $G$, exactly as in (HC.2).

For $m=8$ use $D_2,D_1$ for the transverse part (one suffices) and $D_4$ for the parallel part. The transverse exponent is zero with two scalar tests as in BL2. For $m=10$ use $D_3$ and $D_6$, leaving $D_4$ as previously chosen. The exponent is $1/3$ with one scalar test. The controls affect no earlier row, using the vanishing at relative five for $D_3$. There are no new scalar tests after this stage. In these statements row four and rows two and six have already been solved by HC.

## HD2. The double log for every higher even pole

For $m\ge12$ the leading repeated log is at relative eight with multiplier
$$
                           J_m=L_m L_{m-4}/2                    \tag{HD.2}
$$
on a pole of order $m-8$. Its relative-one correction is zero and its relative-two correction is $J_m$ times that of the pole of order $m-8$. Indeed the single log from relative four obeys the same equations up to its own obstruction four degrees later. Part of the forcing at that obstruction is the relative-two correction of this single log, exactly the calculation in LM2. Radial differentiation of the squared log gives the factor two in (HD.2). There is no other earlier squared log. The relative-two correction after that leading squared log has the opposite parity from its free sine, so is fixed as in LM2. These degrees are still negative through relative ten. For the earlier row ten the possible squared log at relative eight has zero coefficient by $L_6=0$, and at row eight there is no double log at a negative degree. In all these calculations relative orders at most ten of the *product* use no regular-field logs under HA3. This follows by replacing the free coefficients through degree twelve, which is available.

For $m=12$ use $E_2$ and $D_5$ for the transverse part, $D_8$ for the parallel part. The earlier ten row is unchanged by $E_2$ as just shown. At the current row $E_2$ gives a nonzero multiple of $\mathcal L_{\gamma_4}(E_2/c_1)$ by the relative-two product associated with $J_{12}$. With $D_5$ giving exponent $\gamma_8$, this yields (LM.8) and a full solution.

For $m\ge14$ use the labels
$$
              E_{m-10},\quad D_{m-7},\quad D_{m-4}
$$
and add the following increment to the label already used in the preceding row:
$$
       D_{m-6}=-\frac{(m-10)J_{m-2}}{(m-6)L_{m-2}}E_{m-10}.       \tag{HD.3}
$$
In the preceding chamber row this cancels the leading squared log with the leading first log. $D_{m-7}$ does not enter that row by the zero relative-five term. No earlier row is changed. The top transverse response has a nonzero multiple of $\mathcal L_{\gamma_{m-8}}(E_{m-10}/c_1)$ from (HD.2), plus a known multiple of $\mathcal L_{\gamma_{m-4}}(E_{m-10}/c_1)$ from (HD.3), and an independent nonzero multiple of $\mathcal L_{\gamma_{m-4}}(D_{m-7}/c_1)$. Distinct exponents give (LM.8) again, and the remaining parallel component uses $D_{m-4}$. These conclusions transfer to the weighted labels since the reciprocal weight has no relative one and its higher terms here affect only the parallel component. All earlier cancellations also hold before replacement of the regular fields: on the chamber side only the common leading derivative and the absence of relative one are used in the preceding row, while a product with a regular log there would cost at least relative ten for a squared log. On the half-space side the positive log labels remain invisible even if $y_1^A$ is nonzero.

## HD3. Fixed finite constraints

Combining HC and HD, we have a continuous map $\mathcal D$ of finite rank from the simultaneous rows through ten onto $\mathbb R^r$ for some fixed $r\ge0$, whose kernel admits the indicated principal solver to every finite grade $n\ge40$. At degree ten the HA3 replacement through 32 includes every regular term needed for this map, so $\mathcal D$ is **fixed**. We use the triangular Green coordinates throughout. Subsequent rows subtract all previously chosen responses, including the positive powers through 17 in the singular products, without assuming that the higher regular jets are known in advance. This involves only finite differentiations at each grade. All output and label estimates on the strip and polynomial dependence on fixed large finite background bounds are as in BL3, since the new differential systems use only fixed coefficients in their denominators and finite matching matrices.

For any additional real parameters $v_1,\ldots,v_r$ use their **exact** derivative columns on the simultaneous rows. The only rank requirement is invertibility of their image under $\mathcal D$. Solve these scalar directions first, subtract their full responses, and then use the annular solver. HF below supplies this rank on the actual chambers, and HE justifies the annular estimates needed here.


# Uniform physical estimates for the simultaneous solver

## HE1. A scaled physical inverse

Use the initial doublets of FA4 with finitely many fixed disk directions in (FA.4), a small parameter ball and no additional targets $Z_i$. Choose the directions later by HF. Take a layer observation radius $a$ of U4, a common collar strictly inside $V_a$ for the seam estimates and a nested family of smaller collars for translations and pulses. Throughout, the word polynomial for constants means polynomial in fixed large finite local bounds and $1/a$. It does not refer to derivatives of vanishing passage charts.

Here are details for including the actual exterior of $A$. Truncate on an enclosing sphere and use the true outgoing map there. On the entire exterior of $A$ inside the sphere extend the normalized Dirichlet pair $v=e/\alpha$ by zero across $\Sigma$ into the exterior of the envelope. Split homogeneous-boundary energy variables uniquely as
$$
                     w+v d,\qquad \ell(w)=0,\quad d\in\mathbb C^2,
$$
where $\ell$ denotes the two fixed reservoir moments of U7, and use norm $\|w\|_{H^1}+|d|$. The form on two modal directions vanishes and the cross terms are the actual conormal pair $N$ integrated against the trace on $\Sigma$. All blocks are bounded uniformly since $N$ is bounded in $L^2$ and the collar is fixed. The inverse in this norm into the dual norm is uniform.

Indeed otherwise normalize a sequence with right sides tending to zero. Use the real geometries first. Vanishing imaginary flux and compactness identify a zero exterior limit, as in U11: the weak limit on the fixed truncated exterior has zero outgoing far field and satisfies the homogeneous equation and radiation law there. Its trace vanishes. The remainders $w$ extend by zero across the material into a fixed containing set and have strong mass convergence on subsequences. Their limits on $S$ and $\Omega$ have zero boundary data, by the support convergence of U6 and zero exterior limit. They solve the homogeneous equation in those interiors, since one can test also with compact interior tests after subtracting their modal parts to make their moments zero; the coefficients to subtract are $O(\alpha)$, the full test is bounded in the stated norm, and the modal equation is included. Equivalently use the compact interior test directly in the full norm. The layer gap and the reservoir moments give zero. On two fixed interior patches of $\Sigma$ the conormal pairings of $N$ have an invertible matrix by the strict margin for $g$ and proximity. Test against fixed local lifts there. Weak convergence to zero yields $d\to0$. The shifted real-part estimate with the sphere map, compact mass and compact trace now gives strong energy convergence of $w$, a contradiction. The same argument works at the anchors as $a\downarrow0$ on taking the accuracy at each $a$ sufficiently high. In particular the inverse bound at the anchors can be fixed independently of $a$. Each finite real inverse exists by the ordinary outgoing problem and the change of norm. Complexification of the real and imaginary parts uses the two corresponding real equations, with bounded transpose inverse as well.

For a fixed finite list of disk directions, the varying splitting uses the **current** frame with the same moments and the pulled forms. The frame has bounded increments in global energy by (AF.6), uniformly including complex parameters in a fixed neighborhood. Its high baseline norm is never multiplied by arbitrary changes of disk form coefficients in the modal block. Indeed that block is identically zero by the exact retuning, and the off-diagonal blocks use the current conormals, whose increments are bounded in $L^2$ by (AF.6) and the common homogeneous collar estimates. The constrained $w$ space is fixed by the interior tests. Thus the inverse persists on a small complex parameter ball by the bounded perturbation argument. For further seam graph changes use (U.9)–(U.10) and the same proof, allowing polynomial constants and inverse-polynomial radii. These estimates apply to the actual incident field by using the unchanged incoming forcing on the sphere. The unbounded global part of its energy is in $v d$, and its local energy in the seam collar is bounded since there $v$ is bounded in energy. At the remote retuning chart the physical solution and the adjoint from any bounded local load have energy $O(1/\alpha)$, with finite local smooth bounds at this same cost by the fixed remote wall charts. For the chamber solve itself we use U7 unchanged.

## HE2. Local charts and higher orders

At the smooth wall of $A$ use coordinates $(P,Q)$ with
$$
              p=P-h(Q,\theta),\qquad q=Q+h(-P,\theta).
$$
Both signs of $P$ are allowed and $Q\ge0$. This fixes the smooth wall and straightens the interface $P=0$ as well, permitting the same chart for the chamber. Use the perturbed negative part of the signed graph when it varies. The cutoff translations of AS2 are taken inside this collar with cutoff one on the supports of the annular controls, so their real versions are true coordinate changes. Complex translation preserves the form estimates on a small strip since its changes are local and the frame has bounded energy there. The same estimates follow directly on the smooth collar with Dirichlet boundary by the local lift argument in FA5. For a changed geometry the translated coefficients in the core are the translated graph coefficients, including on either boundary line of the strip. Parameter differentiation costs finitely many local norms and the corresponding Cauchy bounds. No remote passage is rotated.

On the smooth wall all finite Taylor, remainder and translated estimates follow by smooth elliptic estimates in this chart. In particular with energy bounded on a collar of radius comparable to $a$, fixed finite derivative bounds cost at most powers of $1/a$ and fixed finite graph norms. One can shrink the chart by an inverse power of these bounds, flatten, scale, apply tangential difference quotients, and recover normal derivatives from the equation with uniformly nonzero normal coefficient. Local Sobolev embedding costs further fixed powers. On the chamber use E and K4, including the version with a right side vanishing to high order: in the strip recurrence of E a right side with all required conormal derivatives $O(r^N)$ starts at relative forcing $O(r^{N+2})$ and hence leaves the homogeneous recursions unchanged through the retained degrees. The initial energy and subsequent finite derivative estimates follow by the same difference quotients with this extra source. Thus local solutions and both sets of coefficient extractions have the polynomial bounds of K4, including the nonlinear estimates by complexification. For the starting collar one can take the strip width at least an inverse power of $1/a$ when the local geometry is fixed as in FA2. The cutoff translation gradients cost $O(1/a)$, the initial graphs have fixed angular extension, and low form margins suffice. Decreasing the widths by fixed factors is harmless.

## HE3. Which regular terms survive a large profile

A bound using only the size of the velocities in HA3 would be insufficient. We describe the derivative precisely. Treat one Fourier input at radial scale $\delta$ first. The test in HA3 is truncated so far beyond all retained powers that its residual is $C^l$, vanishing through a prescribed high finite degree at the rim. Here $l$ and the vanishing degree may be increased after fixing all desired finite estimates. The test has zero traces, achieved by the endpoint lift in K3. Green's identity on the punctured local collar and extraction of constants on the inner cylinder give (HA.3) plus the residual integral against the actual Eulerian variation. There is no change of jets and no moving-jet cutoff correction. The residue integral is represented by the transposed global problem with this smooth localized source. Specifically use the bordered chamber problem with fixed reservoir tests, or the full physical inverse of HE1. The local adjoint conormal pairs with the Eulerian boundary data, and the remote adjustment contributes its derivative times the corresponding remote pairings. This representation follows by integration by parts first away from the seam for the transported wall velocities, where the Eulerian boundary trace is ordinary; the energy equations for homogeneous tests leave the boundary conormal of the transposed solution. The fixed moments of the chamber variation are zero. Its matrix retuning has been performed, so there is no interior source in the varied PDE. The projected physical row uses the two real equations with a real source in its chosen component.

The bounded inverse of HE1 or U7 and HE2 give regular expansions of the transposed fields to all required finite orders with polynomial bounds times a finite angular norm of $\psi$. In the chamber the additional bordered sources are supported in the reservoir, outside the collar. Complex angular translations give the same assertion by the pulled equations. The remote matrix derivative is obtained by applying its bounded inverse to the Hadamard integrals of the unscaled doublet on the buried arm, as in U7. These integrals are $\alpha^2$ times products of normalized chamber pressures with smooth metric factors. The worst remote pairing in the physical transpose costs $O(\alpha^{-2})$ since both fields cost $O(\alpha^{-1})$ on those fixed smooth patches. Thus the remote contribution has polynomial bounds after normalization. For the chamber transpose the cost is no larger. In the scaled coordinates the local retuning density, up to constants, is
$$
       (1+f_s^2+R_c^{-2}f_\theta^2)
                         \partial_q W_{Q,i}\,\partial_q W_{Q,j}.
$$
This follows either from the differentiated quadratic form in the weighted variables, or from cancellation of $R_c$ in the volume by the two Dirichlet weights in the conormal product. In particular there is **no extra linear radial term** from the cylindrical density. The same cancellation holds for the pole-free chamber transpose product, taking the transpose in the weighted variables.

A product of two regular chamber derivatives divided by $G$ starts at $s^2$. Its first possible power carrying $\log^k s$ for $k\ge1$ is $s^{4k+4}$ by HB4, and the next degree $4k+5$ is absent. Indeed the two derivatives start at degree one, their first individual log powers at degree $4k+3$, and a product of two positive log powers summing to $k$ starts at $4k+6$. The ordinary relative-one and individual first-log relative-one coefficients vanish. The metric and $1/G$ have no linear term. Differentiation of a higher log or replacement of $\log r$ by $\log s$ cannot change these conclusions. Thus all ordinary, single-log and repeated-log labels used in HC–HD annihilate these regular parts through the retained range, **also before** replacement of the free coefficients. This disposes of the chamber transpose and of retuning for both problems.

For the physical transpose the situation is different. Both components are ordinary smooth half-space fields near the rim. Of our labels, exactly $V_0$ can see their product with the actual physical gradient. Rotate the two real components by the constant phase $\eta$, using the same real normalization factor on both and the weight in HA2. Denote the first and second linear sine coefficients by $y_1^A$ and $y_1^\perp$. The $V_0$ term from the first component is a regular operator on $y_1^A V_0$ and is removed in the principal solver together with $y_1^A\mapsto0$. The error costs a fixed finite angular loss on this product, as proved below. The term from $y_1^\perp$ **cannot** be removed by this argument. Retain its full linear operator, denoted by
$$
                         \mathcal T(y_1^\perp V_0),              \tag{HE.1}
$$
with the fixed signs and $1/G(0)$ included in $\mathcal T$. Only physical rows receive this contribution.

## HE4. Smoothing in the other phase

The operator in (HE.1) is smoothing in angle to any prescribed finite order, with polynomial costs at that order. This assertion concerns the off-diagonal response in real components, with the radiation law kept. We give the proof to avoid assuming that a local real field has real outgoing response.

Use the full physical inverse in HE1 with **only** a second-component Dirichlet datum on the buried smooth wall of $A$, compactly supported at the small collar. No retuning is needed in defining this linear boundary response. On the same collar the first component solves the homogeneous equation with zero trace. For a first-component $L^2$ volume test there, the second component of the transpose solution is homogeneous with zero trace on a larger nested chart, since the two local equations are identical scalar equations without cross terms. Its local $H^1$ norm is bounded by a polynomial times the $L^2$ norm of the test by HE1. Hence the second component has smooth conormal with any fixed finite bounds on a smaller collar by HE2. It follows by transposition that a second-component Dirichlet distribution $B(\theta)\delta_{s=0}$ produces a first component bounded in local $L^2$ by $C\|B\|_\infty$. Equivalently approximate the delta by smooth densities. The first components converge locally in $L^2$ by the corresponding conormal Taylor bound, and then in every fixed finite derivative norm on smaller charts by the homogeneous equation with zero trace. The same proof applies after translation on each boundary line of the angular strip since the two local equations remain identical there. Applying this to $B=y_1^\perp V_0/G(0)$, with the elementary scaling factors, gives (HE.1): it is exactly the constant Taylor term of the cross-component Green pairing in HE3. This proves, for every fixed $p$ at a fixed row list,
$$
         \|\mathcal T(y_1^\perp V_0)\|_{A_\kappa^p}
           \le C_p \|y_1^\perp\|_{A_\kappa^0}\|V_0\|_{A_\kappa^0}. \tag{HE.2}
$$
The argument includes the triangular Green normalization, which needs only finitely many local derivatives. In contrast, no smoothing assertion is used for the same-component term.

## HE5. Estimates and inversion on a finite list

After (HE.1) is retained and before any replacement, the omitted arm integrands divided by $G$ in HE3 and HA3 are $O(s^{17+1/2})$ with polynomial constants and finite test norms. This follows by carrying the expansions and smooth lifts to higher fixed orders and absorbing the finitely many logs. The bound also applies to the retuning terms. Multiplication by the largest profile and integration over $\delta<s<2\delta$ gives $O(\delta^{1/3})$ after logs. If a regular Taylor term of order zero proportional to $y_1^A$ is removed, the associated angular distribution is bounded against a fixed finite norm of the test times the norm of $y_1^A V_0$. Its output in any prescribed fixed norm costs only a finite derivative loss on that product. Indeed, as in BL3, differentiate rotations of the coefficients and data with the test fixed, use periodic integration on a translated boundary line and transfer derivatives by rotation. For $l$ a Fourier output this gives $(1+|l|)^{-p-2}$ in place of the initial polynomial growth in $l$, at the expense of sufficiently many rotation derivatives. For the transposes here the differentiated right sides are still the high-order residuals of the same local constructions with rotated coefficients. Their bounds follow by HE1–2 and the differentiated variational equations, or by differentiating the finite local recursions and solving for the regular remainder. Cutoffs of the translations are away from the tested coefficients in the core. The same procedure gives the differentiated error bound of BL3 for the $O(\delta^{1/3})$ integrals, retaining their power and paying fixed higher orders on backgrounds and labels. The number of derivatives of the fixed test in the weak estimate need not increase under these rotations. This proves the estimates also for boundary lines of sufficiently small closed strips.

We now specify the order of inversion. First use the fixed low solver through ten of HC–HD, with the fixed functionals $\mathcal D$ and actual $r$ scalar columns. Suppose these columns have a uniform rank margin and bounded low norms. Choose $p_0$ covering the fixed losses for this solver to output zero-order labels. If
$$
 C_{p_0}\|y_1^\perp\|_{A_\kappa^0}
    \big\|\text{low right inverse}\big\|_{A_\kappa^{p_0}\to A_\kappa^0}
                                  <1/2,                         \tag{HE.3}
$$
with the bound from (HE.2), include (HE.1) on the low list by a Neumann series on its right sides. Then proceed with HD at all higher rows, subtracting the full (HE.1) of the already determined $V_0$. No later label creates another such term. If fixed higher derivative norms on the low outputs are needed, use the expression for the low inverse applied to the desired data minus the smoothing response of the bounded zero-order label. This gives the finite-order bounds without any extra smallness requirement. Only **fixed low orders** enter (HE.3).

For the resulting solver through any finite $n\ge40$ implement the labels at scales (BL.2), discarding no angular frequencies. The finite scalar columns are implemented directly. Dividing the annular profiles by $G$ costs only the indicated finite norms on the working strip. Choose the Fourier power in (BL.2) as in (BL.3) using the differentiated error of HE5. The regularized graph now costs $\delta_l^{-18-j}$ times logs per input frequency at derivative $j$ before its amplitude, but the error still has the factor $\delta_l^{1/3}$. Thus (BL.3) holds with enlarged fixed powers; its Neumann inverse is legitimate on the same strip. Apply (BL.4) with these replacements. All unapplied derivative terms are at least linear in the discrepancy through 32 and linear in the correction labels, including the same-component $y_1^A V_0$ term estimated above. The quadratic estimate (BL.5) follows with finite additional losses paid on intermediate strips. The true second derivatives are controlled by HE1–2, U7 and K4 in the required above-threshold finite graph orders. Consequently the finite Newton iteration of BL3 applies verbatim with polynomial thresholds and costs. In taking either Neumann series all geometry-dependent operators are evaluated on the current background. We require only their norm bounds, not convergence of those operators on the full infinite list.

The additional hypotheses used here are precisely the low rank margin, (HE.3), and the usual low geometry and inverse neighborhoods. The initial selection in HF–HG supplies them, and in the passage to all grades they can be protected by keeping finitely many low graph norms fixed within strict margins.


# Simultaneous scalar columns from the limiting layer

## HF1. What the disk parameters measure

Use the fixed $S,w,O$ of FA2, with $w$ here expressed in the actual two physical components, before applying $-\sqrt{R_c}T_b$. Denote the exterior of $O$ by $E$. The conormal of $w$ agrees to infinite order with $g$ on $\Sigma$ at the seam. We show that the *limiting* AF2 disk responses have dense image on any finite list of complete chamber and single-real physical rows, in the topology of smooth even functions. Only finite-rank consequences will be used.

In (AF.9) use the physical choice of $G,L$ at $N=g$. The solution is $z=0,\ c=(1,i)^{\mathsf T}$. Vary using real disk inputs $f_l$ on the two disk pairs of AF2, one component per pair, and write $W_f$ for the two-component layer solution with this Dirichlet datum, zero elsewhere, as in (AF.7) with the input sign absorbed in $f$. The limiting variation of $N$ is its conormal on $\Sigma$. Let $d=\dot c$ and set
$$
 Y_S=(W_{f,1}+iW_{f,2})+\dot z,\qquad
 Y_E=\text{outgoing field of the varied trace}.
$$
These satisfy the homogeneous physical Helmholtz equation on both pieces, the prescribed complex data $f_1+i f_2$ on the buried disks, and zero data on the remaining external wall. With common trace $t$ on $\Sigma$ their transmission equations are
$$
       \partial_\nu Y_S-\partial_\nu Y_E=-g d,\qquad g^*t=0,     \tag{HF.1}
$$
where $\nu$ points into $E$, and $g d=\sum g_l d_l$. This follows by differentiating (AF.9), as the undifferentiated trace is zero. Equivalently use the full truncated energy problem on $S\cup E$ with continuous traces on the interface, two additional complex scalars $d$, off-diagonal pairing $g$ on the interface and zero scalar block. Its inverse and real transpose inverse are bounded: eliminating the exterior with homogeneous data gives (AF.9), and volume sources on the exterior are first removed by its bounded zero-Dirichlet inverse. This is the limiting transmission system, not a presumption of an actual matching room at the limit.

The physical output is the first real projection of the Taylor coefficients of
$$
          Y_S+w d\quad\text{in the seam collar of }S,\qquad
          Y_E\quad\text{in the adjacent exterior}.               \tag{HF.2}
$$
The chamber output is the free-sine list of $W_f$ under the fixed conversion. Formula (HF.2) includes the change of the modal coefficients, which need not be zero. Its transmission jump is $(\partial_\nu w-g)d$, smooth and flat at $\Gamma$, and both wall data are zero there. Thus there is a common ordinary Taylor polynomial to any fixed order at the rim. Here is one justification. On the $S$ side remove a local lift with zero value on $\Sigma$ and the prescribed signed normal derivative there. Prescribe successive normal jets by the equation so its residual vanishes to arbitrarily high fixed order along the interface. In a smooth inward coordinate take the finite Taylor sum with a cutoff at normal distance a small multiple of the distance in $\Sigma$ to the seam. This misses the other wall by transversality and extends flat at the seam since all coefficients are flat there. The new field has no trace or conormal jump and a source smooth to the selected order after extension by zero. Ordinary smooth wall estimates on the joined collar give the claimed common jets. This construction costs only finite derivatives and, on shrinking the collar, scaled estimates with powers of its inverse radius against arbitrarily high powers from flatness.

## HF2. Representation of a possible annihilator

Suppose a real continuous linear functional on a finite tuple of these even smooth rows annihilates all disk inputs. Its entries are distributions of finite order on the circle, taken even by symmetrization. Use triangular Green coordinates, which are invertible on the finite list. We detail the associated adjoints because formal adjoints on a truncated angular Fourier space would not prove the required rank.

First take smooth angular densities. Use the singular tests of HA3 with fixed small cutoffs, disjoint from the disks. In the chamber problem use the DD tests on $S$, for the physical projection the smooth-wall tests across both parts of (HF.2). Change the weights and the matrix back to the actual physical variables in the Green pairings. In the collar the multiplier and its reciprocal are smooth with nonzero constant at the rim. This change uses the physical volume measure and conormal, by the same conjugation as in HE3. For the physical row the singular test vector lies entirely along the real unit vector giving $\Re(\eta\,\cdot)$, in the real and imaginary coordinates. For the chamber pair the change of basis is invertible.

The result in each problem is a localized residual paired with the corresponding field, plus for (HF.1) a bounded real linear functional of $d$. Indeed apply Green's formula off a small cylinder to the corrected field (HF.2). The only interface term is the singular test times the flat jump. Its integral converges and is linear in $d$. Replacing $Y_S+wd$ in the residual by $Y_S$ also costs just such a functional. The inner cylinder term is exactly the specified row pairing, up to the fixed sign and invertible triangular normalization. On $S$ alone the cylinder calculation of K3 holds for $W_f$ with no other wall contributions on the support of the test. In both cases the volume residual is the elliptic operator on the cutoff singular test away from the seam, with the common Green sign, and can be required to vanish through any fixed order near the seam.

Solve the real transposed transmission problem with this localized residual and the scalar functional, and the real DD adjoint in $S$ with the other residual. From each regular adjoint subtract its own cutoff singular test with the corresponding Green sign. Denote the resulting singular solutions by $P_S,P_E$ in the transmission problem and $D_S$ in the layer problem. Their normalizations are chosen so that the functional on the disks is integration of $f$ against the conormal of $P_S+D_S$, up to a common sign. This follows by integration by parts with the two regular adjoints, since the cutoffs miss the disks. In particular:

1. $P_S,P_E,D_S$ are homogeneous off $\Gamma$, with zero Dirichlet values on the actual outer walls of their respective problems off $\Gamma$. The field $D_S$ also vanishes on the open $\Sigma$.
2. The two transmission traces agree. The jump of their derivatives on the open $\Sigma$ is a fixed complex combination of $g_1,g_2$. Indeed the scalar components of the transposed solution enter only by the off-diagonal pairing of (HF.1), and the subtracted physical test across $\Sigma$ has no jump. The field $P_E$ obeys the adjoint radiation condition, incoming for the real transpose with the usual real scalar product. To see this, the transpose of the two real components of the outgoing sphere map is the complex adjoint, the incoming map by Green's identity on the sphere or its spherical harmonic expansion.
3. Writing $P=P_\parallel+i P_\perp$ after rotation by $\eta$, the perpendicular component has **no singular pole**. This concerns the local pole, with no assertion that the regular inverse preserves real phases.

The same representation with the same conclusions holds for the finite-order distributions. Here are estimates for passage to this case. Approximate the angular densities by even convolutions, bounded in some fixed $H^{-J}(S^1)$ and converging in a weaker such norm. Use one common truncation and one common cutoff for each finite test. The residuals in flattened coordinates carry only finitely many further angular differentiations with smooth coefficients and high vanishing at the rim. They are bounded on local volume inputs with a fixed finite number of angular derivatives in $L^2$. The scalar functionals are bounded as well by flatness. The regular adjoints are bounded in local energy with angular distribution coefficients, in the following precise sense. Pair against a divergence-form source consisting of $L^2$ functions and first derivatives of $L^2$ functions with sufficiently many fixed angular derivatives in a collar, or with support outside a slightly larger collar. Solve the original bounded energy inverse for this input. On nested charts its angular derivatives through the required number are bounded in energy by the corresponding input norm. This follows by angular difference quotients in the flattened chart: commutators with the smooth coefficients require only one energy derivative at the preceding angular orders, and the interface load $g$ times the bounded scalar has smooth angular derivatives. The interface is fixed under the local translations. Localize so that the right sides control every collar meeting the singular residual. Thus testing the input against the regular adjoint, by transposition, is bounded by that norm. In particular, in the local charts the regular adjoints and their first derivatives are bounded in $L^2$ of the transverse variables with values in $H^{-J'}(S^1)$ for a fixed $J'$. One may use these same arguments for the DD inverse. They apply to differences as well, increasing the fixed angular order if necessary.

Pass to the distribution limits. Away from $\Gamma$ the homogeneous solutions are smooth in the interior, with ordinary boundary conditions on the open patches. For instance on a patch away from the residual support the preceding dual bound is a local energy bound. On other compact nonedge patches use local elliptic regularity after cancelling the residual with the smooth or distributional test, with the homogeneous wall condition or the transmission jump just described. Alternatively a cutoff of arbitrarily small radius may be chosen in the construction: decreasing it does not change the singular solutions, since they have the same disk conormals by Green's formula, the same local singular parts and the same transposed equations after accounting for the changed test. For the uses below it suffices that the distribution limits solve the interior equations, have ordinary Cauchy data on the disks, and have zero wall values or the prescribed jump in weak form away from the seam. These follow directly by passing to the limits in the local equations and Green identities.

Two consequences of the transverse energy bound will be useful. A nonzero highest pole $r^{-m}\sin(m\varphi)\psi(\theta)$ cannot be cancelled on an interior subcone by the regular remainder or lower poles. Test in angle where its distribution is nonzero and use its failure to belong to transverse $L^2$ there, also at $m=1$. On an open ray forming a side of the quadrant the normal derivative of a highest even pole has nonzero coefficient at $s^{-m-1}$. Its pairing against a fixed smooth angular test and a radial bump at $\delta<s<2\delta$ grows as a nonzero multiple of $\delta^{-m}$ after suitable choice of both tests. Lower orders give smaller powers times fixed logs. A regular remainder contributes $O(1)$: lift the tested trace to a comparable transverse annulus with uniformly bounded transverse energy and all needed angular derivatives, and use the equation, bounded residual and Green's identity. The weak angular energy estimate proves this bound also for distributions. Smooth test weights and the signed graph coordinates preserve the leading nonzero factors. Both consequences allow a fixed angular subarc.

## HF3. The role of the pure wave in the rank argument

Now assume the functional annihilates every disk input. On the first disk pair the first component of $P_S+D_S$ has both Cauchy data zero, and on the second disk pair its second component does. The data are even so testing the reflected pairs separately by component is sufficient. The interior equations of the two components are uncoupled. Continuation from the respective open patches gives
$$
                              P_S+D_S=0\quad\text{in }S .
$$
Rotate both components as in HF2. Since $P_{S,\perp}$ has no pole, neither can $D_{S,\perp}$, by the first consequence in HF2. Thus every perpendicular DD singular coefficient vanishes. The DD inverse is real componentwise and the DD tests can be taken identically for the two components. With zero coefficients in this direction there is no corresponding residual. Hence $D_{S,\perp}=0$ and $P_{S,\perp}=0$ on all of $S$. This step would fail with two independent physical projections in the annihilator.

Both components of $P_E$ have zero trace on the open $\Sigma$, by the trace of $D_S$. Its perpendicular derivative is a real combination $\lambda_1 g_1+\lambda_2 g_2$. The field $\lambda_1\Re Z+\lambda_2\Im Z$ has exactly those Cauchy data. Continuation from one open patch gives
$$
               P_{E,\perp}=\lambda_1\Re Z+\lambda_2\Im Z
                                                     \quad\text{in }E .
$$
The left side decays at infinity. On the right the specified coefficient-one incoming plane gives $\lambda_1\cos z_{\rm phys}+\lambda_2\sin z_{\rm phys}+O(|x|^{-1})$, so both constants vanish. The remaining incoming adjoint after rotation is real-valued and therefore zero: conjugation gives the opposite radiation condition on a surrounding sphere exterior, and the incoming and outgoing expansions have zero intersection. Continue this equality throughout $E$.

Thus the conormal of $P_S$ on $\Sigma$ is smooth up to the rim, being a fixed combination of the components of $g$. The same holds for $D_S=-P_S$. The second consequence in HF2 excludes every nonzero DD pole. Hence the DD adjoint vanishes and $P_S=0$; the first consequence excludes all physical poles as well. All coefficients of the annihilator are zero by the invertible triangular changes in HA3. This proves the claimed density by separation in the smooth topology. In particular there is a fixed finite list of real disk velocities whose image under $\mathcal D$ is invertible for this limiting calculation. We need no simultaneous infinite-dimensional bound on those velocities.


# Closing the simultaneous sequence

## HG1. Initial errors and persistence of the disk matrix

Fix a high finite initial grade $n_0$ and all auxiliary finite orders required for its correction as in HE5, choosing the grade large enough for the later protections specified in HG3. Use the fixed disk directions of HF3. As $a\downarrow0$ take the cutoff pressure $g_a$ of U4, agreeing with the conormals of $w$ near $\bar V_a$ and equal to $g$ outside a slightly larger collar. Its error from $g$ is $O(a^N)$ for every $N$ in every prescribed fixed order by flatness. In this chapter “smaller than all powers” refers to this variable $a$, with arbitrarily high finite accuracy subsequently chosen at each fixed $a$.

At fixed $a$ use FA4 at the initial parameter value zero, adding the fixed finite list of disk directions. The normalized modes converge to $w$ in local energy inside $V_a$ and their conormals converge to $g_a$ on $K_a$. In particular their conormals converge in full $L^2$ to $g_a$ by the overlap and the local DD estimate. Their finite disk derivatives converge locally to $W_f$ of HF1 and in conormal to its conormal by (AF.7), (AF.8). All these convergence statements are made before the final rim corrections and do not require high-order smoothness across the edge. At fixed $a$ choose these accuracies arbitrarily high.

The scaled physical inverse of HE1 or (AF.9) gives for the actual physical field, in the splitting of HE1,
$$
       d_{\rm act}=(1,i)^{\mathsf T}+O(\|N-g\|_2),\qquad
       \|w_{\rm rem}\|_{H^1}=O(\|N-g\|_2).                        \tag{HG.1}
$$
Here the known exterior field $Z$ is first removed on $E$, with zero trace on $\Sigma$, and $w_{\rm rem}$ denotes the remaining constrained correction, including its exterior piece. Indeed the trial field is $Z$ on $E$ and $v_1+i v_2$ on the chamber; its only equation error is the conormal jump, which has the stated dual bound and pairs to zero against the modal directions. The constants can be held fixed along the chosen diagonal. Thus locally $U_A$ is close in energy to the piecewise combination $w_1+iw_2$ and $Z$ by an amount smaller than all powers. This comparison has a flat derivative jump, so the correction by a local lift in HF1 costs less than all powers in every selected order. The resulting smooth comparison has the same seam jets as $Z$ and residual smaller than all powers. Smooth boundary estimates on shrinking charts show that the initial real row errors and **also** $y_1^\perp$ are smaller than all powers. For $W_Q$ the same conclusion about row errors follows directly from the comparison to $w$ and E.

For use on closed strips one may first obtain these estimates on the real circle and use interpolation. HE2 bounds the actual finite row lists and $y_1^\perp$ by polynomials in $1/a$ on a strip of inverse-polynomial width. In those bounds the initial local energy of $v$ is bounded by the approximation to $w$, and the physical solution is bounded locally by (HG.1). The fixed target lists have a positive strip by the fixed FA2 construction. The three-lines inequality applied to each angular derivative gives smallness beyond all powers on the middle half strip. Hence no uniform strip of the remote comparison problem is needed.

We check the disk derivatives of the **physical** rows, not just those of the frame. At fixed $a$ the convergence proof of AF4 gives the transmission solution (AF.9) with $N=g_a$ and its derivatives with respect to the prescribed disks. Indeed the same proof applies before correcting any seam rows: only the $L^2$ convergence of the conormal pair and its derivatives, the common collar, support limit, doublet gaps and the small pulled form changes on fixed parameters enter that proof. The mass-complement splitting there may be used directly for this convergence. The physical field in the local chamber collar is the sum of the current frame times the two coefficients and the constrained correction; on $E$ it is $Z$ plus the exterior correction. Thus its derivative tends, locally on the collar, to the derivative formed with $w,W_f$ and that limiting system at $g_a$. Weak energy convergence suffices: the physical wall in this collar is a fixed smooth wall, independent of the disk velocities, so the actual derivatives solve there the homogeneous equation with zero trace. Compact local elliptic estimates identify their jets with the jets of this limit. All claims at fixed $a$ hold on smaller nested collars. No singular limiting passage is crossed by these local estimates.

As $a\downarrow0$ the limiting system at $g_a$ and its finitely many first derivatives differ from those at $g$ in energy and in the scalar unknowns by less than all powers. This follows by the bounded inverse of (AF.9) and the norm of $g_a-g$ in $L^2$, the directions being the same conormals of $W_f$. Their local physical combinations differ in energy by less than all powers as well. The one at $g$ is exactly (HF.2), with a flat jump handled by the lift in HF1. The one at $g_a$ is a smooth homogeneous field near the seam since $g_a$ there equals the conormal of $w$. Consequently the derivative columns converge in every needed finite real angular order to those of HF. Their fixed-$a$ accuracy for actual rooms can be chosen after $a$. This proves the strict rank margin of HD3 for sufficiently small $a$. Finite higher strip bounds on the actual derivative columns cost at most polynomials by HE1–2. The low matrix inverse has a fixed bound because $\mathcal D$ uses only real data. In particular the constants in (HE.3) cost at most polynomials, so the required strict smallness also holds.

For clarity, the use of two splittings here is harmless. Both give the same physical field on each actual member; the moment splitting is convenient for the local operator bounds, and the mass splitting for the convergence of AF4. In the limit the chamber remainder on the reservoir vanishes in either splitting. The scalar coefficients at the limiting layer are the unique ones in (AF.9). Nothing in (HG.1) assumes smallness of the full chamber field in the unscaled energy norm.

Apply HE5. All its costs and the initial smallness threshold for fixed finite orders are polynomial in $1/a$ or their reciprocals. Hence the exact correction through $n_0$ is possible with costs smaller than any prescribed powers in the fixed protected norms, including the scalar disk parameters. All adjustments retune the actual doublet, and the positive arm stays fixed.

## HG2. The simultaneous high pulse

We detail the passage between exact grades since even the lowest physical gradient may be nonzero on an intermediate background. Let the current exact grade be $m-2\ge40$ even. Use a high pulse at $\epsilon<s<2\epsilon$ implementing $V_{m-1},V_m$ and the coupled log labels in HD2 at grade $m$. Use the same signed moments and division by $G$ as before. Their minimum index is $m-10$, hence the pulse costs $\epsilon^{m-11}$ times logs, losing one power per radial derivative.

At a fixed regular background the true simultaneous Green rows through $m$ after the pulse are the original ones plus their **unreplaced** singular principal responses to the pulse up to $O(\epsilon^{1/3})$ in any fixed output norm. This holds also in the required translated norms, and for the first derivative with respect to the regular background and pulse amplitudes on smaller balls. The first variation bound follows directly from HE3–5, with no regular term (HE.1) since $V_0$ is not used. For nonlinear terms use a complex pulse multiplier in the disk
$$
                 |\zeta|\le c\,\epsilon^{12-m}
                                    (1+|\log\epsilon|)^{-C}.
$$
The displacement is at most a small constant times $\epsilon$ there in the local scaled charts, with its gradients small, including the fixed angular orders when measured on those charts. Use an extension cut off at transverse distance $O(\epsilon)$ from the moving arm, equal to the signed graph shift on its boundary and zero outside an enlarged annulus. This is possible since $s$ is comparable to $\epsilon$ on the pulse support and the other arm is separated there by that distance. In particular the local form changes on this disk need not extend in a narrow strip through a fixed-size collar. Different chart choices with the same boundary graphs give the same extracted rows for real parameters and hence on their common complex neighborhoods by analytic continuation. For the chamber the local baseline energy on the enlarged annulus is $O(\epsilon^2)$ and the increment has this bound by the proof of LM4, U7 and the retuning. For the smooth physical field the baseline energy there is only $O(\epsilon)$, by the ordinary wall expansion. The local forcing from the form change on this field is $O(\epsilon)$ in the scaled dual norm of HE1 since that norm controls local test energy. The modal matrix change before retuning is $O(\alpha^2\epsilon^4)$ by (F.8) and the chamber energy there; the exact remote change is of the same order by U7. The corresponding forcing is $O(\epsilon^4)$ in scaled units even with $1/\alpha$ on each side. For this disk one may use the original background splitting throughout: the form changes have small scaled norm by the local energy bound on $v$, and by the remote estimate in the modal block. This gives the $O(\epsilon)$ energy bound for the physical increment. Differentiated angular versions follow by tangential estimates or differentiation of the local equations, as in LM4. Coefficient extraction on an inner chart of radius a fixed fraction of $\epsilon$ now costs at most
$C\epsilon^{1-l}(1+|\log\epsilon|)^C$ through degree $l$ for both problems. To obtain the smooth half-space estimate at this exponent, use angular derivatives in the unscaled variable first, then rescale the two transverse coordinates by $\epsilon$. The transverse $H^1$ norm on a fixed half disk is bounded by the physical gradient energy and transverse Poincaré, also for the fixed angular derivatives. Move the suppressed angular second derivative to the right side and bootstrap the two-dimensional flattened wall estimates as in K4, with uniformly bounded rescaled graph and coefficient derivatives. This gives the stated bound including the real sine coefficients and hence their triangular combinations. Thus the Cauchy charge for the nonlinear terms is at most
$$
                C\epsilon^{2m-23-l}(1+|\log\epsilon|)^C
                    \le C\epsilon^{m-23}(1+|\log\epsilon|)^C .
$$
These estimates use a neighborhood of the regular variables with fixed finite bounds independently of $\epsilon$. Cauchy differentiation in these variables gives the first derivative assertion.

Let $G_\epsilon$ denote the pulsed equations, $G_0$ the displayed principal approximation just proved. Before replacement the only possible change of a row below the new three (degrees $m-1,m$ of $A$ and the pair at $m$ of $Q$) in $G_0$ is the half-space row $m-2$ from $V_{m-1}$ times the actual first gradient. Indeed (HD.3) cancels the earlier chamber response before replacement, and the highest possible singular power in an $A$ row $l$ is $s^{-l-1}$ with coefficient a fixed multiple of $y_1^A$. This first gradient is itself a fixed multiple of the first Green discrepancy row. Apply the unipotent row operation subtracting this multiple of the first row, including $V_{m-1}$, from row $m-2$ for **both** $G_\epsilon$ and $G_0$. It preserves zeros and the approximation and derivative estimates. The lower block of $G_0$ is now exactly the unpulsed lower block at every regular background.

At the exact starting point $G_0=0$ can therefore be solved by the pulse amplitudes in the new rows. Solve $V_{m-1}$ then $V_m$ and use HD2 for the remaining chamber response. The same amplitude solve works in the derivative after the HA3 replacements in the top block. Only low regular coefficients are used by the new pulse, since its maximum loss from the top pole degree is ten and the first physical gradient costs just one extra order. The top response to any change of the regular variables must include differentiation of the **unreplaced** top principal coefficients.

Use the two-block iteration of BL4 on the row-adjusted $G_\epsilon$. Invert the lower derivative of $G_0$ by HE5 and the residual upper derivative by the amplitude solve. The HA3 replacements in these inverses cost at most a polynomial strip-loss factor times $(E+\epsilon^{1/3})E$ since all rows through 32 belong to the unchanged lower block of $G_0$. Here $E$ is the norm of the current $G_\epsilon$. The $O(\epsilon^{1/3})$ difference estimate for the derivative, followed by Taylor expansion of $G_0$, yields precisely (BL.6). Thus any prescribed power $\epsilon^{B_0}$ is reached after a fixed finite number of iterations, taking $\epsilon$ sufficiently small. The row operation and its inverse have bounded norm after the necessary finite derivative allowances, so the original residual is equally small.

Regard the sum as an ordinary background for HE5. Its fixed finite bounds cost powers of $1/\epsilon$ with exponents chosen before $B_0$, since the pulse now has the explicit cost $\epsilon^{m-11}$ times logs in order zero, and the regular part can be kept bounded through any fixed required orders. The fixed low margins, including (HE.3) and the disk matrix, persist by smallness in finitely many protected orders. Choose the starting grade large enough for those fixed low orders. Hence HE5 polishes the residual to exact zero with arbitrarily small changes in the selected finite norms on the remaining strip budget by choosing $B_0$ sufficiently large. This completes the step, which can be made arbitrarily small through order $m-12$ including the pulse.

## HG3. Passage to the legal rooms

Sum the steps with summable strip losses leaving positive width on each member and summable protected costs. Choose $n_0$ large enough at the outset to cover the fixed low neighborhoods of (HE.3), the disk matrix, the shifted inverses, and the finite orders needed for the desired face accuracy in U9. The low orders for the new conditions do not depend on $n_0$: the rank test uses the list through ten, and (HE.3) needs only bounds through its fixed low output order. Once $a$ and the initial finite room are chosen the strict neighborhoods can be retained by further summable small changes. Every higher fixed order is eventually protected. The graphs converge smoothly, flat changes preserve the signed joins, and every fixed row passes to the limit by HE2. U7 and the scaled form bounds preserve the exact isolated doublet. The safe charts, the material and exterior connections, and the positive volume lower bound are those of FA6. In particular the displacement of the buried wall preserves strict order off the rim, since its slope error there is small and the two signed tangents are transverse.

To check pressure convergence, choose any desired finite order $t$ first. On the small collar the initial mode comparison to $w$ and the changes in HE5 can be made smaller than any selected powers of $a$ in the necessary finite local estimates. After correction through sufficiently high degree the exact low expansion agrees with $P$ by K1, so the difference with $w$ has zero coefficients through that degree. The remainder estimate E with the finite local energy difference, graph changes and inverse powers of $a$ gives the required $C^t$ smallness on a smaller collar as in U9. On $K_a$ use the initial arbitrary-accuracy comparison to $g_a$, then (U.10), (AF.6) and smooth estimates on unchanged patches with inverse powers of $a$. These overlap by the choice of intermediate collars in U4; if the annular supports are placed much farther in, use the unchanged homogeneous estimates on the intervening annulus. The comparison to $g$ costs less than all powers by flatness. During HG2 keep these same finite tolerances by the summable choices. The mode normalizations have the limit in (U.13) by FA4 and U7 with the small final changes. Take the diagonal in $t$ and accuracy and apply U11 to obtain the remaining claims of U1, with the very same $O$. Equation (HA.1) holds on each member by (HA.2). This proves HA.

The construction leaves a smooth open-face pressure discrepancy. In the optional CU selection that discrepancy cannot vanish on a member with this spectral placement. The real projection in (HA.1) uses the actual complex outgoing experiment, even in the cross term (HE.1). The estimates neither normalize away the energy growth of U11 nor give a second projected equality for the true single-material solution.


# Both components of the physical field and the resonant pair on one envelope

## JA1. Statement

Use the physical model and hypotheses in HA1. In particular $A$ is an actual smooth material, $Q$ the one connected difference chamber, $Z$ the outgoing total field of the common envelope $O$, and $U_A$ the true total field of $A$, with the **same** coefficient-one incoming plane wave $e^{i z_{\rm phys}}$.

**Theorem JA.** There are one fixed $O$ as in FA2, one fixed comparison layer and reservoir as in U, and a sequence of finite legal rooms as in U1 with
$$
        j^\infty_\Gamma U_A=j^\infty_\Gamma Z,\qquad
        j^\infty_\Gamma\partial_\nu(v_1,v_2)=j^\infty_\Gamma g , \tag{JA.1}
$$
on **each** member of the sequence. The first identity is complex and uses the smooth physical wall of the single material. The second uses a real frame of the complete doublet at one in $Q$, with $\lambda_1<1=\lambda_2=\lambda_3<\lambda_4$, and its normal into the exterior across $\Sigma$. Both neighboring gaps have a common positive lower bound. The second identity holds with the same frame for which the full pressure discrepancy tends to zero in every fixed smooth norm on the closed face. The positive arm is fixed and real analytic in the open face, with the nonrotation witness and the positive-sector property of FA2. The optional CU choice is allowed.

All orders in (JA.1) include all angular derivatives at **every** point of the common circle. In particular the physical BG2 conditions of PI hold for every real projection at once. We retain smoothness of the signed wall, with no claim of an angular analytic strip across its negative side in the final limit. The construction changes the buried geometry by a countable sequence of disjoint smooth oscillatory corrections at the rim, with simultaneous adjustments on fixed interior patches. The limit on each member is a single smooth geometry, with finite internal passages and the exact doublet. No incident data are adjusted and the physical exterior equation is solved anew on each material.

We will use HA–HG for several local and uniform estimates but not their conclusion (HA.1). The new point is a second independent real direction on the buried arm, generated by the **quadratic** shape response with a positive tensor of amplitudes. An angular average used to solve for amplitudes is removed before passing to the next step. There is no averaging of the experiment in (JA.1). The loss of compactness and the open-face gap in the conclusions are as in U12.

## JA2. Conventions

The notation JA through JH is local to this proof, distinguished by these two-letter prefixes. Use the smooth-wall coordinates $s=p=-u,\ q=a$ of HA2; in this proof the letter $a$ when used as a small observation radius will be indicated explicitly. The wall on the buried side is $q=f(s,\theta)=h(-s,\theta)$, $s>0$. We use the pair
$$
       W_A=-\sqrt{R_c}\,T_b(\Re U_A,\Im U_A)^{\mathsf T}
$$
with both real components, and $W_Q,P$ as in HA2. On a common baseline vertex chart of FA2 the leading series is $P=2cpq+\cdots$, $c_1>0$, $\mu_0=c_2/c_1$ and $\mu_0'$ has just two simple zeros, $0,\pi$. In the notation of HA3 now put
$$
   g^{ss}=1,\quad g^{\theta\theta}=R_c^{-2},\quad g^{s\theta}=0,\quad
   v^i=g^{ij}f_j,\quad H=1+g^{ij}f_i f_j,\qquad
   P_i^\nu=\partial_q P_i(s,f),\quad
   G=\frac{H P_1^\nu}{2s},\quad\mu=P_2^\nu/P_1^\nu .             \tag{JA.2}
$$
Indices on the metric run through $s,\theta$ and the metric is taken at $q=f$. Superscript $\nu$ in (JA.2) denotes just the indicated **coordinate** derivative. Use the actual smooth metric and truncate the target polynomials sufficiently far for each finite step, for example through $4m+100$ at even grade $m$. The resulting $G$ and $\mu$ have the same jets to the needed orders as in HA, with $G(0)=c_1$. They are smooth in $s$ with a fixed angular strip on a sufficiently small baseline chart at every fixed grade.

Use the triangular Green coordinates of HA3 for the discrepancy of $W_A$ against $P$ in **both** components at every positive integer, and for $W_Q$ against $P$ at every even degree. Denote the physical rows by $X_l$, the chamber rows by $Z_l^Q$, and use
$$
                  X_l,\qquad Y_l=Z_l^Q-X_l\quad (l\text{ even}) . \tag{JA.3}
$$
The $X_l$ on the right in the definition of $Y_l$ have the same numerical Green normalization as in (HA.3), so their singular face terms can be subtracted directly. For $l=2,4,6$ use HB2. At every even $l\ge8$ choose the two singular tests equal through relative degree three. Indeed the chamber correction through relative three is Laurent, has no log by LM2, and has the correct signed continuation on the buried wall by HB1. The possible half-space sine terms are free at these negative orders. Thus in the difference of singular face densities at the target the first possible relative order is four, with a log term of nonzero multiplier $L_l$ in (LM.2).

All further changes near the vertex are on the buried side only, flat at the join. Every finite step uses a collar where the preexisting graph is still **exactly the baseline graph** near $s=0$. The target stays the same and (JA.3) is a fixed real linear change of the jet discrepancies.


# The simultaneous principal system with two boundary inputs

## JB1. Ideal face inputs

At a fixed high even grade $m$ introduce two real inputs $F,B$ on the buried arm. The first is an ordinary graph height with weight $G$, so the height is $F/G$. The second is for the moment an ideal boundary response, pure in component two. In the sign of (HA.3) the singular face rule at the target is
$$
       \int s\,\partial_q K_l[\psi]\,
                     \big[(1,\mu)F+(0,1)B\big]\,ds\,d\theta .   \tag{JB.1}
$$
The second term corresponds to a field boundary datum $-2s B/H$ in the second component of both fields. The same singular rule is used for each test, with its proper $K_l$. In particular no independence of the two fields is being assumed here. The second input will be realized to the required accuracy by a common physical graph, using JD–JF.

Introduce a small scale $\delta$, $\epsilon=\delta^{m-9}$, and
$$
                u_i=\epsilon\delta^{1-i}.
$$
Use the real moments of $F$ and $B$ as in (HA.4), now applying the integrations to $F$ or $B$ directly. The moment $V_i$ is ordinary and $D_i$ uses one logarithm. First take the following independent even function labels, in both inputs:
$$
          V_l \ (1\le l\le m),\qquad
          D_{l-4}\ (8\le l\le m,\ l\ \mathrm{even}),\qquad D_{-1}.
                                                                    \tag{JB.2}
$$
Use units $u_i$ at the index $i$ of **each** of these labels. In $F$ alone take also the eight repeated-log labels of HC1, all in units $u_{-1}=\epsilon\delta^2$. Include a finite list of real disk parameters in the units $u_{-1}$, specified in JC. Require all other moments to vanish through the used orders:
* for $F$ take indices from $-17$ through $m+1$ as in HA3,
* for $B$ take indices from $-1$ through $m+1$.

In each case include every log power in the relevant singular products through that range, also any needed by the regular products of HE3. A common finite larger range of log powers can be used. The $F$ profile is implemented exactly by the smooth annular duals in K2 and HA3, with $t=s/\delta$ in a fixed open interval, bounded by $C\epsilon\delta^{-16}$ times powers of $1+|\log\delta|$ for bounded labels. Its fixed scaled derivatives satisfy the same bound. We do not use such a dual profile to impose $B$.

Scale the physical rows as follows:
$$
       X_l/u_l,\qquad
       Y_l/u_{-1}\ (l=2,4,6),\qquad
       Y_l/u_{l-4}\ (l\ge8\text{ even}).                         \tag{JB.3}
$$
In these rows we describe an operator on labels in their respective units. It keeps the terms of equal scale in the principal response (JB.1). Disk columns use their actual derivatives in the three lower $Y_l$. At higher rows and in $X_l$ their response is relatively small. Every other omitted coefficient of (JB.1) from the displayed labels is smaller by at least a factor $\delta$, with finite angular derivatives, as follows from the order checks below. Constants at a fixed grade can depend on the fixed target jets.

## JB2. The ordinary and logarithmic blocks

Each $X_l/u_l$ has the leading ordinary pair
$$
                   l(V_l^1,\ \mu_0 V_l^1+V_l^2)
$$
where superscripts denote the first and second inputs and the labels here are in their units. This follows from (HA.5). All other ordinary moments here have strictly smaller index. A half-plane test has no pole log, and has no log at degree zero or repeated log at any order. Thus the $X$ equations in this scaled map are invertible independently at each degree.

In $Y_l/u_{l-4}$ for $l\ge8$, the first possible difference of ordinary terms is at index $l-4$. It is a known expression on the already solved ordinary labels. By LM2 and the common test choices in JA2 the single log at this same index gives
$$
                  (l-4)L_l(D_{l-4}^1,\ \mu_0 D_{l-4}^1+D_{l-4}^2).
$$
All other terms are at smaller indices or involve the separately small $u_{-1}$ controls. This proves the inversion of all higher differences without a transport equation.

In $Y_2,Y_6$ the ordinary moments through index zero cancel by HB2. At four they cancel through index one, and $V_0=0$ was required in both inputs. A log at a nonpositive degree is absent in these tests. At $s\log s$ in (JB.1) only the half-plane log occurs. In $Y_2,Y_6$ the entire equal-scale principal response from $D_{-1}$ is therefore
$$
             -A_l^*(D_{-1}^1,\ \mu_0 D_{-1}^1+D_{-1}^2).
$$
The sign uses the subtraction in (JA.3). There is no ordinary label at index $-1$. The eight extra labels in $F$ give $B_l^*P^b$ in these two rows and $(C_4^4)^*P^a$ in the fourth row after subtracting the known contributions, by HC1. Here $B_l$ denotes (HB.5), distinct from the second input $B$. The two input components for $D_{-1}$ are now independent. Thus for each real component solve exactly system (HC.3), and then solve the fourth row as at the end of HC3. The coefficients and orders in (HB.1), (HB.4), (HB.6) give regular ordinary differential systems throughout. We need **no** system (HC.6) in this proof.

## JB3. A fixed smooth cokernel

At first allow all smooth even functions as labels in the three lower difference equations of JB2, without the disks. The image contains a closed finite-codimensional subspace. Indeed (HC.3) for both components is a regular periodic system, and so is the last equation with $(C_4^4)^*$. The finite matching constructions of HC2–3, including HC1 for realizing the intermediate pairs, suffice to give finitely many continuous scalar tests and an inverse on their common kernel, with the same finite-loss estimates on small closed strips. At this point the tests of a particular procedure may involve endpoint evaluations. Take instead the **actual cokernel** of the lower differential map on the original labels. Its image is closed since it contains the closed finite-codimensional subspace just obtained. Passing from the procedural kernel to the image costs only finite linear algebra. Choose finitely many smooth input columns giving a basis of the missing image directions modulo that kernel. They can be chosen trigonometric by approximation in the finitely many tested orders. After subtracting their finite-dimensional correction use the original inverse. This preserves all finite-loss bounds.

We prove that the actual annihilators have smooth densities. Write their three even distribution pairs as $\psi_2,\psi_4,\psi_6$. Testing with the second group of four labels of HC1 gives $C_4^4\psi_4=0$, since the intermediate pair $P^a$ ranges over every smooth pair and the other two rows are unchanged. This implies smoothness by the ordinary elliptic equation (HB.4), also on distributions by reduction to a regular first-order system and a smooth fundamental matrix. Testing the two independent $D_{-1}$ components next shows that $A_2\psi_2+A_6\psi_6$ is smooth, since the terms in the fourth row are finite differential expressions on those labels.

Put $W=B_2\psi_2+B_6\psi_6$. The first group of four labels of HC1 pairs $W$ with the intermediate input $P^b$. The transpose on these labels has smooth right sides coming from $\psi_4$, because the fourth-row contributions are finite differential expressions in the **original** labels. The leading labels alone give smoothness of $W_1+\mu_0 W_2$. Subtract its contributions on the other two labels. By (HC.2) the remaining scalar distribution $W_2/c_1$ pairs with two nonzero multiples of $\mathcal L_\gamma$ at distinct exponents, on arbitrary even smooth inputs after the invertible division by $c_1$. The two transposes therefore give smooth distributions. Their difference gives smoothness of $\omega'W_2/c_1$, and either one then gives smoothness of $(\omega W_2/c_1)'$. These statements are ordinary distribution equations on the circle by parity. Near a zero of $\omega$ divide by $\omega'\ne0$; elsewhere integrate the smooth derivative and divide by $\omega$. Hence $W$ is smooth.

The two equations for $\psi_2,\psi_6$ now have smooth right sides. To see regularity explicitly, use the first equation with $A_2,A_6$ to express the second derivative of $\psi_2$ in terms of derivatives of $\psi_6$ through six and lower derivatives of $\psi_2$. In the $B_2,B_6$ equation this makes the coefficient of the twelfth derivative of $\psi_6$ equal to $b_6-b_2/640\ne0$ by HB3–4. Reduction to a regular first-order system gives smoothness. This proves the assertion for every actual annihilator.

Call a basis of these tests $\mathcal T_0$. It is a fixed surjective real map from the three lower difference pairs $Y_2,Y_4,Y_6$ onto $\mathbb R^d$. It involves no higher jet data and no internal geometry. The strict rank condition for the disk parameters is that their $d$ columns in these tests form an invertible matrix. Under this condition they remove the scalar errors, after which their full lower response is subtracted. This gives a linear right inverse for the whole scaled map of JB2 with a finite derivative cost at each finite grade. The only inverse in this solver depending on the particular room is the fixed-dimensional disk matrix. Its uniform rank will be checked below.


# Securing the disk columns for two physical projections

## JC1. A finite-dimensional issue

Use the limiting system of HF1, with both projections in (HF.2). We prove that the comparison layer $S$ may be fixed so that the disk derivatives on $\mathcal T_0$ have full rank there. The signed geometry, the local comparison $w$, the entire exterior $E$ and $g$ are held fixed throughout this choice. It is made before U4–U6 and AF2 on actual passages. We use an inner wall patch on which the layer may be varied by a small smooth height, independently of the disk charts. The finite-dimensional layer selection below uses the observation by the author of the chamber-flow analysis for this stage that the transmission adjoint on the exterior is fixed by its poles and a zero boundary trace.

Suppose a linear combination of the tests annihilates all disk pairs for a given layer. Apply HF2 to this combination. The densities are smooth by JB3, so the regular adjoints there are in energy. The single-projection assertion in item 3 of HF2 is no longer needed and is not assumed. All other conclusions follow with both projected terms added. As in HF3, the disk inputs are independent in the two components, one on each disk pair. The zero conormal and trace on the corresponding open patch give
$$
                        P_S+D_S=0 \quad \text{in } S.            \tag{JC.1}
$$
In particular the trace of $P_E$ is zero on the entire open $\Sigma$ and also on the opposite wall. The incoming exterior adjoint $P_E$ is therefore uniquely determined by the selected pole coefficients: the difference of two choices with the same singular tests is an energy solution with zero Dirichlet values on all of $\partial E$ and zero incoming field from infinity in the homogeneous incoming radiation problem. The rim has zero surface measure, so ordinary exterior uniqueness by conjugation applies. Use common local cutoffs for the singular tests in all layer choices.

The possible data of $P_S$ on a fixed open patch of $\Sigma$ are consequently finite-dimensional **independently of the layer**. The exterior pole coefficients are linear functions of the finite test vector, and the jump of derivatives is a fixed combination of $g_1,g_2$ with two complex coefficients. More formally take the subspace of test vectors for which such an exterior solution with zero trace exists, with the unique linear assignment of that solution. Adjoin the four real jump constants. The data on the selected patch from these parameters prescribe at most one continuation into a connected layer by Cauchy uniqueness. We use only continuations that exist.

## JC2. One choice works for all candidates

Start with a common slightly reduced layer $S_0$ on a small patch of its buried face, with positive clearance for a thin collar there. Choose the patch and its $J$ partner off all disk, transmission, web and control choices. They can be taken inside an ordinary smooth surface chart, keeping all strict depth, separation and spectral margins of FA2. Let $S(t)$ be $S_0$ extended outward on these patches by $t$ times a fixed smooth nonnegative bump, positive in their interiors, zero outside, in a common normal chart. Use $t$ small and the same height on the partner. Every layer in the argument has the same seam germ and exterior. All extensions retain the layer topology, and any placement of ports in the rest of the inner face and routing away from these patches can be kept. In the simultaneous approximation of U4 the connected-remainder argument is unchanged by such a diffeomorphism.

Among the finite-dimensional possible germs on $S_0$ from JC1, consider the subspaces of solutions extending to $S(1/n)$ for sufficiently large integers $n$. This increasing sequence of subspaces stabilizes because the containing space is finite-dimensional. Fix $n$ in the stable range. Inside the added band of thickness $1/n$ times the bump, select finitely many points at which joint evaluation is injective on that stabilized subspace. Indeed if the remaining kernel is nonzero, a nonzero member cannot vanish on any open subband by interior continuation. Select a point where it is nonzero, decreasing dimension. Each point can have footpoint distinct from the preceding points and their partners by using smaller open subbands. The finite selection terminates.

Take $S$ with extension height the same bump times a smooth strictly positive function smaller than $1/n$, passing through those points with its buried face. This is possible by separate smooth interpolations of the finitely many interior height fractions and reflection. For the small-geometry margins one can arrange arbitrarily small derivatives through any **preassigned finite** order as follows. Choose in advance disjoint small footpoint neighborhoods with smaller interior neighborhoods, as many as the dimension bound and their partners. First take $n$ sufficiently large in the stable range. At each point selection use a still unused smaller neighborhood. A translated bump of fixed smaller support radius there gives the assigned fraction at the point by convex interpolation with a common constant fraction elsewhere. All derivative costs in that finite order are then $O(1/n)$. This is sufficient for the geometric choices and the gap by form continuity.

Every candidate $P_S$ in (JC.1) extends to some $S(1/N)$ because the chosen fraction has positive minimum, hence belongs to the stabilized subspace. By uniqueness its continuation through the selected boundary points agrees with its ordinary zero boundary values there. It is therefore zero. Equation (JC.1) gives $D_S=0$. In particular the physical poles vanish by their leading terms in the interior cone, and so do the chamber poles. Since the test system uses the invertible triangular changes of JA2 on the difference rows, all coefficients of the annihilator vanish. This proves full rank in the limit. Select $d$ fixed disk columns with invertible matrix and freeze the resulting layer for everything that follows.

## JC3. Actual margins

For the perturbed initial layer just chosen the approximation and convergence proofs of FA4 and HG1 apply to the two physical components and these finitely many columns. In particular one can choose actual initial rooms with $\mathcal T_0$ rank uniformly separated from zero. This uses only the convergence part of HG1, before its correction by HE5. The estimates for $w$ are the same since the layer and the comparison have identical wall germs. For later steps a strict low neighborhood of the column condition can be protected by the estimates of HE1–2: it needs finitely many low derivatives on the seam chart, the chosen disk parameters and their scaled derivatives as in (AF.6). No claim about an infinite-dimensional inverse of the limiting disk map is used.


# The quadratic boundary response

## JD1. The Eulerian formula

We work on a fixed $t=s/\delta$ interval bounded away from zero. At the beginning of a step the entire enlarged annular chart has the original smooth signed graph, with no prior motion there. The weighted equation is $L=0$ of HA2. Let $p_i$ denote the **actual** coordinate derivative $\partial_q W_i$ on the graph of either field. In this chapter lowercase $p_i$ are functions, not transverse coordinates. For a graph perturbation $q=f+\tau F_*$ write $W^{(1)},W^{(2)}$ for coefficients of $\tau,\tau^2$ of the Eulerian solution, with no factorial in the series. Then
$$
             W^{(1)}=-F_*p_i,\qquad
             W^{(2)}=-F_*\partial_q W^{(1)}
                                   -\tfrac12 F_*^2 W_{qq}        \tag{JD.1}
$$
on that arm. Retuning occurs on separate fixed charts. The two interior equations of these variations are homogeneous on the original domains. Near the rim all wall changes are away from the circle. These identities follow by differentiating on smooth charts and removing the coordinate transport terms, with the fixed-moment normalization unchanged on the reservoir tests. The Eulerian variations are energy fields on each fixed actual member. One can take the chart transport supported only in smooth wall charts disjoint from the rim and all passages, where the ordinary derivative estimates apply.

Write $C=g^{ij} f_{ij}$ in the notation of (JA.2). Twice differentiating the zero trace and using $L$ gives
$$
                H W_{qq}=C p_i+2v\cdot\nabla p_i.
$$
The inward conormal in the form measure $ds\,d\theta$ is
$\mathcal N=H\partial_q-v\cdot\nabla$ on boundary data, where the last gradient is tangential in $(s,\theta)$. If the first variation with boundary value $-F_*p_i$ has inward conormal $-\mathcal N(F_*p_i)$, then (JD.1) becomes
$$
 H W^{(2)}= F_*\,\mathcal N(F_*p_i)
               + F_*(v\cdot\nabla F_*)p_i-\tfrac12 C F_*^2 p_i.  \tag{JD.2}
$$
The first term here refers to the actual first response with the appropriate sign. We use a local expansion of that response below, including an error estimate. The cancellation of terms with $v\cdot\nabla p_i$ in (JD.2) is important.

## JD2. Oscillations and their local conormal series

Take an integer $\lambda$ nearest to $\delta^{-12}$. With $\phi$ a free common phase let
$$
 \kappa_j=a_j s+c_j\theta,\qquad
 (a_j,c_j)=(1,0),(0,1),(1,1),(1,-1),
$$
where the subscript on $c_j$ here is a carrier index only. Use the physical graph oscillation
$$
       F_* =2\sqrt{\epsilon\lambda}\sum_{j=1}^4
                   A_j(s/\delta,\theta)
                       \cos(\lambda\kappa_j+c_j\phi).             \tag{JD.3}
$$
The amplitudes are real for real inputs, smooth compactly supported in a fixed $t$ interval, analytic in angle at a step. Reflection interchanges the last two at $\theta\mapsto-\theta$; the first two are even. Thus $\phi=0$ preserves $J$. We also use complexification and the translated estimates of HE2 in the analysis, with the carrier phases kept separate from the slow amplitudes.

We state and prove the local expansion needed for (JD.2). Use a single carrier covector $\xi=(a,c)$ in this list or its negative. The leading conormal multiplier is
$$
          -\lambda\sigma(\xi),\qquad
       \sigma(\xi)=\sqrt{H g^{ij}\xi_i\xi_j-(v\cdot\xi)^2}.       \tag{JD.4}
$$
For a boundary datum $e^{i\lambda\kappa}b$ remove the exponential from the conormal. For any finite $J$ its local expansion has the form
$$
            \sum_{r=0}^J \lambda^{1-r} N_r(\xi)b .               \tag{JD.5}
$$
Here $N_0=-\sigma$, each $N_r$ is tangential differential of order at most $r$, with smooth coefficients depending on finitely many wall derivatives, and
$$
 \begin{split}
 N_1(\xi)&=\text{multiplication}+
                       i\,\partial_\xi\sigma\cdot\nabla,\\
 N_2(\xi)&=\text{orders at most one}+
              \tfrac12\partial_{\xi_i}\partial_{\xi_j}\sigma\,
                                              \partial_i\partial_j .
 \end{split}                                                      \tag{JD.6}
$$
The multiplication in the first line can be complex. Only its even carrier average will be needed.

Here are details of construction and error control. In $y=q-f\ge0$ the principal part has normal coefficient $H$, cross coefficients $-2v^i$, and tangential metric $g^{ij}$, evaluated with $R_c(s,y+f)$ off the wall. Substitute
$$
       e^{i\lambda\kappa}
       \sum_{r=0}^J\lambda^{-r} e^{-\beta z}U_r(z,s,\theta),
       \qquad z=\lambda y,\qquad
                    \beta=(\sigma-i v\cdot\xi)/H .
$$
The leading normal operator before removing the decay is $H\partial_z^2-2i(v\cdot\xi)\partial_z-g^{ij}\xi_i\xi_j$. It kills $e^{-\beta z}$ and after conjugation is $H\partial_z^2-2\sigma\partial_z$. Set $U_0=b$, and at each stage invert this last operator on polynomials, requiring $U_r(0)=0$ for $r>0$. It is invertible with that condition by descending coefficients. The source is polynomial by Taylor expansion in $y$ and differentiating the exponential. Each loss of one power of $\lambda$ permits at most one more tangential derivative on $b$. Taking the conormal gives (JD.5). For the top derivative symbols, insert the amplitude $e^{i\eta\cdot(s,\theta)}$ and compare with the same construction at $\xi+\eta/\lambda$ on a constant amplitude. The recursion is unique and the degree-$r$ part in $\eta$ at step $r$ comes only from Taylor expansion of $-\sigma(\xi+\eta/\lambda)$, giving (JD.6).

Cut off for $y$ larger than a sufficiently small fixed multiple of $\delta$, staying off the other chamber wall and in the fixed chart. The cutoff errors are exponentially small in $\lambda\delta$ with fixed derivative losses. In the remaining residual the first omitted order is $\lambda^{1-J}$. Each factor $z^d e^{-\beta z}$ and any fixed number of its derivatives is bounded by a constant times $e^{-c z}$, also on small complex translations. With each underlying amplitude derivative of order $l$ bounded by $C_l\delta^{-l-C_0}$, the residual through any fixed $k$ derivatives is bounded by
$$
     C_{J,k}\lambda^{1-J+k}\delta^{-J-2-k-C_0}
$$
times finite coefficient bounds, after enlarging fixed constants. This follows directly from the recurrence count through $J+2$ tangential differentiations and the Taylor remainders, using $\lambda\delta>1$. Background coefficients in the operator are the fixed chart coefficients. Input bounds $C_l$ can include the actual-field bounds of HE2 on the annulus and any fixed angular derivative losses. Thus the residual may be made $O(\delta^N)$ in any needed finite norms by choosing $J$ large depending on those orders and $N$. The convention on symbols below is to retain sufficiently many terms first, then impose sufficiently small powers of derivative losses on slow angular data as in JG.

To see that this gives the physical conormal variation, compare the local approximate solution for the first Eulerian boundary value to the actual derivative. In the physical problem the zero-boundary inverse of HE1 applies to the residual, using its small local norm. In the chamber the approximate extensions have zero fixed moments and meet the required traces. Their weak residual against either unscaled mode is $O(\alpha\delta^N)$ by the local $O(\alpha)$ energy, with the normalized fields as in U7. Equivalently Green's identity pairs each oscillatory boundary value against the conormal of the unscaled mode with this bound. Since the varied fields have been divided by $\alpha$, the matrix derivative requiring compensation is $O(\alpha^2\delta^N)$ by (F.8) or the corresponding Hadamard identity. Its compensation on the three remote patches has the same size, and the normalized chamber remainder is $O(\delta^N)$ in energy by U7. In the physical problem the remote contribution is likewise $O(\delta^N)$ in scaled units by HE1. This argument is applied to the whole first variation or separately to a carrier with the indicated factors, absorbing any fixed inverse powers in $N$. Local smooth estimates on the annulus give arbitrary fixed derivative accuracy in (JD.5) after increasing $N$. Since the extensions are supported off the rim, their first-order row outputs are smaller than any prescribed power by the same estimates on an inner collar of radius comparable to $\delta$. The exact statements here need only arbitrarily high **fixed algebraic** accuracy.

## JD3. The slow part of the quadratic trace

Use (JD.5) in (JD.2). Terms with nonzero phase gradient in a product have the exponential with a nonzero covector from the finite set $\pm\xi_j\pm\xi_l$. They can again be removed to any prescribed algebraic accuracy in the rows and the remote compatibility equations. Indeed apply the local extension just proved to their boundary data, whose derivatives after extracting the exponential have the same scaled bounds with a fixed extra power. This also treats radial-only phases. Terms of zero gradient are precisely the two opposite phases of a common carrier. Terms on the remote charts involving the first retuning or its first fields are negligible: the remote velocity at first order is $O(\alpha^2\delta^N)$, and there the first responses after the local extension have the scaled energy bounds just proved, hence the same fixed-patch smooth estimates.

For the opposite-phase terms the factors in (JD.3) give $\epsilon\lambda A_j$ multiplying $N_r(\xi_j)+N_r(-\xi_j)$ applied to $A_j p_i$, with factor $\lambda^{1-r}$. The order-one differential terms cancel at $r=1$. At $r=2$ the principal tensor is
$$
                       T=\sum_j A_j^2 \sigma''(\xi_j).
$$
The differential expression at this order is $\operatorname{div}(T\nabla\,\cdot\,)$ plus multiplication. Here the divergence and gradient use $ds\,d\theta$. To verify the first-order coefficient, the inward conormal has the local symmetry of the Green pairing. Use two of the cutoff extensions of JD2 with opposite phases and arbitrary fixed smooth compactly supported amplitudes in a wall subchart. Green's formula gives equality of their bilinear conormal pairings to arbitrarily high order, since the residuals have that accuracy. Comparing powers for this fixed subchart and letting $\lambda$ tend to infinity proves $N_r(\xi)^*=N_r(-\xi)$ for the formal bilinear transpose. Thus the sum sandwiched by $A_j$ is symmetric, with principal tensor from (JD.6). A symmetric scalar operator of order two minus the stated divergence has only order zero. The result holds as a local identity in the coefficients and hence for the scaled amplitudes too. The last two terms of (JD.2) are scalar multipliers on $p_i$.

It follows that the slow second-order boundary **value**, to any prescribed algebraic accuracy as above, has the common form
$$
       \frac{\epsilon}{H}\{\mathcal C p_i+\mathcal B p_i\},
 \qquad
       \mathcal B=\operatorname{div}(T\nabla\,\cdot\,)
                         +\sum_{r=3}^J\lambda^{2-r} B_r .        \tag{JD.7}
$$
The multiplier $\mathcal C$ may include terms from $r\ge3$. Each $B_r$ has order at most $r$ and uses at most $r$ total derivatives on the amplitude factors and its input, with fixed smooth coefficients. In scaled derivatives the multiplier is bounded by $C\lambda^2$ times fixed amplitude bounds. In particular no order-$\lambda$ first derivative is being ignored.

## JD4. Mean subtraction

In addition to $F/G$ in JB, use a single real mean graph height
$$
         F_{\rm av}=\frac{\epsilon}{H}
                  \left(\mathcal C+\frac{\mathcal B P_1^\nu}{P_1^\nu}\right)
                                                                    \tag{JD.8}
$$
on the annulus. The denominator has a positive multiple of $s$ there. The Eulerian first response to this height subtracts $p_i F_{\rm av}$. Formula (JD.7) on the target data thus has zero first component and second component $-2s B/H$ as in (JB.1), where
$$
      B=\epsilon \mathcal R,\qquad
      \mathcal R=-\frac1{2s}
                 [\mathcal B P_2^\nu-\mu\,\mathcal B P_1^\nu] .  \tag{JD.9}
$$
It will be essential to impose the moments on this **whole** $\mathcal R$ including the retained $B_r$ terms. Its leading differential part is
$$
      -\frac{P_1^\nu}{2s}\,
       \frac{1}{(P_1^\nu)^2}
                   \operatorname{div}((P_1^\nu)^2 T\nabla\mu).   \tag{JD.10}
$$
The terms from $r\ge3$ are lower powers in the scaled annulus estimates. Indeed the crude bound for each after division by $2s$ is $C\lambda^{2-r}\delta^{-r}$ in scaled norms, since $P_i^\nu=O(\delta)$ with the same scaled bounds. In particular the largest such coefficient is $O(\delta^9)$ before angular losses.

The combination (JD.8) also cancels the entire multiplier $\mathcal C$ on the **actual** pressures. The error in the remaining differential terms from replacing $p_i$ by $P_i^\nu$ will be estimated explicitly in JF. All heights are a single ordinary real graph for real data. The construction makes no supplementary change of boundary data in the physical equation.


# A positive family with independent moment directions

## JE1. The leading two-variable control

In (JD.10) the ratio $\mu$ has the expansion
$$
 \mu=\mu_0+\mu_2s^2+O(s^3),\qquad
    2\mu_2=-\tfrac16(\mu_0''+2c_1'\mu_0'/c_1).                   \tag{JE.1}
$$
Indeed the relative-two term of the increasing derivative of the target is $-(b^2+Y)c/6$ after factoring off $s$, with zero fourth sine as in L2. The leading derivative is $2cs$. This gives (JE.1). In particular $\mu_2$ is nonzero at the two zeros of $\mu_0'$.

Use tensor entries
$$
          T_{ss}=X(t,\theta),\qquad
          T_{\theta\theta}=D(t),\qquad
          T_{s\theta}=s U(t,\theta),\qquad t=s/\delta ,
$$
with $X$ even, $U$ odd and $D$ independent of angle. Then the leading part of $-\mathcal R/c_1$ in scaled variables is
$$
 \mathcal R_0=
 (3+t\partial_t)(2\mu_2 X+\mu_0' U)
                       +(\mu_0''+2c_1'\mu_0'/c_1)D .             \tag{JE.2}
$$
To see this, the radial component in the divergence in (JD.10) has the factor $s^3(2\mu_2 X+\mu_0'U)$ times $4c_1^2$ at first order, and the angular component has $4c_1^2 s^2 D\mu_0'$. Terms with the other occurrence of $sU$ in the angular component cost two further powers. The error from these expansions and from $r\ge3$ in JD4 is $O(\delta)$ on any fixed $t$ interval in fixed norms with finite angular losses. This applies also on bounded complexified parameter neighborhoods where the slow amplitude formulas below are analytic.

For every moment required of $B$ in JB1 define the normalized outputs
$$
    \mathfrak m_{ik}=\int t^{-i}(\log t)^k\mathcal R(t,\theta)\,dt ,
                         \qquad i\ge-1.                           \tag{JE.3}
$$
Conversion to the actual $s$ moments uses $u_i$ and the triangular binomial rule of LM1. In scaled equations its matrix and inverse cost powers of $1+|\log\delta|$. For a test $w=t^{-i}(\log t)^k$, integration by parts gives
$$
 \int w (3+t\partial_t)X\,dt=
 (i+2)\int wX\,dt-k\int t^{-i}(\log t)^{k-1}X\,dt .              \tag{JE.4}
$$
The diagonal $i+2$ is positive for the whole range. Thus if $X$ and $U$ can vary independently on a compact inner interval, the moments of $-c_1\mathcal R_0$ are onto. Indeed prescribe the moments by the triangular inversion and the K2 duals. For the coefficient $2\mu_2 X+\mu_0' U$ use a real even scalar parameter function $V$ with
$$
       X-X_0=\frac{2\mu_2}{4\mu_2^2+(\mu_0')^2}V,\qquad
       U=\frac{\mu_0'}{4\mu_2^2+(\mu_0')^2}V .                   \tag{JE.5}
$$
This gives the required parity and a fixed inverse on a small angular strip by (JE.1). Take $V$ to be a sum of the radial duals, with the corresponding finite list of even angle functions as parameters.

## JE2. Vanishing base moments with a positive tensor

A zero base for (JE.3) at leading order must permit both signs of all the variations in JE1. The presence of index $-1$ makes this a nontrivial positivity question. We give an explicit choice.

First on $1<t<\infty$ take $X_\infty=t^{-5/2}\chi(t)$ where $\chi$ increases smoothly from zero at one to one at two, flat at both ends of the transition. Use, for instance, the ordinary quotient of the two positive flat functions $e^{-1/(t-1)}$ and $e^{-1/(2-t)}$ on $(1,2)$, namely the first divided by their sum. Let
$$
                D_\infty=(3+t\partial_t)X_\infty/6 .
$$
Both functions are positive for $t>1$, with smooth square roots flat at one. The latter follows directly near one by factoring $e^{-1/(t-1)}$ times smooth positive factors and at most a fixed power of $(t-1)^{-1}$ in the square roots. The condition (JE.1) makes (JE.2) identically zero for these functions with $U=0$. Every needed moment including $i=-1$ is absolutely integrable even with the log powers. Cut both functions off with the same smooth square cutoff equal to one through a large radius $R$ and zero by $2R$, a fixed function of $t/R$ at the transition. The moment errors tend to zero as $R\to\infty$, including the derivative term by (JE.4) or direct differentiation.

Now correct $D$ alone on a fixed open interior interval, say $3<t<4$, by the finite radial duals to impose all the moment equalities
$$
      \int w\,D =\tfrac16\int w(3+t\partial_t)X_0
$$
exactly for the compactly supported $X_0$. The corrections are arbitrarily small through any fixed derivative orders for large $R$, since the duals are fixed. Thus $D$ stays positive on the interior of support, with smooth square root. By (JE.1) these are the required zero moments at the base. Keep $R$ and the profiles fixed for the finite grade. The signs in (JE.1) are responsible for this cancellation. A purely signed, nonpositive tensor could not serve as the quadratic amplitude tensor.

## JE3. Realization by the four waves

The tensor above is realized exactly by the Hessians in JD3 for sufficiently small parameters. For the two coordinate covectors the Hessian of the positive homogeneous norm $\sigma$ has kernel the corresponding coordinate direction and is strictly positive in the other direction. Thus the first two carriers give independent diagonal entries, with smooth positive multipliers. At $s=0$ the other two Hessians have opposite nonzero mixed entries, and these signs and margins persist for small $s$. On an interval compactly inside $t>1$ take a small smooth square bump positive over all supports of the dual controls in (JE.5). Split it between the two mixed directions with positive coefficients cancelling their mixed entries. More explicitly, write the entries as $h_+,h_-$ with opposite signs and use weights equal to the bump divided by $|h_+|,|h_-|$, respectively. On the real baseline $|h_\pm|$ means its fixed sign times $h_\pm$, with the same holomorphic formulas on the strip. Change the weights by adding $sU/(2h_\pm)$ on the compact interior supports. The combined off-diagonal entry is $sU$. Subtract their diagonal contributions from the required $X,D$ and fill the remaining strictly positive interior diagonal entries by the two coordinate waves. Their amplitudes are the positive square roots of the resulting weights. Off the changed supports take the known smooth roots times the corresponding smooth metric factors. In the mixed directions use the original smooth bump root there as well. The parity under $\theta\mapsto-\theta$ interchanges the two mixed weights and preserves the diagonal ones by (JD.4).

All operations are analytic on a fixed small complex neighborhood of the control amplitudes at the chosen grade, with fixed scaled radial derivative bounds and finite angular losses. This follows from the strict interior margins on the supports of changes and the explicit roots off them. In particular (JE.2)–(JE.5) give an invertible linear leading system for the moments, with errors $O(\delta)$ before angular losses, while the tensor comes entirely from the single real height (JD.3).


# Uniform estimates for one angularly averaged step

## JF1. Scale convention

Fix an even grade $m\ge512$. Work at an actual background with the complete doublet and the fixed low margins in JC3 and HE1. All earlier seam supports are outside an enlarged collar of the new annulus. On the smaller untouched collar the chart and all graph coefficients equal those of FA2. Suppose the original discrepancies through $m-2$ are at most $\delta^{4m}$ in the finitely many needed angular orders on the working strip. Orders and strip selection are specified in JG–JH. No smallness is required of the next rows $X_{m-1},X_m,Y_m$.

We state estimates with the following convention. For a fixed grade, an estimate with power $\delta^\rho$ can carry a fixed polynomial in $1+|\log\delta|$, fixed finite bounds of the starting background and its inverse neighborhoods, the inverse untouched radius, the norms of slow angular inputs in finitely many higher orders, and the inverse width losses of the step. These factors are denoted by $C_*$. They are polynomials at fixed finite orders, with exponents chosen before the small scale. They do not include uncounted inverse powers of the new radial scale or the new carrier frequency. In applications the factors relevant to the error estimates control bounded input sets and a fixed finite number of derivatives. We arrange $C_*\le\delta^{-1/30}$ for those estimates by JG–JH. For example a fixed loss of $k$ angular derivatives costs a factor at most $C_k\Delta^{-k}$ from a strip loss $\Delta$. The same notation for analytic maps includes first derivatives on slightly smaller input balls by Cauchy's formula. Background estimates in this convention follow from HE1–2 and K4, using a collar prior to the new annulus for the polynomial bounds at its edge. All singular tests and residuals can be cut off in that earlier collar.

Take the graph perturbation given by the sum of
$$
                    F_*+F_{\rm av}+F/G                           \tag{JF.1}
$$
and the disk parameters of JB1. Retune the actual three control variables. In (JE.3) let $M$ denote the list of normalized moments of $\mathcal R$ and let $M_*$ be their target values in the $t$ convention, determined by the second-input labels of JB2 and zeros elsewhere. Thus the transformation between the desired $s$-moment labels in their units and $M_*$ has only powers of $1+|\log\delta|$. Include as extra equations
$$
                               M-M_*=0.                          \tag{JF.2}
$$
The variables are the bare scaled labels of JB1, the repeated-log parameters and disk parameters in their units, and those of (JE.5). In implementing the repeated-log labels one may use their full eight functions, applying the linear right inverse of HC1 only in the solver.

Form the true scaled output using (JB.3), averaged over $\phi$ in (JD.3) **after** solving each complete geometry. Subtract from this average the target singular rule (JB.1) for just the pure second input whose moments are the difference $M-M_*$ converted back to $s$. Use through index $-1$ with all logs. Include also the pole-free physical transpose at that last ordinary index, as specified in JF2. This is a row operation on the augmented system, of at most polynomial cost in $1/\delta$. It removes, for example, the possible ordinary index-zero response in $Y_4$ even at trials with inaccurate moments. It will be undone in JG.

**Step estimate.** On bounded small sets of slow inputs this augmented output is
$$
               \text{scaled starting error}+\mathcal P V
                                 +O(C_*\delta^{1/4}),            \tag{JF.3}
$$
including the derivative of the error term. Here $V$ is the list of variables just specified, the starting error is zero in the extra equations, and $\mathcal P$ is the linear map of JB2 on the physical equations, with leading extra equations given by the moments of $-c_1\mathcal R_0$ minus $M_*$. The maps use the exact disk columns on the low differences. The zero of the leading moment equations at the tensor base is JE2. In particular $\mathcal P$ has a right inverse with only the fixed finite losses and factors of JB3 and JE1, and logarithmic powers. In (JF.3) all bounds are in the slow angular norms, valid on the smaller strip after the finite losses. We prove the estimates, including the use of that strip.

## JF2. Linear terms and the two Eulerian variations

The true physical derivatives along $F/G$ have singular rule (JB.1) with the actual pressure factors before replacement, as in HE3. Include the pole-free transpose and the remote terms there. For the chamber and retuning these terms vanish on the retained labels through exponent 17 by HE3. For the smooth physical transpose the products are smooth, and **no** ordinary label of index zero or below is used for $F$. Thus the regular terms also vanish through that order, in both components, without a cross-component estimate. The remainders for profiles of size at most $C_*\epsilon\delta^{-16}$ are bounded by $C_*\epsilon\delta^{2+1/3}$ using the $s^{17+1/2}$ remainder of HE5. The disk derivatives have their full measured values. Except on the three low differences their scaled sizes are at most $C_*\delta$ because $u_{-1}/u_1=\delta^2$ and $u_{-1}/u_4=\delta^5$.

On the enlarged new annulus the coordinate pressures satisfy
$$
             p_i-P_i^\nu=O(C_*\delta^{m-2-1/4})                 \tag{JF.4}
$$
in the needed fixed angular and scaled radial norms. Indeed the discrepancy through degree $m-2$ is at most $\delta^{4m}$ before the fixed finite differential losses. All lower expansions are determined by those coefficients with the fixed wall jets, and their log factors cost only fixed powers. The next degree of the field is $m-1$, with derivative of order $m-2$. The estimate follows by E and its annular derivative bounds, or ordinary Taylor for the smooth field. Log powers are absorbed by the indicated slack. For $F$ the large negative-index profiles cannot be estimated just by (JF.4) in the top rows. Use their moments instead. Each of the low differences uses pressure coefficients at most through degree $6+19$, so all replacements there cost only the small lower discrepancies. In the high rows all selected moments coming from the extra repeated-log profiles have size $u_{-1}$, regardless of the profile supremum. Their coefficients can be bounded without replacement, making them small after scaling. The remaining $F$ labels in (JB.2) give profiles bounded by $C_*\epsilon$ in scaled orders, for which (JF.4) is sufficient. In fact in any row $l$ the direct boundary error is at most
$C_*\epsilon\delta^{m-2-1/4-l}$
using the pole size $O(C_*\delta^{-l-1})$ over an interval of length $O(\delta)$. This is small in all the units (JB.3). Applying the ideal singular rule now gives exactly the $F$ terms of JB2 up to $O(C_*\delta^{1/3})$ after scaling, by its order checks.

Next combine the actual linear derivative from (JD.8) with the quadratic coefficient in (JD.3). Use JD2–3 through a sufficiently high finite order for errors below $\delta^{10m}$ after the needed row extractions. In applying the local extensions, a fixed extra power of smallness can always be arranged before the finite derivative losses. To make the order choice explicit in principle, first fix the row list, the finite number of derivatives needed for the response tests, and the algebraic accuracy. The oscillatory product terms can be treated by a new extension of a fixed sufficiently high order, since even the differentiated first series has scaled size at most a fixed power of $\lambda$ at that required order. Choose the first series sufficiently far for these uses. The bounds on higher fixed derivatives of the **slow** data and the finite costs of all chosen truncations are then included in $C_*$. The factor $\lambda^{1-J}\delta^{-J}$ in JD2 gains eleven powers per step, so the unscaled carrier differentiations of fixed order do not obstruct this choice.

The slow trace remaining from (JD.7) and (JD.8) has exactly the target pair $(0,-2sB/H)$ of (JD.9), up to an actual pressure replacement error bounded by
$$
                         C_*\epsilon\delta^{m-4-1/4} .           \tag{JF.5}
$$
Indeed the multiplier cancels even before replacement, the order-two term costs $\delta^{-2}$ on the error of (JF.4), and higher retained terms cost at most this power by $\lambda^{2-r}\delta^{-r}$. The same bound holds with fixed scaled and angular derivative losses and the coefficient $(\mathcal B P_1^\nu)/P_1^\nu$ in the scalar subtraction also costs $C_*\delta^{-2}$. The error in row $l$ is at most (JF.5) times $C_*\delta^{-l}$, negligible in all units. The target slow traces are bounded by $C_*\epsilon\delta$ by JE1, including the $r\ge3$ terms.

Here are the bulk and compatibility estimates for these traces, which are not assumed to be the first shape derivative of any wall. For the chamber the actual second Eulerian term satisfies the homogeneous interior equation, has zero reservoir moments, and has boundary data from (JD.1) plus its remote compensation. Pairing against the normalized doublet computes the three symmetric matrix entries for that compensation. Before normalization the coefficient matrix to be cancelled is bounded by $C_*\alpha^2\epsilon\delta^3$: use one pressure $O(C_*\delta)$, the combined slow trace $O(C_*\epsilon\delta)$, and the arm length $O(\delta)$. Oscillatory and remote first-variation terms have already been bounded in JD2–3. This calculation is made on the **combined actual variation**, to which the exact compatibility applies. It never asserts that a prescribed independent pair of traces has zero skew compatibility. The resulting remote derivative has the same bound by the uniform matrix inverse. In every measured row the cost of this compensation is at most $C_*\epsilon\delta^3$ by the normalization bounds of HE3. For the remaining local bulk terms use the regular transposes of HE3. In the chamber their conormals vanish at least linearly, giving the same estimate. In the physical problem the regular transposes are smooth, so only the constant term on the arm need be retained through order $\epsilon\delta^2$. Its integral against $s B$ would use the ordinary moment of index $-1$ of $B$.

For that reason include in the row operation of JF1 the pairing of the constant regular physical conormal with the pure second trace $-2s B/H$ at index $-1$, including the fixed metric factors at zero. This is an operator on the ordinary entry of $M-M_*$ at that index, whose desired value is zero. It is evaluated on the starting background. It has the finite angular loss of the regular Taylor term proved in HE5, by the identical transposition and rotation argument for either input component. The next Taylor order costs $C_*\epsilon\delta^3$. No additional compatibility or smoothness of the uncorrected true gradient is used.

In the singular integral of the pure second input, the terms beyond index $-1$ cost at most $C_*\epsilon\delta^{2+1/3}$ by the next integer power with finite logs. The entire retained part at the trial moments is replaced by its value at the prescribed moments by the augmented row operation, including the ordinary index zero in $Y_4$. Consequently all that survives in the leading map is the second-input rule of JB2. Equations (JE.2)–(JE.4) give the extra rows with $O(C_*\delta)$ error. This proves the estimate for the indicated linear and quadratic coefficients.

## JF3. Nonlinear tails and translation of the average

Here is a uniform direct estimate for all remaining terms. On real charts the carrier has first-order graph norm at most $C_*\sqrt\epsilon\,\delta^{-18}$ since $\lambda^{3/2}\le C\delta^{-18}$. All other graph heights and the disk variables together cost at most $C_*\epsilon\delta^{-25}$ in that norm, by (JD.8), JB1 and the scaled derivative bounds. Use an ordinary cutoff extension supported in the enlarged annulus, with one radial derivative costing $O(\delta^{-1})$. This is enough on an inverse-polynomial Lipschitz neighborhood by HE1 and U7, since retuning and the physical inverse use form norms. The actual fields are bounded there in local energy. On an untouched smaller chart of radius comparable to $\delta$, the row extraction through order $l$ costs at most $C_*\delta^{-l-C}$ with a fixed absolute loss; one may take $C=6$ by the following details.

Take a complex scalar polydisk in the two perturbation sizes, with radii an inverse-polynomial constant divided by the two preceding bounds. The low form margins and local energy bounds persist. To get angular derivatives on a smaller collar without charging a power per derivative, take the translated calculation of the phase average. For real $\zeta$ rotate the angular coordinate with cutoff in a baseline chart containing **all the new supports** and vanishing before the earlier controls. In the core replace $\phi$ by $\phi-\lambda\zeta$. The carrier phases are then unchanged and only the slow amplitudes and baseline data are translated. Real translation is a true reparametrization, and complexification of these formulas uses polynomial bounds on the old chart and its cutoff, measured before choosing the new scale. The energy solutions therefore have analytic dependence on $\zeta$ on the slow strip with the same scalar radii up to $C_*$ factors. For real translations the fields at the inner collar are those evaluated at $\theta+\zeta$ with the shifted phase. Integrating in $\phi$ gives the translated average. Hence the fields **averaged** on the inner chart have all required angular energy derivatives there with the usual slow width losses only. The same holds for the nonaveraged equations with the rapid phase shifted when applying JD2–3: the local coefficient formulas and the estimates for the transported problems are uniform after the slow translation, differentiating the slow data or using the weak estimates against a fixed angular test as in HE5. We detail the bounds for such tests below.

Rescale just the transverse coordinates in the untouched chart. For the averaged fields, transverse Poincaré and the preceding angular bounds give the scaled coefficient bounds of HG2 or K4, even starting just from bounded local energy, with factor $\delta^{-l}$ times logs and the slow losses. This justifies the preceding extraction bound. For the nonaveraged linear and quadratic calculations on a translated boundary line, estimates of high local residuals against a fixed angular test and its finite derivatives require no angular regularity of the rapid solution. Green's formula applies on the translated problem by continuation from the real shifts. The remaining volume terms are paired against the regular transposes. Equivalently the local extensions from JD2 can be subtracted before that pairing. In the core the twisted calculation on each boundary line still has precisely the local operators in JD1–3 with translated walls and amplitudes. The high oscillatory errors are uniform in phase with the stated residual bounds and polynomial weak-test costs. Integration over the phase recovers the translated averages. A uniform norm estimate on a smaller slow strip follows from the weak bounds on its two boundary lines by summing Fourier coefficients with the extra exponential decay from the strip loss. Thus only fixed slow losses are charged in JF2 as well.

Cauchy's estimate in the two scalar variables now charges the omitted terms in the actual averaged row $l$ by at most
$$
 C_*\delta^{-l-6}\left(\epsilon^{3/2}\delta^{-54}
                +\epsilon^{3/2}\delta^{-43}
                +\epsilon^2\delta^{-50}\right).
$$
The three costs are the cubic carrier terms, cross terms and the remaining mean terms. For $l\le6$ divide by the smallest unit $\epsilon\delta^2$. For later rows divide by at least $\epsilon\delta^{5-l}$. With $\epsilon=\delta^{m-9}$ and $m\ge512$ all are smaller than the error in (JF.3). Only the explicitly computed second variation of the carrier needed to be retained. The auxiliary subtraction is an explicit expression on the controls and has no such tail. All estimates remain uniform on small complex balls in slow parameters, with the same finite derivative allowances, because the roots in JE3 have fixed margins and the variational problems are analytic with the real components complexified separately. This proves (JF.3).


# Removing the phase average on each finite scale

## JG1. A quantitative step

Fix the grade $m$ as in JF1. The finite orders needed there, in the solver JB3, the old wall and column estimates, and any prescribed finite low protection orders can all be chosen before $\delta$. In this chapter $K\ge2$ bounds these finite data on the previous chart, including a reciprocal initial angular width for local translations, the reciprocal radius of the untouched collar, the finite margins and the needed disk and field estimates. It can be increased by fixed grade-dependent constants. For clarity about polynomial dependence, the coefficients in the singular traces are finite differential expressions on fixed jets. The old inverses are used in energy bounds and fixed translated neighborhoods, as in HE1–2. High derivatives of the starting room are needed only on the old vertex chart and the fixed control patches. On the actual new annulus the equation and graph coefficients are fixed. Thus $K$ need not bound any unrelated passage derivatives. The arbitrary fixed truncations in JD–JF and the number of angular losses are fixed at this grade. All powers in $C_*$ are now fixed.

There are constants $D_m>1,\ \zeta_m\in(0,1/10)$ such that if
$$
             0<\delta<K^{-D_m}                                  \tag{JG.1}
$$
and the lower row assumption of JF1 holds on the required strip, then one step gives, on the **actual** room with $\phi=0$,
$$
       \max_{l\le m}\{\|X_l\|,\ \|Y_l\|\}
                          \le \exp(-\delta^{-\zeta_m/2}).         \tag{JG.2}
$$
Only even $Y_l$ are used. The norms in (JG.2) are at least the suprema on $|\Im\theta|\le c\delta$ with a fixed small $c>0$, which can be taken smaller for each grade. After a fixed finite number of derivative losses the same bound holds on a smaller such strip. The powers and constants in (JG.1) may be enlarged at each grade. We give the construction.

Use a slow initial width $w=\delta^{\zeta_m}$. Reserve part of it for the final estimates and split the remaining width into $L+2$ equal blocks, $L=\lfloor\delta^{-\zeta_m}\rfloor$. Within each block use a fixed finite subdivision for the estimates and their derivatives, so the individual losses are comparable to $\delta^{2\zeta_m}$. Use closed-strip suprema on all variables, controlling radial profiles by the fixed formulas and scaled derivatives. Before shrinking, one can also start at a fixed multiple of $w$, available by (JG.1) since $D_m$ can be taken sufficiently large after choosing $\zeta_m$. Choose $\zeta_m$ small enough and $D_m$ large enough that each of the finitely many polynomial factors occurring in JF, in its derivative estimate, and in the linear solver is at most $\delta^{-1/30}$, including fixed constants and log powers. This is possible: for a factor $K^P(1+|\log\delta|)^P\Delta^{-P}$ with finite $P$, first make $2\zeta_m P$ small, then $P/D_m$ small. Use this also for any fixed products of factors needed below. This explains the choice of powers in JF1.

Let $\mathfrak F$ denote the augmented map of (JF.3), and $\mathcal J$ the linear right inverse of $\mathcal P$ there. At $V=0$ in its variables the tensor is at the positive base. The initial error in the scaled upper rows is small since $u_m=\delta^{-8}$, $u_{m-1}=\delta^{-7}$ and $u_{m-4}=\delta^{-4}$. In the lower rows $\delta^{4m}$ suffices. The extra rows have zero principal starting value. Hence $\|\mathfrak F(0)\|\le\delta^{1/5}$ after an initial width block and decreasing $\delta$. Iterate
$$
                    V\longmapsto V-\mathcal J\mathfrak F(V).
$$
Each change costs at most $\delta^{-1/30}$ times the current error on its allocated block. In the next error the linear part cancels exactly, and the derivative estimate for the remainder in JF3 gives a factor at most $\delta^{1/7}$ multiplying the previous error. The estimates hold on the segment of the change because all iterates stay in the original fixed small input ball by summing the costs. Equivalently one may take a smaller ball first and apply the Cauchy estimate for the nonlinear error on an enclosing ball. This is a finite iteration, with no assertion of a fixed-width inverse at the carrier scale. All maps preserve reality and the assigned parity at the averaged equations, since reflection interchanges $\phi$ and $-\phi$.

After $L$ steps the error is bounded by $\delta^{L/7}$ on a fixed fraction of $w$. Undo the row operation and scaling of JF1. These cost at most fixed powers of $1/\delta$ including the finite derivative losses of the regular index-$-1$ term. Thus for all unscaled rows the angular averages are bounded by
$$
                    \exp(-2\delta^{-\zeta_m/2})
$$
on a remaining slow strip, with room for polynomial factors. The pressure and spectrum on which this computation was based are exact for each physical trial. We next remove the averaging completely.

## JG2. Two distinct angular shifts

Let $F(\theta,\phi)$ denote one unscaled true row on the final trial of the step. We use its double Fourier coefficients $F_{lk}$ in the two periodic variables with the usual positive exponential convention. There are two bounds
$$
  |F_{lk}|\le C\delta^{-P_m}e^{-c_m w|l-k\lambda|},\qquad
  |F_{lk}|\le C\delta^{-P_m}e^{-c_m\delta |l|}.                    \tag{JG.3}
$$
For the first bound translate the angular argument and compensate the phase as in JF3. For real $\zeta$ the row computed in the translated chart equals $F(\theta+\zeta,\phi-\lambda\zeta)$. The extracted coefficients on that chart exist and are bounded on the complex disk of shifts of radius a fixed fraction of $w$. In fact all the slow amplitudes and mean profiles on the chart still obey the bounds used in JF3, with no exponential cost from the carrier since it is unchanged. The old charts at the transition admit these translations by (JG.1). For a fixed phase one does not need slow angular estimates on individual rapid solutions: the global graph has polynomial bounds in $1/\delta$ in each required fixed derivative order even on these compensated shifts, as every rapid derivative costs at most $C\delta^{-12}$. Thus HE2 gives the claimed polynomial bound on coefficient extraction. Fourier integration at real shifts yields $F_{lk}e^{i(l-k\lambda)\zeta}$, hence gives the first inequality by analytic continuation of this scalar identity.

For the second bound keep the phase fixed and translate only on the **untouched inner collar** of radius a sufficiently small multiple of $\delta$. Its chart has analytic angular coefficients of the original baseline, and does not meet the oscillatory supports. The shift times the gradient of the cutoff is small for $|\zeta|\le c_m\delta$. One can apply the local Dirichlet lift proof of FA5 separately in the chamber quadrant and smooth half-space charts: the homogeneous local inverse with zero artificial outer trace is coercive by transverse Poincaré on this small collar, and remains bounded for such shifts by small form perturbation. Use the original solution as the lift before translating, with the cutoff zero near the artificial boundary. Its local energy has the uniform bounds of HE1. Coefficient extraction on the inner chart then costs a fixed power of $1/\delta$, giving the second bound in (JG.3). The estimates extend to the two-component version of HA since the translations use identical equations for both real components.

Taking an appropriate fraction of each exponential in (JG.3) leaves a summable majorant of the form
$$
      C\delta^{-P_m}e^{-c'_m\delta |l|}
                             e^{-c'_m\delta\lambda |k|},
$$
because $w>\delta$ and $|l|+|l-k\lambda|\ge\lambda |k|$. All nonzero $k$ contribute at most a polynomial times $\exp(-c'_m\delta\lambda)$ to any fixed derivative norm on a smaller strip of width comparable to $\delta$. The $k=0$ terms were made small in JG1. This proves (JG.2) at the true phase $\phi=0$. The use of the scalar phase is essential here: a small averaged error alone would not imply even one small simultaneous real trial.

## JG3. Sizes needed in the next step

For each nonnegative integer $r\le\lfloor m/100\rfloor$, the changes of the graphs can be required bounded by $\delta^{m/4}$ through order $r$, and the same is true of the scalar controls. Indeed the carrier costs at most
$$
         C_* \delta^{(m-9)/2-6-12r}
$$
there. The mean and the other profiles cost at most $C_*\delta^{m-9-24-r}$ in those orders with the slow losses included. The real retuning parameters follow from U7 and (AF.6) with the bounded list of directions, or the analytic inverse about the initial shapes. All these upper bounds suffice at $m\ge512$ by decreasing $\delta$ as in (JG.1). For any other fixed finite list of orders required at this or the next grade the graph bounds cost at most powers of $1/\delta$. Complex translation at a width a fixed small multiple of $\delta^{12}$ is available on the new graph even without phase compensation, since the amplitudes are holomorphic on a fixed fraction of $w$ and the former charts have a larger available width. Using the same low form margins preserves this neighborhood for the inverse estimates. The constants needed for the next application of (JG.1), **at either of the grades $m,m+2$**, thus cost at most
$$
                          \delta^{-P_m'}                          \tag{JG.4}
$$
for some fixed grade-dependent exponent. Here one includes all required finite orders for those two applications in the old data estimates before choosing $\delta$, or uses the explicit smooth radial profiles, slow-strip Cauchy bounds, and K4 on the new untouched inner collar. The latter argument for coefficient bounds uses only local energy there and the fixed wall. The preceding graph amplitudes in any additional finite orders of a fixed next grade are bounded by the old factors and explicit powers, since all earlier support changes can simply be kept outside the next angular translation chart. No uniform control of the high derivatives across grades is used.


# Passing to the simultaneous exact jets

## JH1. Scheduling the scales without a uniform estimate in grade

Take any starting even grade $m_0\ge512$, large enough for all the fixed low orders in JC3, HE1–2, U9 and the desired finite graph and pressure protection orders, with $\lfloor m_0/100\rfloor$ above these orders. At each stage use (JG.1) at grade $m$ to obtain (JG.2). At the next stage use grade $m$ or $m+2$ on a smaller annulus. We justify that the required bookkeeping is possible, despite the lack of any growth estimate on the constants as $m$ increases.

For a given grade $m$ and next grade $h\in\{m,m+2\}$ take
$$
                   \delta_{\rm next}=\delta^{A_{m,h}}
$$
with fixed sufficiently large $A_{m,h}\ge 2$ depending on these grades. Use (JG.4) to obtain (JG.1) for the next step. Make the next support, including its cutoff extensions and the outer edge of its translation chart, disjoint from the new support just used; the translation chart need only reach inside the untouched collar of the preceding step. The fixed $t$ intervals and strip width requirements at grade $h$ are accommodated by increasing $A_{m,h}$ and imposing a sufficiently small threshold on $\delta$. In particular the slow width of the new step can be made smaller than the derivative width of the previous error estimate. The bound (JG.2) is then below $\delta_{\rm next}^{4h}$ in all the fixed orders required because it beats every fixed power of $\delta$; use the strip of (JG.2) and Cauchy's estimates for any additional derivatives. All these comparisons require only $\delta$ below a positive grade-dependent threshold. In taking (JG.4) the current low geometric, inverse and disk margins are held in fixed smaller neighborhoods. The high-order graph bounds in the immediate vertex chart are those of the untouched baseline until use of the current step.

At the first use of a grade make its scale small enough to allow repetitions at this very grade. This is possible initially by JH2 and thereafter by requiring the preceding scale below a further fixed threshold for the pair of grades. Repeating a grade with the fixed exponent $A_{m,m}$ decreases the scale to zero, so in finitely many repetitions one can pass to $m+2$ while retaining the right to repeat at the new grade. Only the constants for the indicated finite transitions are involved in each comparison. This inductive schedule makes the grades tend to infinity. It never assumes that exact vanishing at a finite step has been obtained.

## JH2. Starting and protecting the construction

Fix the positive arm and local pair of FA2 and the layer and disk list of JC2. For any desired finite pressure order and tolerance choose $m_0$ first as in JH1. Use the actual initial approximations of JC3 at an observation radius $a$ of U4. Before any new annular motions the following statements hold:

* The two components of the true single-material field and the normalized chamber pair have discrepancies smaller than all powers of $a$ through any prescribed finite grade on a strip of inverse-polynomial width, in all required fixed orders. This is the first part of HG1 applied to both components. The comparison with the piecewise local field uses its actual flat conormal jump and (HG.1).
* The low matrix condition holds with a strict margin, using the derivative convergence of HG1 on the selected disk directions and JC. The scaled frame and physical inverse neighborhoods and the needed finite upper bounds cost at most powers of $1/a$. These are the observations and bounds of FA4, HE1–2 and HG1. The internal approximation accuracies can be made arbitrarily high after $a$ and the finite list are chosen.

Therefore with $\delta_0=a^P$ for a sufficiently large fixed $P$ the first application of (JG.1) and its lower-row hypotheses hold for all sufficiently small $a$, also with the fixed first repetition thresholds. One can make the total graph and disk costs in the protected norms smaller than any prescribed powers of $a$ by choosing $P$ large and taking the initial approximations correspondingly accurate. Indeed (JG.3)–(JG.4) and the graph-size bound of JG3 apply at every step with summable costs, using $\delta_{\rm next}\le\delta^2$. In particular these sizes can protect the strict neighborhoods of JC3 and HE1–2. For the disk matrix the smallness concerns the actual derivative columns at the varying geometry. Their continuity and finite derivative bounds in the fixed low collar and disk norms follow by the mixed inverse estimates of HE1–2 and U7, without a uniform bound on remote passage derivatives. The required orders for this protection are independent of the future grade, since only differences through six enter $\mathcal T_0$.

Each finite step has only finitely many radial profiles with a finite smallest support distance from the rim. The angular shifts and the phase comparison in JG are valid at that step. Every fixed smooth order is eventually within the summable protection range $r\le\lfloor m/100\rfloor$, proving convergence of the graphs in all smooth norms. All annular changes are flat at zero. The three spectral controls and the fixed disk motions converge on their original supports and the exact matrix retuning continues by the bounded inverse. The limit on this member has the full isolated doublet and the same low margins, with the same fixed-moment normalization. The physical solution on the smooth complete exterior of $A$ is the true outgoing one by the continuity of the pulled form inverse, and the chamber frame is continuous by U7. Every fixed list of rows passes to the limit by HE2 and E, using real finite norms only. Since the errors (JG.2) tend to zero and the grades tend to infinity, the limiting member satisfies **all** of (JA.3) exactly. As in HA2 and K1 these are precisely the two assertions of (JA.1).

## JH3. Physical checks

At the endpoint of the above construction use the fixed pressure order initially selected. On a collar strictly inside $V_a$ the initial frame approximates $w$ to arbitrary accuracy. The subsequent changes are arbitrarily small powers of $a$ through the finite orders required for the comparison. The expansion through the selected high grade now agrees exactly with the target, as does that of $w$. The remainder estimate E on the resulting difference in the common chart gives the desired $C^t$ smallness of the conormal difference up to the seam, with only fixed inverse powers of $a$ as in U9 and HG3. This estimate uses finite smooth norms; the angular analytic bound of the intermediate profiles is not needed on the limiting negative arm. On the overlap and remote patches use the original approximation to $g_a$, (AF.6), (U.10), and ordinary conormal estimates as in HG3. The difference $g_a-g$ is smaller than all powers. Thus the full pressure discrepancy on the closed face has the prescribed tolerance.

The signed joins and topology are protected by the safe charts of FA6 and U. The positive arm is untouched. The two signed slopes remain transverse at the circle, and a small smooth graph change with zero rim jet stays strictly ordered on either side. The three retuning charts, the disk charts and all interior passages are away from the seam corrections. There is no new component of either material, either complete boundary, either individual exterior or the chamber, and no hidden common fluid. The common inner ball and the two spectral gaps persist. The optional choice of CU2 and FA2 is made before this construction and affects only the exterior template and strict margins.

Take the diagonal in pressure order and accuracy. The support convergence and the limit (U.13) for the unscaled frames remain valid by (AF.6) and U7; the sums of the new low costs can also be made arbitrarily small from member to member. U11 gives the conclusions for the full Robin and far-field losses and the normalization cost. The frame in all pressure formulas on a member is a basis of the actual complete eigenspace. This proves Theorem JA.

No nonzero incident coefficient other than the original unit coefficient has entered this construction. The high carriers move the buried graph, the common phase has been set exactly to zero at every step, and the physical real and imaginary projections are recombined only for the same single solution. The pressure on the open face is not asserted equal on a member. In the optional cap selection the spectral placement itself precludes such equality. The result shows the distinction between the full real-and-imaginary jet conditions along the circle and the remaining open-face condition, with the latter discrepancy tending to zero only along a sequence.
