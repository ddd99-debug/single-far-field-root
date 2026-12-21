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


Finally prove Theorem FBX (the main new conclusion), including WC given its assumptions. The following chapters check a stronger selection of the FA envelope, using just the V terms in AS6 and LS2–5 (no Y profiles, no extra exposed controls at the ends), and the purely geometric finite angular space argument of FT3–5. The starting analytic surface has the nonrotation witness of V4 so the rotational alternative of FT5 is directly contradictory without needing a match. The continuation proof uses chapters A (starting with Plan), B, M, X, N from the continuation notes; the construction uses the separate chapters of U, including their own M and N. Use (E7) from the fifth-order calculation, in the unscaled variables for continuation. Only the continuation results from the actual fixed sector assumptions of B1 are needed here, not an earlier calibration. Check the real physical extension, exclusion of any one-room replacement, the quantitative mass estimates and the coexistence of infimum zero with nonattainment. There is no claim of deciding the general CB problem.
# The local price of a two-phase failure beyond all Taylor orders

## WC1. A barrier at an actual negative collar

Use the circular single-room reflection geometry of the question. Fix the entire envelope and its outgoing solution for the prescribed unit wave. Put $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Use transverse polar coordinates
$$
                  -u=r\cos\beta,\qquad a=r\sin\beta .
$$
Thus the negative arm of $A$ is tangent to $\beta=0$, the open interface $\Sigma$ to $\beta=\pi/2$, and the sector beyond that interface up to $\beta=3\pi/4$ belongs to the true exterior away from an arbitrarily small change of angles at the ends. Take a fixed small tube $V$ about the entire edge, with any smaller tube available for the argument.

Assume the actual physical $Z$ has homogeneous Helmholtz continuation in the real punctured collar
$$
       0<r<r_c,\qquad -\epsilon<\beta<3\pi/4+\epsilon
                                                                    \tag{WC.1}
$$
for all $\theta$, agreeing with the exterior field there on the open exterior. Write $Z^c$ for it. It can be complex and need have no bound here as $r\downarrow0$. Require the following genuine failure. For every sufficiently small $R$ there is a point $(r,\theta)$ with $|\log(r/R)|<1/2$ such that
$$
         \min_{|\beta|\le\epsilon/2}
                       |Z^c(r,\beta,\theta)|>0 .                  \tag{WC.2}
$$
We can always reduce $\epsilon$ when both requirements hold. Below we derive these conditions for a nonanalytic but all-orders compatible exterior using B, M, N, and for selected examples by a transform calculation.

Allow **any** completions with this same envelope and the circular one-room hypotheses, with a common signed collar in $V$ and a common $C^{1,1}$ bound on the signed graph $a=H(u,\theta)$ there. This includes a common tubular neighborhood on the fluid side with no other parts of the boundary. The fixed positive wall has $H(0)=H_u(0)=0$, as does the buried side. No uniformity of higher derivatives of the completions, spectral gaps, passage widths or the rest of the buried geometry is required. Take any of the following choices:
   
* $w=v_1+i v_2$, $e=\sqrt{\Phi}$ for the two Robin problems of the question, with common upper bound on $\|C\|$ and positive lower bound on the dissipative part.
* $w$ any complex Dirichlet mode of the room at one, including any linear combination, and $e=\|\partial_\nu w-q\|_{L^2(\Sigma)}$.
* $w=U_A|_Q$ and $e=\|U_A|_\Sigma\|_{L^2(\Sigma)}$ on the actual material.

**Theorem WC.** With $L=2+\|w\|_{L^2(V\cap Q)}$, for **every** $\gamma>0$ there is a constant $c_\gamma>0$ such that
$$
                         e\ \ge\ c_\gamma L^{-\gamma}.             \tag{WC.3}
$$
Consequently the required mass grows faster than every power of the reciprocal error, even inside any such fixed tube. No lower bound independent of the mass is claimed. The evidence is two-phase, without a claim for each single projection. The well-resolved fixed finite annulus used at one exponent can be extremely small. It is not changed as the error tends to zero.

# One fixed unattainable exterior and a local lower bound on every completion

## FBX1. The simultaneous conclusion

**Theorem FBX.** The envelope in FA can be chosen, even with the original radius-twelve reference ends and without the high-index selection, to have **no matching one-room completion whatsoever**. This is true with arbitrary positive multiplicities or allowing changes of spectral position, chamber topology within the one-room assumptions, and the entire buried face. One does not require the replacement to have any symmetry besides using the prescribed reflection for the pair. The obstruction comes from the actual continuation of the two phases near the rim. On every class with the common local graph and $C^{1,1}$ margins of WC one has all three superpolynomial mass prices (WC.3) at this same exterior.

In particular at **one fixed** $O$ one can have infimum zero simultaneously for the four squared losses of AF1 among legal rooms with the complete indicated doublet, all rim pressure jets identical for a frame, and a lower bound on the volume of the difference. One has arbitrarily long finite exact common descents as in FA. Yet even after relaxing all these extra requirements the infimum of the Robin loss zero is not attained. If lengths $n\to\infty$ are realized by FA with increasing accuracy, the local $L^2$ norms on **each** fixed small tube about the rim, for each of
$$
               v_1+i v_2,\qquad
                w_{\mathrm{LS}},\qquad U_A|_Q
$$
at the final levels divided by $2^{Bn}$ tend to infinity for every $B>0$. Here $w_{\mathrm{LS}}$ denotes the complex mode corresponding to the least-squares fit of the true pressure pair in the whole eigenspace. The corresponding multipliers $\alpha_n$ in the construction then satisfy
$$
                        \frac{\log(1/\alpha_n)}{n}\to+\infty .     \tag{FBX.1}
$$
The selection adds no nonzero pressure reading. No one fixed legal starting room with a safe convergent infinite motion is produced.

