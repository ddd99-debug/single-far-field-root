Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Use this right-angle model with circular seam and the exact one-room partition, connected open face and sole plane. Real modes of the complete room used for pressure comparison are distinct in role from the impedance solutions and are denoted $v_l$ in PD, OP and FC. Each chapter's notation is local. Prove FC, including the implications for actual geometries, uniformity in the number of rows and the graph-to-physical-loss assertion with the full pair. Include the physical preliminaries and the inputs HR, PD and OP below, with the precise finite modifications in FC. In HR the letters $v_l$ denote Robin solutions, following the preliminaries. This is conditional, no actual sequence meeting the unbounded-cost-sum and resolution hypotheses or terminal CB decision is asserted.
# Finite pressure rows and cumulative payment on moving genuine rooms

## FC1. Low-order setting

Use the circular right-angle model with the signed wall in OP1. Fix the actual envelope $O$, with connected analytic open $\Sigma$. Assume the positive graph has (OP.1) around the circle with a common margin; for convenience assume $H=O(|z|^3)$ in that holomorphic region. Use arclength $y$ centered at a marked point as in OP. The measurements, Taylor polynomials and costs at that point always use the same coordinates. The incoming plane, the exterior $Z$ and its pressure $g$ are fixed.

Use the safe closed graph ball of HR1 for the buried motion, with a common $C^8$ bound on the complete physical walls in those charts. In particular the identifications are precompact in $C^1$ with embedded limits, and fixed on the positive face, with uniform chart sizes up to the right angle. The fields and walls at each finite measurement are smooth as specified next. The higher norms need not be uniform. Use one fixed impedance as in (1).

Given $J\ge2$, suppose a member admits two real Dirichlet solutions in its **whole** room at one such that
* both exterior and both room fields are $C^{2^J+2}$ in the closed quadrant charts near the marked point;
* the two actual conormal discrepancies have all mixed derivatives zero at that point through total order $2^J$.

An individual neighborhood of such regularity need not have a uniform radius; away from it the fields always solve the weak finite-energy Dirichlet problems. In applying OP's Taylor-polynomial estimate if closed-annulus smoothness near other rim points is unavailable, we use the $H^2$ extension argument below. There is no bound on the size of the two modes, no isolation assumption, and no postulated quantitative cost for recovering them. Set
$$
       S_J=\sum_{j=2}^J \frac1{jB_{2^j}}
$$
for this member. Terms with infinite denominator are zero. If some bound is infinite use the previous finite prefix. In particular $S_J$ can be zero.

**Theorem FC.** For $S_J$ sufficiently large the mode norms in $L^2(Q)$ are bounded by a common constant. On each fixed compact subface of $\Sigma$ the conormal errors have supremum at most $C e^{-c S_J}$. On the entire face they yield
$$
              \sqrt{\Phi}\le C(1+S_J)^{-a},\qquad a>0 .          \tag{FC.1}
$$
If the two measurement hypotheses are imposed at every rim point, with $B_N$ the supremum over centers at each order, then
$$
                        \sqrt{\Phi}\le C e^{-c S_J}.              \tag{FC.2}
$$
Both estimates for $\sqrt\Phi$ extend to bounded $S_J$ by increasing $C$. Constants depend on the fixed geometry and stipulated priors but not the higher norms, spectral gaps, $J$, or choices of modes. No independently imposed bound on any derivatives of the fields is needed.

In particular if such actual finite experiments are obtained with $S_{J_j}\ge c j$ in the whole-rim case, or $S_{J_j}\ge \exp(c j)$ in the one-point case, and with HR's spatial resolution hypothesis (HR.3) in the fixed graph norm, the wall increments are summable in every fixed smooth order. The legal limit is a true counterexample to full three-dimensional CB. Even $S_J\to\infty$ without the resolution hypothesis would force a $C^{1,1}$ completion in the closure. In a safe family excluding such a completion, the best **finite** $B_{2^J}$ for the measurements must grow at least as $c\log J$ for large $J$, including for the one-point test. These are conditional implications.


In addition prove RP1–RP3, including the real-height-only finite-prefix version under (RP.1) using the finite-order physical loss proof. The antecedent positive arm has the stipulated analytic sector, and the room is real with the original incident plane wave. Verify the precise accounting of any change of running constants and all dependence on prefixes, including the HR physical inputs.
# Charging only the height of the real signed wall

## RP1. A real test for the wide positive arm

Retain OP1, assuming now the positive arm has an opening of the type used in V, locally about the point. For some $\epsilon,c,d>0$ assume
$$
 0<|z|<d,\quad |\arg z|<\pi/2+\epsilon,\quad
 |\Re y|<d,\quad |\Im y|<c\sqrt{|z|},\qquad |H(z,y)|\le C|z|^2
                                                                 \tag{RP.1}
$$
with joint holomorphy there. No fixed angular strip is imposed. The **costs** below do not take values from this complex region. Let
$$
 L_N=\max\left(2,\ \max_{1\le m\le N}
 \left[\sup_{0<|x|+|y|<d,\ x,y\ {\rm real}}
 \frac{|H(x,y)-T_{m-1}H(x,y)|}
 {(|x|+|y|)^m m!\log^m(e+m)}\right]^{1/m}\right).                \tag{RP.2}
$$
This only uses the actual real signed graph at the indicated seam point. Use a fixed sufficiently small $d$.

**Theorem RP.** In OP it suffices to have
$$
                      \sum_{j\ge1}\frac1{j L_{2^j}}=\infty        \tag{RP.3}
$$
instead of (OP.3). In particular a uniform real bound with growth $C^{m+1}m!\log^m(e+m)$ in this height remainder normalization at the single point suffices. On a nonmatching member with the actual smooth all-order pressure agreement, $L_N/\log\log(e^e+N)\to\infty$. In FC, require (RP.1) about the center, or uniformly at all centers in the full-rim case. In addition to the original finite pressure and regularity hypotheses, retain the analytic positive bounds of FC around the whole circle. All estimates and conclusions of FC then hold with
$$
                      S_J^{\rm real}=\sum_{j=2}^J\frac1{j L_{2^j}}
$$
in place of $S_J$. In the full-rim case take the supremum of $L_N$ over the centers. Only the fixed positive arm needs the sector. On the buried side the estimates require no analytic extension or shape variation of a complex graph.

These assertions do not concern the subsequent critical sampling construction in which the positive sector bound itself was lost. For the actual wide positive profile of V with its nonrotational higher jets the complex domain in (RP.1) allows the angular strip to shrink. The single geometry conclusion needs no uniformity of the constants across different members.

