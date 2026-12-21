Run_id: 20261221T133415Z_71f324d4a846. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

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

. Proof:
# theorem thm:real_height_finite_prefix

## statement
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

## proof
### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. Here is the regularity of the actual pressure needed in this argument. Near the seam use the two smooth signed distances and nearest seam arclength, at a right angle. The symmetric positive weak gradient matrix is identity along the seam. Near each coordinate plane $x_i=0$, $i=1,2$, with $j=3-i$, add to the other coordinates $x_k$ the correction
$$
       -x_i\zeta(x_i/x_j)
             A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
where $A$ denotes that matrix, and the smooth cutoff is one about zero, supported in $(-1/3,1/3)$. The quotient is $O(x_j)$ with bounded derivatives. Thus the corrections have disjoint collars and extend by zero at the edge as $C^{1,1}$ with vanishing first derivatives there: differentiating twice on the support only gives bounded terms. They fix the two sides and give a locally invertible near-identity change. On the plane the derivative in the $k$th row for $k\ne i$ is $e_k^t-(A_{ik}/A_{ii})e_i^t$. Conjugation by that derivative and division by the Jacobian eliminate mixed normal entries. Now reflect $Z$ oddly across both planes, the density evenly and the matrix by reflecting its two indices. Mixed entries vanish at their reflection planes, so the result is Lipschitz and elliptic. The weak equation holds throughout by restricting the doubly odd part of each test, a zero-Dirichlet test on the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. In particular the complete face normal derivatives are in $L^2$ and give Green's formula by the divergence theorem in Lipschitz charts for $H^1$ fluxes, with outward derivative of $E$ on $\Sigma$ equal to $-q$. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.



# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular $\sum_j\|h_{j+1}-h_j\|_{C^r}<\infty$ at each fixed $r\ge0$ by taking $N>1$ in (HR.4). The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.

## HR2. Pair estimate

For two graphs in the stated class put
$$
 d=\|h_1-h_2\|_\infty,\qquad
 e=\sqrt{\Phi(h_1)}+\sqrt{\Phi(h_2)},\qquad U_i=U_{A(h_i)} .
$$
All comparisons use the same reference tube. There are finite $L>0$ and positive constants $C,c$ determined by the low-order bounds and the fixed experiment such that for sufficiently small $e>0$ and $0<r<r_*$,
$$
                  d^L\le C\left(r^{1/2}
                             +r^{-2}\exp(-c r|\log e|)\right).    \tag{HR.6}
$$
There is a higher-order version. For any integer $m\ge1$ and $mr<r_*$,
$$
                  d^L\le C_m\left(
                          r^m M_m+r^{-2}\exp(-c r|\log e|)\right),
                  \qquad
 M_m=1+\sum_i\|U_i\|_{C^m(\text{fixed wall collar on its fluid side})}.
                                                                    \tag{HR.7}
$$
The radius $r_*$ and the exponent $L$ need only the low-order assumptions. The essential linear factor $r$ in the exponent of the propagation term comes from **one common interior ball tangent at each observed point**. A propagation chain all the way to scale $r$ without this construction could change the threshold in (HR.3).

For instance (HR.6) implies $d\le C_\eta|\log e|^{-\eta}$ for every fixed $0<\eta<1/(2L)$ by taking $r=|\log e|^{-2L\eta}$. Thus the graph costs of low-order motion are linked to the actual losses and not to a prescribed speed. We prove the estimates in HR3–HR6 and use (HR.7) for (HR.4) in HR7.

## HR3. From both physical losses to the common fluid

Denote by $Z$ the total field of $O$. Fix a ball $B_*$ in the far exterior. The uniform estimates used first are
$$
 \begin{split}
  \|U_i\|_{H^2(G_{A_i}\cap B_R)}&\le C_R,\\
  \|U_i-Z\|_{L^2(B_*)}&\le C\sqrt{\Phi(h_i)} .                    \tag{HR.8}
 \end{split}
$$
Take $R$ large enough for the wall collars and the fixed bounded paths below. Here is a verification of uniformity at the indicated low orders. The graph class is precompact in $C^1$ with $C^{1,1}$ limits in the same safe ball. The ordinary exterior Dirichlet problem, with the exact outgoing sphere operator on a larger sphere, has a bounded $H^1$ inverse. This uses the mass-shift compactness argument and Rellich uniqueness, as in G2 of [flow-glue.md](flow-glue.md). On the fixed truncation the usual graph extensions give $C^1$-convergent identifications, fixed near the outer sphere. The pulled-back variational operators are norm continuous and invertible also at every limit. Thus the inverse bounds are uniform. The same holds for compactly supported $L^2$ forcing and zero boundary data. Local $H^2$ up to the complete wall is uniform by boundary flattening with uniformly Lipschitz first derivatives. In a flat half box take first tangential difference quotients of the weak equation with nested cutoffs. The coefficient differences divided by the shift are bounded, and the forcing is paired against the opposite difference quotient of the test. Ellipticity gives all second derivatives with a tangential index in $L^2$. The equation solves for the remaining second derivative. Interior regularity and a fixed finite cover give the claim. In particular $U_i$ are uniformly bounded and $1/2$-Hölder up to the wall by extension in these charts and the three-dimensional Sobolev estimate.

For the second line the following part of the gluing estimate suffices. Write $w=v_1+i v_2$ for the complex combination of the two Robin solutions on this room and $t=\gamma w$ on $\Sigma$. The positive imaginary part identity gives $\|t\|_2\le C\sqrt\Phi$. Use the field $Z$ on $E$ and $w$ on $Q$ as a piecewise comparison with $U_i$. Test against the outgoing solution of $(-\Delta-1)\varphi=f$ on $G_{A_i}$ with zero Dirichlet data and $f$ supported on $B_*$. Bilinear Green identities have no outer term for the difference since both outgoing fields have the same symmetric sphere operator. The noncanceling interface data of the piecewise field are its jump $t$ and the sum of its two outward derivatives $-Ct$. The remaining complete physical boundary has zero values. Thus the pairing of $U_i-Z$ with $f$ is bounded by
$$
 \big(\|t\|_2+\|Ct\|_2\big)
               \big(\|\varphi\|_{L^2(\Sigma)}
                      +\|\partial_\nu\varphi\|_{L^2(\Sigma)}\big)
                       \le C\sqrt\Phi\,\|f\|_2.
$$
Here use the uniform $H^2$ estimate and traces, also up to the rim by local extension on the complete wall. The Green identity on the room uses the Robin weak equation. On $E$ use the actual Dirichlet pressure on the two faces as in G2. This proves (HR.8) for varying impedances under the stated bounds.

In particular $U_1-U_2$ is small on the fixed exterior ball. Under $C^1$ graph convergence the physical fields pulled back in the truncation converge in $H^1$, by the same inverse argument. Therefore any $C^1$ limit of graphs with losses tending to zero has total equal to $Z$ on $E$ by (HR.8) and interior analyticity. By mirror symmetry of the fixed envelope and incidence its two far fields agree. This conclusion also applies to $C^{1,1}$ limits.

## HR4. A uniform lower bound on the fluid side of the wall

There are $c_0,r_0,L>0$ such that, for every graph in (HR.1) and its $C^1$ limits and every point $P$ on the resulting complete wall,
$$
   \sup_{G_{A(h)}\cap B(P,r)}|\Re U_{A(h)}|\ge c_0 r^L,
                                      \qquad 0<r<r_0.               \tag{HR.9}
$$
We explain the frequency argument since no uniform bound on any higher wall derivative may be used.

Translate and rotate locally to write the wall as $x_3=H(y)$ with $y\in\mathbb R^2$, $H(0)=0$, $\nabla H(0)=0$, fluid above. The $C^{1,1}$ bounds and radii are uniform. In a smaller patch, using a smooth compactly supported unit-integral mollifier at scale $t$, put $P_t=\eta_t*\nabla H$, $P_0=\nabla H$. For $t\ge0$ the map
$$
            (y,t)\mapsto (y-tP_t(y),\,H(y)+t)
$$
is a uniform $C^{1,1}$ chart with normal last vector on the boundary. Indeed derivatives of order $a\ge1$ of $P_t$ in $y,t$ have size at most $C_a t^{1-a}$ by the Lipschitz bound and cancellation of the differentiated kernels. Also $P_t-P_0=O(t)$. These give the asserted Lipschitz bound of the first chart derivatives and invertibility by closeness to identity on a small patch. Include an additional real variable $\tau$ without change.

The lift $w=e^\tau\Re U_{A(h)}$ is harmonic in physical four-dimensional coordinates. In this half-space chart its equation is $\operatorname{div}(A\nabla w)=0$ with uniformly Lipschitz symmetric positive $A$, $A(0)=1_{\rm mat}$ and no normal-tangential mixed terms on the flat boundary. Its Dirichlet trace there is zero. With $K$ now the half-space in four dimensions, centered radial variable $r$, sphere normal $\nu$, $\mu=\nu\cdot A\nu$ and $T=Ay'/\mu$ for the full four-vector $y'$, use
$$
 D(r)=\int_{K\cap B_r}\nabla w\cdot A\nabla w,\quad
 H_0(r)=\int_{K\cap\partial B_r}\mu w^2,\quad J=A\nabla w\cdot\nu .
$$
The identities (HC.6) of [flow-hardy.md](flow-hardy.md) apply to this half-space cone. For convenience, $D=\int wJ$ on the hemisphere. Differentiating $H_0$ gives $3H_0/r+2D+O(H_0)$ by integrating the tangential error $A\nu-\mu\nu$ by parts on the hemisphere. It has size $O(r)$ and bounded surface divergence. Integrating the divergence of $(\nabla w\cdot A\nabla w)T-2(T\cdot\nabla w)A\nabla w$ gives
$$
                 D'=2D/r+2\int_{K\cap\partial B_r}J^2/\mu+O(D).
$$
The flat wall term vanishes by tangency and the zero trace. These formulas use $T\cdot\nu=r$ and $DT=1_{\rm mat}+O(r)$. They hold for almost every radius with $H^2$ fields and Lipschitz coefficients by integration by parts, or by approximation in $H^2$ and the trace estimates on the flat face and almost every radial slice. All errors have uniform constants. Nontriviality on every open fluid set follows by interior analyticity, connectedness and the real incident component $\cos z$ at infinity. Thus $H_0,D>0$. By Cauchy–Schwarz the frequency $N=rD/H_0$ has $N'\ge-CN$.

To get a uniform starting bound use a fixed small half annulus in these charts. Its $L^2$ mass for $w$ is bounded below uniformly. Otherwise choose converging graphs, wall points and orthonormal frames by compactness. On a smaller interior ball of the limit annulus the charts converge and the fields converge to the physical limit by HR3, contradicting nontriviality. The chart convergence on such a ball follows directly from the local graph convergence and the mollifier formula. Consequently at some radius in this fixed annulus $H_0$ is bounded below. The energy at that radius is bounded above uniformly by HR3, so $N$ is bounded there and hence at every smaller radius. Integrating the identity for $H_0'$ gives $H_0(r)\ge c r^{C'}$. The uniform chart bounds and bounded $\tau$ give (HR.9) after changing the constants and exponent.

## HR5. Comparison on a thin patch and uniqueness in the closure

Write $(y,t)$ for a smooth local reference tube chart, with $y$ coordinates on $S_0$ and $t$ signed normal displacement. Constants below are uniform on a finite cover. Suppose near some $y_0$ the functions $h_1,h_2$ have
$$
          h_1(y_0)-h_2(y_0)=a>0,\qquad
                     |\nabla(h_1-h_2)(y_0)|\le C_0\sqrt a .        \tag{HR.10}
$$
The order can be reversed if needed. For small $a>0$, throughout the patch $|y-y_0|_\infty\le R=c_1\sqrt a$ one then has
$$
       a/2\le h_1-h_2\le 2a,\qquad |\nabla(h_1-h_2)|\le C_2\sqrt a
$$
by the $C^{1,1}$ bound and small fixed $c_1$. In the thin region $h_2(y)<t<h_1(y)$ over this patch the field $U_2$ has zero trace on the lower wall. Let
$$
             E_*=\sup_{|y-y_0|_\infty\le R}|U_2(y,h_1(y))|.
$$
On the central half patch in this region,
$$
                     |U_2|\le C(E_*+e^{-c_2/\sqrt a}).            \tag{HR.11}
$$
Here is a direct barrier. Put $f=t-h_2(y)$ and $B=\cos(f/(2a))\ge\cos 1$. Each of $B$ and
$$
            B\exp\!\left(\zeta(\pm(y_l-y_{0,l})-R)/a\right),
                       \qquad l=1,2 ,
$$
is a positive supersolution for $\Delta+1$, with value of the operator bounded above by $-c a^{-2}$ times the function, for small fixed $\zeta>0$ and small $a$. Indeed physical $|\nabla f|$ is bounded below by a positive constant, and the second derivatives of $f,y_l$ are bounded. The negative term $-|\nabla f|^2/(4a^2)$ after division dominates the terms of sizes $O((\zeta+\zeta^2)/a^2)$ and $O(1/a+1)$. This holds almost everywhere for the $C^{1,1}$ graphs as well. Use $C E_* B$ and a fixed large multiple of the four side terms to dominate both signs of each real component on the boundary by HR3. Comparison follows by testing the positive part of the difference. The zero-boundary Poincaré inequality in $t$ has constant $O(a)$, so the mass term is absorbed. This gives (HR.11).

The central half patch contains the fluid of $A_2$ in a ball of radius $c_3a$ about the lower point at $y_0$, by the Lipschitz bound and the gap. By (HR.9) it follows that
$$
                c_4 a^L\le E_*+e^{-c_2/\sqrt a}.
$$
For all sufficiently small $a$ this gives $a^L\le C E_*$.

We now prove uniqueness in the closure, including the possible $C^{1,1}$ limits. Suppose two graphs have true fields equal to $Z$ on $E$. Then the fields agree on the whole common outside fluid by analyticity. Indeed the outside of the union is the exterior of the larger graph $\max(h_1,h_2)$ in the reference tube and is connected by the same small Lipschitz displacement construction. On any patch with a gap as above $E_*=0$ by continuity on the outer wall. Consequently (HR.10) cannot occur for arbitrarily small $a>0$ with a fixed constant.

If the graphs differ, their difference vanishes on the nonempty open $M\Sigma$. By connectedness there is a boundary point of the interior of its zero set approached by nonzero values and with zero gradient. Near this point there are nonzero values tending to zero where (HR.10) holds after possible interchange. To see this start at any sequence approaching the point with $D=h_1-h_2\ne0$. Write $s=|\nabla D|$ there. If $s^2\le |D|$ there is nothing to show. Otherwise move a distance $s/(2K_1)$ along the unit gradient of $\operatorname{sgn}(D)D$ with the sign fixed at that starting point, where $K_1\ge1$ bounds the gradient Lipschitz constant. The signed value increases by at least $s^2/(4K_1)$ and the gradient at the new point has length at most $3s/2$. Since $s$ tends to zero, these new points converge to the same contact and give (HR.10) with a fixed constant. This contradicts the small-gap bound. Uniqueness follows.

It now follows from HR3 and $C^1$ compactness that $d\to0$ uniformly as $e\to0$ for pairs of graphs. Otherwise two subsequential limits would be distinct completions in the closure. The same argument gives the $C^1$ convergence and the no-completion lower bound asserted in HR1.

## HR6. Reaching the moving wall with a linear exponent

Take $e$ small, so that $d$ is small by HR5. For $d>0$ interchange labels to take a positive maximum $a=d$ of the difference at $y_0$. Then (HR.10) holds with zero gradient. For every point $P=(y,h_1(y))$ of the resulting outer patch there is a ball of **fixed** radius $D>0$ in the common exterior, tangent at $P$, centered at
$$
                           P+D n_1(P).
$$
Here $n_1$ points into the fluid of $A_1$. To verify this, use the two defining functions $f_i=t-h_i(y)$ in the smooth tube chart, positive in their fluids. Their physical gradients have uniform lower bounds and are uniformly Lipschitz. At $P$,
$$
 f_1(P)=0,\qquad f_2(P)\ge d/2,\qquad
                  |\nabla f_1(P)-\nabla f_2(P)|\le C\sqrt d .
$$
For a physical displacement $v$ into the ball one has $n_1(P)\cdot v>|v|^2/(2D)$. Taylor's lower estimate gives
$$
 \begin{split}
    f_1(P+v)&\ge (c/D-C)|v|^2,\\
    f_2(P+v)&\ge d/2+(c/D-C)|v|^2-C\sqrt d\,|v|.
 \end{split}
$$
These are positive by taking $D$ small in terms of the fixed bounds. Use a radius small enough to stay in the chart. The proof uses both the gap and the gradient bound on the whole patch, not smoothness of the maximum graph at a crossing.

The function $W=U_1-U_2$ is homogeneous Helmholtz on the common fluid. The harmonic lift $e^\tau W$ is small in $L^2$ on a fixed four-dimensional ball by (HR.8). At each tangent-ball center with extra coordinate zero the lift has $L^2$ norm bounded by $C e^\sigma$ on a ball of radius $D_1\in(0,D/2)$, with uniform $\sigma>0$. In this expression $e$ is the sum of the two errors from HR2. Indeed reach the center by a finite chain of overlapping interior balls starting at $B_*$. These chains can be taken with uniformly positive clearances and uniformly bounded lengths and number of balls. Otherwise select converging graphs and centers. The limiting center is at distance at least $D$ from the complement of the common fluid and the latter fluid is connected by the maximum graph description. A compact path to the limiting center has positive clearance and supplies a chain for the converging pairs as well. One can use the same path at $\tau=0$ in four dimensions. The three-ball inequality along such a chain follows from log convexity in log radius of the harmonic $L^2$ ball norm. The squared norm is a positive sum of powers by spherical harmonic expansion, giving this convexity by Hölder's inequality. Take each step within a fixed factor of the preceding small ball and interpolate to cover the next one using a fixed larger concentric ball inside the common fluid. The uniform larger-ball bound follows from HR3.

Now interpolate directly between radii $D_1$ and $D$ at that center, with intermediate radius $D-r/2$ and $0<r<D/4$. The exponent for the small norm is
$$
                \frac{\log(D/(D-r/2))}{\log(D/D_1)}
                                      \ge c r .
$$
One may take the outer radius by a limit from below. For every $r\le t\le D/2$ the four-dimensional ball of radius $r/2$ centered at $(P+t n_1(P),0)$ lies inside the intermediate ball. The harmonic mean value estimate therefore gives
$$
          |W(P+t n_1(P))|
                     \le C r^{-2}\exp(-c r|\log e|).              \tag{HR.12}
$$
The norm factor is the reciprocal square root of four-dimensional ball volume. All constants are uniform on the outer patch.

At $P$ itself, $|W(P)|=|U_2(P)|$. The $1/2$-Hölder bound of HR3 and the reading at $t=r$ give (HR.6) by the estimate $d^L\le C E_*$ of HR5. For (HR.7) use the readings at $t=r,2r,\ldots,mr$ on the same normal segment, taking $r_*$ small enough for the fixed collars and $mr<r_*$. The $m$th forward difference starting at zero has magnitude at most $r^m M_m$ by its iterated integral formula. The coefficients on the other $m$ readings have total absolute value at most $2^m$. This proves (HR.7). At $e=0$ the fields agree and $d=0$ by HR5.

## HR7. Summing every fixed derivative order

Under (HR.3) choose $\kappa<1$ strictly larger than the indicated liminf and positive. For arbitrarily large $l$,
$$
                      \|h_j\|_{C^l}\le C_l (1+j)^{\kappa l}.
$$
For each fixed $m\ge3$ interpolate this estimate with the fixed $C^2$ bound, taking $l$ sufficiently large relative to $m$. The exponent is at most $\kappa l(m-2)/(l-2)\le\kappa(m-1)$ for that choice. Here and below one can use the elementary integer derivative interpolation estimate on fixed smooth compact charts. In local coordinates a derivative of order $s$ between orders zero and $p$ is bounded by $C(\delta^{-s}\|f\|_\infty+\delta^{p-s}\|f\|_{C^p})$ by polynomial interpolation over a fixed scaled stencil of size $\delta$ and Taylor's formula. Optimize $\delta$ up to the fixed chart radius and apply to second derivatives for the first interpolation. Thus
$$
                  \|h_j\|_{C^m}\le C'_m(1+j)^{\kappa(m-1)}
                              \qquad (m\ge1).                    \tag{HR.13}
$$
On balls of radii comparable to $(1+j)^{-\kappa}$ the walls after rescaling have all fixed derivative orders bounded uniformly, by (HR.13) in the smooth reference charts. One can center these charts on the actual wall and subtract the constant displacement before scaling. The wave number in the new units is bounded, the boundary values are zero, and the field suprema are bounded by HR3. The ordinary smooth boundary estimates for the homogeneous equation in the scaled charts therefore give $C^m$ field bounds independent of $j$ there. They follow also by differentiating tangentially with nested cutoffs in the flattened equation, using the equation for the remaining normal derivatives and then Sobolev embedding. Use interior estimates where there is a full ball. Returning to original coordinates gives
$$
                 M_m\le C_m (1+j)^{\kappa m}
$$
for the pair of consecutive graphs $h_j,h_{j+1}$.

Choose $\kappa<\beta<1$ and use $r=(1+j)^{-\beta}$ in (HR.7). For each fixed $m$ this is permitted for all sufficiently large $j$. By (HR.2) the right side is at most
$$
           C_m\left((1+j)^{-m(\beta-\kappa)}
               +(1+j)^{2\beta}\exp(-c'(1+j)^{1-\beta})\right).
$$
Since $L$ is fixed and $m$ is arbitrary, the sup-norm increments decay faster than every fixed inverse power of $1+j$. Interpolate with (HR.13) at any higher fixed order to get (HR.4).

The summed increments converge in every $C^r$ on the same full reference wall. The limit is smooth and retains the identically fixed exposed arm and the smooth join. The closed low-order graph ball lies inside the legal regime, so the embedded connected boundaries, material connectivity, connected exteriors, single chamber partition and positive asymmetric volume survive. By HR3 the actual fields of the limit and $O$ agree on $E$. The reflected field is the actual total for the mirror because the same incident plane is invariant under the mirror, and $Z$ is mirror even by uniqueness. Hence the two complete complex far fields agree. This is a conditional consequence of (HR.1)–(HR.3), not an existence result. Without (HR.3) a paid sequence of low-order movements can still lose smoothness. In particular the high-frequency cost of a procedure that obtains the small actual losses cannot be dropped from the verification.


# Continuation of both physical pressure tests in a tangent complex region

## PD1. A density test on the actual face

Use the circular mirror model in the question. In the **reflected** coordinates on $\Sigma$ put
$$
 u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
 z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Thus $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall is $u=H(a,\theta)$ on both its signed arms. The signed graph is smooth with $H(0,\theta)=H_u(0,\theta)=0$. The two open sides of the test surface are $E$ and $Q$. Assume the connected open surface $\Sigma$ is real analytic. On its **positive** collar require that $H(z,\vartheta)$ is holomorphic and $|H|\le C|z|^2$ for some fixed $D,c,r>0$ on
$$
 0<|z|<r,\qquad \Re z>D|z|^2,\qquad
                  |\Im\vartheta|<c\,\Re z.                       \tag{PD.1}
$$
It is periodic in the real angular variable. No continuation on the buried arm is assumed. The larger sector with angular width $c\sqrt{|z|}$ in (S1) suffices. The complex variable $z$ denotes a continuation of $u$.

Let $Z$ be the actual exterior total for $e^{iz_{\rm phys}}$ and let $v_1,v_2$ be **any** real members of the full Dirichlet eigenspace of $Q$ at one. The modes are fixed throughout the test. Use
$$
      f_l(u,\theta)=\partial_\nu(Z_l-v_l)\big|_{a=H(u,\theta)},
                   \qquad Z_1=\Re Z,\quad Z_2=\Im Z ,
$$
with common direction $\nu$ from $Q$ into $E$, each derivative taken on its own side.

For each $l$ suppose on a set of real angles with an accumulation point on the circle the zeros on that meridian obey
$$
          \sum_i m_i u_i=\infty,\qquad u_i\downarrow0,           \tag{PD.2}
$$
where distinct radii are counted with any proved lower bounds $m_i\ge1$ for their orders of vanishing in $u$. The sets and radii may be different for different phases and angles; identity on a meridian counts. Then the two **full physical** complex far fields agree. In particular complete angular graphs of equality with $u_i(\theta)\asymp R_i$ and $\sum_i R_i=\infty$ suffice. No vanishing jets at the seam are needed.

Conversely if the pair does not match, for any choice of the two modes at least one of the discrepancies satisfies a uniform bound. Except for **finitely many** angular meridians of identity, the sum of the multiplicity-weighted radii of its positive zeros in a sufficiently small fixed seam collar is bounded by a finite constant independent of angle. The constant can depend on the fields and geometry.

The main issue is continuation of the **conormal traces** of the solutions, not only of the graph. They have a common complex region
$$
    0<|z|<r',\qquad \Re z>D' |z|^{3/2}                          \tag{PD.3}
$$
on every real meridian, with at most polynomial growth in $1/|z|$, uniformly in angle and also after each fixed number of angular derivatives. The exponent $3/2$ here retains precisely the power one in (PD.2). With the stronger bound $H=O(|z|^3)$ in (PD.1), one can replace $3/2$ by $2$ in (PD.3). The proof works separately in the exterior and chamber even at a multiple resonance. It requires no extension of the chamber modes across the buried face.

## PD2. Two real quadrants and a localized complex change

Use a small box $0<X<R,\ 0<Y<R,\ \theta\in\mathbb R/(2\pi\mathbb Z)$ and one of the two charts
$$
       u=X+H(\sigma Y,\theta),\qquad
       a=\sigma Y+H(X,\theta),\qquad
       \sigma=1\ (E),\quad -1\ (Q).
$$
These are true smooth real quadrant charts by the first jets. The fields have finite local energy and zero Dirichlet values on the two adjacent sides $X=0$ and $Y=0$. In $(u,a,\theta)$ the gradient matrix of the weak Helmholtz equation is $\operatorname{diag}(\rho,\rho,\rho^{-1})$ and the mass density is $\rho=b+(u+a)/\sqrt2$. Write $A(X,Y,\theta),m(X,Y,\theta)$ for their pullbacks by the real chart. For example with Jacobian $J$ the first matrix is
$\sigma\det J\, J^{-1}\operatorname{diag}(\rho,\rho,\rho^{-1}) J^{-t}$.
Use the algebraic extension in $X$, with no complex conjugation in the coefficients. Put $A_0=\operatorname{diag}(b,b,b^{-1})$.

Write $p=2$ in the general case and $p=3$ under the stronger graph estimate. Fix $t>0$ small. Let $\delta=\kappa t^{2/(p+1)}$, $\kappa>0$ a small fixed constant. Put
$$
  f(X,Y)=\delta\,\eta(X/t)\,\beta(Y/(L\delta)),
$$
where $\eta,\beta$ are real smooth cutoffs, between zero and one, $\eta=1$ near 1 with support in $(1/2,2)$ and $\beta=1$ near zero, supported for $Y/(L\delta)<1$. First choose $L$ large so $|f_Y|\le1/10$. We have $|f_X|\le C\delta/t$. In the box use
$$
      X\mapsto Z_\lambda=X+\lambda f(X,Y),\qquad
      |\Re\lambda|<c_0 t/\delta,\qquad |\Im\lambda|<1               \tag{PD.4}
$$
leaving $Y,\theta$ unchanged. For real parameters in this range we have a diffeomorphism of the box to itself, fixed on the two far sides and $X=0$, preserving $Y=0$. Choose $c_0$ small. On the support, $\Re Z_\lambda\asymp t$ and $|Z_\lambda|\le C(t+\delta)$. Hence (PD.1) holds with room for disks of radius $c' t$ in both arguments about each such point with real $\theta$ for small $t$, choosing $\kappa$ sufficiently small also in the $p=3$ case. Cauchy estimates give
$$
 |\partial_z H|+|\partial_\theta H|
      \le C (t+\delta)^p/t,
 \quad
 \|A(Z_\lambda,Y,\theta)-A_0\|+|m(Z_\lambda,Y,\theta)-b|
      \le C\big((t+\delta)^p/t+L\delta\big).                       \tag{PD.5}
$$
The $Y$ arm is evaluated only on the real line. Its first derivatives are $O(Y)$ and its value is $O(Y^2)$. Derivatives of every fixed order in the three real coordinates of these coefficients grow at most polynomially in $1/t$ by the same estimates and ordinary smoothness of the $Y$ arm.

## PD3. Coercivity in the deformed variables

Apply the algebraic change with Jacobian
$$
       J_f=\begin{pmatrix}d&h&0\\0&1&0\\0&0&1\end{pmatrix},
       \qquad d=1+\lambda f_X,\quad h=\lambda f_Y .
$$
The new gradient matrix and mass are
$$
    A_\lambda=d J_f^{-1} A(Z_\lambda,Y,\theta)J_f^{-t},\qquad
    m_\lambda=d m(Z_\lambda,Y,\theta).
$$
One must check ellipticity even where $|d|\gg1$. For $\lambda=i\tau$ the real part of the principal matrix with $A$ replaced by $A_0$ is diagonal,
$$
      \operatorname{diag}\big(
       b(1-\tau^2 f_Y^2)/|d|^2,\ b,\ b^{-1}\big).
$$
This is also its Hermitian part since the matrix is symmetric. For $\lambda=\lambda_0+i\tau$ the real part from $A_0$ has first entry
$$
 b\,\frac{(1+(\lambda_0^2-\tau^2)f_Y^2)\Re d
                       +2\lambda_0\tau f_Y^2\Im d}{|d|^2},
$$
off-diagonal entry $-b\lambda_0 f_Y$, and other diagonal entries $b\Re d,b^{-1}\Re d$. Since $|\lambda_0|(1+|f_X|)\le C c_0$ for small $t$, it still dominates $c_b\operatorname{diag}(|d|^{-2},1,1)$ by taking $c_0$ small. The matrix error in these weights is bounded by
$$
 C |d| \|A-A_0\|
       \le C (1+\delta/t)((t+\delta)^p/t+L\delta),
$$
because $J_f^{-t}\operatorname{diag}(|d|,1,1)$ has bounded norm. The bound can be made arbitrarily small, first fixing $\kappa$ small and then $t$ small, since $\delta^{p+1}/t^2=\kappa^{p+1}$ and $\delta^2/t\le\kappa^2$ for $t<1$. The real part of the mass is bounded by the same calculation and bounded $\Re d$. Outside the support use the unchanged real coefficients. Choose the box size $R$ small so that the mass term is absorbed by the $Y$-derivative on zero-boundary tests using one-dimensional Poincaré. This proves coercivity on $H^1_0$ of the box with periodic angle, with inverse bound polynomial in $1/t$ in the ordinary energy norm. Smallness choices are compatible: the constants in the local estimates are bounded on a previously fixed chart, and shrinking $R$ only requires using smaller $t$ afterward.

## PD4. From the local inverse to the conormal

Take any one of the four real fields $Z_l,v_l$ in its own box. Use the actual field in the real chart as the fixed $H^1$ lift of the box boundary values. The coefficients in PD3 are holomorphic functions of $\lambda$ with values in the bounded coefficients on the real box, by the disk margins and the explicit formula. Solving for the difference with the lift on the zero-boundary space gives an $H^1$-valued holomorphic family $W_\lambda$ by local inverse series, of norm bounded by a polynomial in $1/t$. For real $\lambda$ in (PD.4) it is exactly the transformation of the actual field, by the weak change of variables and uniqueness. All far-side data stay unchanged and the other two data are zero. This local inversion has no spectral assumption on the full room.

Near $(t,0,\theta)$ the solutions are smooth up to the flat zero boundary $Y=0$. On half balls of radii comparable to $t$, separated from $X=0$, the bounds on all fixed derivatives are at most polynomial in $1/t$ uniformly on (PD.4). Indeed use tangential difference quotients in $X,\theta$ with nested cutoffs of derivative $O(1/t)$, testing the differentiated equation against the cutoff square times the differentiated unknown. The inverse ellipticity constant, coefficient norms through each fixed order and inverse cutoff margins are polynomially bounded by PD2–PD3. All gradient terms with differentiated coefficients use previously bounded derivatives, and a first differentiated $L^2$ norm is controlled by the preceding gradient norm. Absorption therefore costs only a fixed additional power at each finite step. The missing double $Y$ derivatives follow by solving the equation for $\partial_Y^2$ since $\Re (A_\lambda)_{YY}$ is uniformly positive, and higher ones by repeated differentiation in increasing normal order. Scaled Sobolev embedding gives the asserted bounds, also for fixed angular derivatives of the resulting conormal. The evaluations of these derivatives are holomorphic in $\lambda$: approximate them by tests in the half balls, using the uniform higher estimates for local uniform convergence.

At $(t,0,\theta)$ the real change has $f=\delta$ and $f_Y=0$, and $\partial_Yu=0$, $\partial_Ya=\sigma$ at the boundary in the original quadrant map. Thus
$$
        \sigma\partial_Y W_\lambda(t,0,\theta)
       =\partial_a W^{\rm phys}(t+\lambda\delta,
                          H(t+\lambda\delta,\theta),\theta)
$$
for real $\lambda$, writing $W^{\rm phys}$ for the corresponding field in $(u,a,\theta)$. Its derivative in direction $\nu$ is this expression times
$$
        \big(1+H_u^2+\rho^{-2}H_\theta^2\big)^{1/2}
$$
by the boundary condition, with positive sign since $E$ is on the side $a>H$. The factor extends on (PD.4) by (PD.5) with its branch near one. Thus the measured conormal extends to the rectangles
$|\Re z-t|<c_0 t$, $|\Im z|<\delta$. Every pair of overlapping rectangles intersects on the real line, so the functions agree by uniqueness. Their union covers (PD.3) with exponent $(p+1)/2$ for sufficiently large $D'$ and small $r'$. The polynomial bounds in $1/t$ imply polynomial bounds in $1/|z|$ there since $\Re z\ge D'|z|^{(p+1)/2}$. This proves the continuation. The angular parameter and all its real derivatives are retained.

## PD5. Zeros and the borderline weight

Put $\zeta(w)=w-w^{5/4}$ using the principal branch for $\Re w>0$. For all sufficiently small $w$ in this half-plane the image is inside (PD.3) for either exponent. Indeed in fixed narrow sectors next to the two imaginary rays the real part of $w^{5/4}$ is negative with magnitude at least $c|w|^{5/4}$, and in the remaining sector $\Re w\ge c|w|$. Moreover $|\zeta(w)|\asymp |w|$, and on the short positive interval $\zeta$ increases with derivative bounded above and below by positive constants. Take a small disk $|w-h|<h$, $h>0$, mapped into this region. A real meridian discrepancy gives a bounded holomorphic function there after composition with $\zeta$ and multiplication by $w^N$ with a sufficiently large fixed integer $N$. The same is true for every fixed finite collection of angular derivatives by increasing $N$.

If the resulting function is not identically zero, choose a center with nonzero value (decrease $h$ if needed). If its supremum is at most $M$ and center modulus is $m>0$, then all the positive zeros $u_i=\zeta(w_i)$ for $0<w_i<h/2$ satisfy
$$
       \sum_i m_i u_i\le
       \sum_i m_i w_i\le h\log(M/m).                            \tag{PD.6}
$$
In fact on the unit disk with coordinate $(w-h)/h$ divide by any finite collection of zero Blaschke factors, respecting multiplicities. By the maximum principle on circles approaching radius one, the quotient has the same upper bound. Evaluate at the center and use $-\log(1-w_i/h)\ge w_i/h$. Thus (PD.2) forces meridian identity. The two fields have real analytic conormals on the open analytic arm by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. In particular identity on the set of meridians in PD1 gives identity on the connected open face, first by angular analyticity for fixed small radii and then by continuation on the surface.

For uniformity in angle suppose one discrepancy is nonzero on the open face. It cannot be identically zero on the open collar by analyticity. Take one fixed small positive radius where its analytic angular function is nonzero as a function. Meridians of identity belong to its finite zero set. Near any such angle $\theta_0$ divide the discrepancy by $(\theta-\theta_0)^k$, where $k$ is the first angular derivative order for which the meridian function is not identically zero. This $k$ is finite by the chosen radius, and lower derivatives vanish also on the continuation by holomorphic identity. Taylor's integral formula in the real angle and PD4 give the same polynomial growth for the quotient with a possibly increased exponent. At the central angle this quotient has a nonzero meridian function. Hence after choosing $h$ with nonzero center evaluation, (PD.6) has a uniform bound on a neighborhood by continuity and the uniform upper bounds. Near every other angle apply the same argument with $k=0$. Take a finite cover and the smallest of the resulting positive collars. This proves the uniform necessary bound when one discrepancy is nonzero.

## PD6. Returning to the actual pure incident wave

When both pressure equalities hold on $\Sigma$, glue $v_1+i v_2$ on $Q$ to $Z$ on $E$. The traces are both zero and the same-direction normal derivatives agree. The combined function belongs locally to the energy space with zero physical trace on $I$ and $M\Sigma$. This follows from trace gluing on the smooth interface and integration of first derivatives on the two Lipschitz pieces, the edges being surface null. Compact interior tests in $G_A$ avoid the edge on $\partial A$, so Green's identity gives the homogeneous equation throughout $G_A$. The outgoing condition is that of $Z-e^{iz_{\rm phys}}$ outside a ball. Uniqueness gives the actual $U_A$. By reflection the analogous solution for $MA$ agrees with it on $E$ since $Z$ is mirror even by the same exterior uniqueness. Thus all observed complex amplitudes agree. The individual materials are legal by hypothesis and unequal because $Q$ is nonempty. For prescribed $k,d$ choose a rotation $P e_z=d$ and scale the bodies by $k^{-1}P$. The fields are evaluated at $kP^\top X$, preserving unit incident coefficient, with the FF4 amplitudes transformed to $k^{-1}F(P^\top\omega)$. The density hypothesis has not been realized here.


# One-point cost of an actual pressure match at all orders

## OP1. A terminal series for the signed wall

Use the physical model and notation of PD1 with one fixed room $Q$ and its two real modes $v_l$. The open interface $\Sigma$ is analytic and connected. In the reflected coordinates
$$
    u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
    y=b(\theta-\theta_0)
$$
use the **same** signed wall graph $H$ for $a=H(u,y)$ on the interface and $u=H(a,y)$ on the physical wall of $A$. It is smooth through zero, $H(0,y)=H_u(0,y)=0$. Require the positive extension of (PD.1) near this arc. Precisely, use fixed $D,c,d>0$ with $H(z,y)$ holomorphic for
$$
 \Re z>D|z|^2,\quad |z|+|\Re y|<d,\quad
      |\Im y|<c\Re z,\qquad |H(z,y)|\le C|z|^2 .               \tag{OP.1}
$$
The negative side is used on real arguments only. Assume the four Dirichlet fields from PD1 are smooth up to their respective closed quadrants near the point. Assume both discrepancies $f_l$ have **all mixed derivatives zero at the point**. These are the true exterior and chamber conditions.

Let $\mathcal X$ consist of the signed real arguments $|z|+|y|<d$ and, with **real** $y$, the region in (OP.1), omitting the origin in both sets. Use constants of (OP.1) with fixed margins inside a slightly larger such region. For $h=\partial_z^i\partial_y^j H$, $0\le i+j\le2$, use the real Taylor polynomial $T_{m-1}h$ of total degree at most $m-1$ at that one point. Put
$$
 B_N=\max\left\{2,\max_{h,\ 1\le m\le N}
       \left(\sup_{\mathcal X}
       \frac{|h(z,y)-T_{m-1}h(z,y)|}
       {(|z|+|y|)^m m!\,\log^m(e+m)}\right)^{1/m}\right\}.       \tag{OP.2}
$$
A value $+\infty$ is allowed. The hypothesis on the actual Taylor bounds below is additional to (OP.1).

**Theorem OP.** If
$$
                     \sum_{j\ge1}\frac1{j B_{2^j}}=\infty,        \tag{OP.3}
$$
then both pressure identities hold on $\Sigma$ and the two legal materials give a counterexample to complete CB. In particular a nonmatching member meeting the other hypotheses and all-order identities must have a convergent series. Where all terms are finite, $B_N/\log\log(e^e+N)\to\infty$ in this latter case.

This is conditional. The exponential scale tested by it is determined by the **radius**, not the radius squared. For example uniform remainders through degree $m-1$ bounded by $C^{m+1}m!\log^m(e+m)$ times the $m$th power of distance in (OP.2) suffice. Unlike a condition in one real tangent disk, we charge the complex positive graph too. No uniform high derivative bounds of factorial type are imposed on the fields.

The quantitative point is as follows. Set $A_N=B_N\log(e+N)$. On a fixed tangent disk the continued derivatives of the discrepancies of each fixed arclength order grow at most polynomially in $1/|z|$. After removing this polynomial by a fixed power of $z$, they are $O_l(\exp(-c_l N))$ on boundary arcs of length comparable to $1/(N A_N)$ of an interior tangent disk. The estimates are for one geometry, one plane and fixed modes.

## OP2. An estimate in the full spatial cone

Use quadrant charts $(X,Y,y)$ as in PD2 with arclength instead of angle,
$$
 u=X+H(\sigma Y,y),\qquad a=\sigma Y+H(X,y),
           \qquad \sigma=+1,-1 .
$$
The frames at the origin are orthonormal, and both near sides are Dirichlet. Write $r=|(X,Y,y)|$ and
$$
  \mathcal C=\{X,Y>0\},\qquad \|F\|_*^2=\int_{\mathcal C}|F|^2
                                      r^{-3}\,dX\,dY\,dy .
$$
This integrates against $d\log r$ and spherical area. For $n\ge1$, $p=n-1/2$ and $R$ vanishing on the two planes put
$$
 \mathcal E_n(R)=
 \|r^{-p}n^2 R\|_*+\|r^{-p}nr\nabla R\|_*+
                              \|r^{-p}r^2\nabla^2 R\|_* .
$$
Then
$$
        \mathcal E_n(R)\le C n\,\|r^{-p} r^2\Delta R\|_* .       \tag{OP.4}
$$
It suffices that $R$ be smooth on closed real annuli of the cone with finite left side. Reflect oddly in both planes. The zero trace gives matching first derivatives across each plane and hence weak second derivatives in $L^2$ on compact annuli, with no interface measures. In $s=\log r$, after conjugation by $e^{-ps}$, the multiplier of $r^2\Delta$ at Fourier variable $\xi$ and spherical degree $l$ is
$$
                       (p+i\xi-l)(p+i\xi+l+1).
$$
Its modulus dominates $c(n^2+\xi^2+l^2)/n$. The first factor is bounded below by $1/2$ and comparable in modulus to $n+|\xi|+l$ when $|\xi|+l>4n$. The second always dominates a constant times this sum. Plancherel and the spherical gradient and Hessian bounds give (OP.4). Integration by parts on the unit sphere gives the gradient norm squared with weight $l(l+1)$ and the integrated Hessian square bounded by the Laplacian square (the curvature term is the gradient square). Cartesian derivatives multiplied by the corresponding powers of $r$ are bounded by these derivatives and the first two $s$ derivatives including mixed ones, with $\partial_s$ shifted to $\partial_s+p$. One may truncate in $s$ and pass to the limit by finiteness of the left side. Only the comparison Laplacian was reflected.

## OP3. Field constants controlled by wall estimates through a prescribed order

Assume $B_N<\infty$ for all $N$. Use constants independent of $N,A=A_N$. Pass temporarily to variables $\xi'=A(X,Y,y)$, writing $r=|\xi'|$ in the scaled estimates. The strong equation of any of the four fields has the form
$$
     \Delta W=\mathcal D W
               =\sum_{|\gamma|\le2}a_\gamma\partial^\gamma W .    \tag{OP.5}
$$
The second-order coefficients on the right vanish at zero. Order-$j$ coefficients have the scaling factor $A^{j-2}$. They are rational expressions in the cylindrical coordinates and graph entries including derivatives through order two, with denominators separated from zero in a small chart. Multiply by a fixed radial cutoff on a small scaled ball equal to one near zero. Cut off the right-hand coefficients in the scaled unit ball, retaining them on the support of the field. Write $W$ also for the cut-off field. There is now an additional forcing $f$ supported on a fixed annulus and uniformly bounded using ordinary smooth estimates on the original field. Dirichlet traces are unchanged.

For $1\le k\le N$ the coefficient remainders of degree $k-1$ are bounded by
$$
                     C_0^k k!\, r^k                              \tag{OP.6}
$$
on the scaled unit ball. Their homogeneous terms of degree $k$ obey the same estimate by taking the real-ray limit. The estimates hold also for the non-cutoff coefficients on complex arguments $(AZ,AY,Ay)$ with $Z$ in the positive disk, $Y,y$ real, using the sum of absolute values for the radius, on a sufficiently small scaled chart.

Indeed (OP.2) gives this for the basic entries since $B_k\log(e+k)\le A$. Passing from real homogeneous terms to complex ones costs at most an exponential by polarization with factor $k^k/k!\le e^k$ and complexification. In a product take the first remainder times the bounded second input, and expand the second input against each first term of degree $i$ only through $k-1-i$. The sums of $i!(k-i)!$ are at most $3k!$. For a reciprocal with denominator $d$ bounded away from zero, convolution against the positive-degree coefficients of $d$ and division by $d(0)$ determine the formal coefficients. Induction gives bounds $C C_1^k k!$, taking $C_1$ large so that $\sum_{i\ge1}(C_0/C_1)^i$ is sufficiently small. Multiply the truncated reciprocal by $d$, apply the same remainder bounds, then divide by the actual $d$. There are only finitely many such operations. On the complex region the denominators stay separated by the low-order Taylor estimates. Fixed cutoffs leave the estimates valid by increasing $C_0$ on the fixed annulus.

Write $P_i$ for the scaled homogeneous Taylor terms of $W$ and put
$$
      R_n=W-\sum_{i<n}P_i,\qquad D_n=\mathcal E_n(R_n).
$$
They have zero traces and $P_0=P_1=0$. These norms are finite since the remainder starts at degree $n$ and grows only as degree $n-1$ at infinity. The first $D_1,D_2$ are bounded independently of $A$. We claim
$$
                    D_n\le K^n n!\qquad(1\le n\le N)             \tag{OP.7}
$$
for a fixed sufficiently large $K$. The terms not cut off at infinity in $R_n$ avoid having to pay for an unknown new term on a fixed outer annulus.

Let $P_i^*$ be the sum of spherical $L^2$ norms of Cartesian derivatives of $P_i$ through order two at radius one on the spherical quadrant. Since $P_i=R_i-R_{i+1}$, integration on $1/i<r<2/i$ gives
$$
                P_i^*\le C(\sqrt i D_i+i^{-1/2}D_{i+1}).          \tag{OP.8}
$$
Indeed divide the homogeneous quantities $r^j\partial^j P_i$ there by $r^i$. The two weight differences are $r^{-1/2}$ and $r^{1/2}$ and the log length is fixed. Hence $P_i^*\le C\sqrt i K^{i+1} i!$ for $2\le i<n$ under the induction through $n$.

For $2\le n<N$, taking the equation through degree $n-2$ and using the vanishing of the second-order coefficients of $\mathcal D$ at zero gives globally on the cone
$$
 \Delta R_{n+1}=f+\mathcal D R_n+
        \sum_{i=2}^{n-1}(\mathrm{Id}-T_{n-2})(\mathcal D P_i).    \tag{OP.9}
$$
In the right-hand norm of (OP.4) with index $n+1$ before the factor $C(n+1)$ the first two terms cost $C^n+C D_n$. Indeed multiplication by $r^2$ and the coefficient bounds gain at least one power on the fixed support. For a summand put $k=n+1-i\ge2$. For a derivative of order $j\le2$ the required coefficient remainder starts at degree $k+j-2\ge0$ (zero means just the coefficient). Thus on $r<1$ the term after multiplication by $r^2$ is bounded in spherical norm by $C_2^k k! P_i^* r^{n+1}$. On $r\ge1$ only the polynomial of degree at most $n$ remains after that multiplication, with bound $C_2^k k! P_i^* r^n$. Both norms after weighting are bounded by $C C_2^k k! P_i^*$ by integration of the half-power margins.

Divide the resulting estimate from (OP.4) by $K^{n+1}(n+1)!$. The first terms can be made uniformly small by choice of $K$. The sum is bounded by
$$
       C(n+1)\sum_{k=2}^{n-1}
              \frac{\sqrt{n+1-k}\ C_2^k K^{1-k}}{\binom{n+1}{k}} .
$$
Every binomial in this sum is at least $n(n+1)/2$, and the geometric tail starting at $k=2$ tends to zero uniformly as $K\to\infty$. This proves (OP.7).

For later use, the ordinary monomial coefficient norms of $P_i$ are at most $C_3^{i+1}i!$ for $i<N$. Indeed on a fixed small real cube in the cone inside the unit ball the $L^2$ norm is bounded by $C P_i^*$ by homogeneity. Expand in tensor Legendre polynomials on the cube. Their monomial coefficient sums after affine change grow at most exponentially in the degree by the three-term recurrence and normalization. The number of terms costs a polynomial. This proves the claim by (OP.8). On the scaled real cone inside a radius $\rho_0<1$, (OP.7) gives for $0\le j\le2$
$$
      \|\nabla^j R_N\|_{L^2(r<\rho_0)}
                 \le C K^N N!\rho_0^{N+1-j},\qquad N\ge2,        \tag{OP.10}
$$
by multiplying the squared weighted norm by at most $\rho_0^{2N+2-2j}$. In particular this estimate is uniform up to both planes simultaneously.

## OP4. Crossing the complex part of the cost estimate

Return to unscaled variables. We compare the true solution on the complex charts with
$$
              P(X,Y,y)=\sum_{i<N}P_i(A(X,Y,y)).
$$
Use an interval in $y$ about zero instead of the entire circle. With parameter $t>0$ small and $\delta=\kappa\sqrt t$, choose
$$
 f_t=\delta\,\eta(X/t)\,\beta(Y/(L\delta))\,\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\quad
           |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
The smooth cutoffs have absolute value at most one and equal one near $1,0,0$, with supports in $(1/2,2),[0,1),(-1,1)$ in their respective variables. Here $L$ is a large fixed number so $|\nabla_{Y,y} f_t|\le1/10$, and $\kappa,c_0$ are fixed small. Derivatives of each fixed order have polynomial bounds in $1/t$. The change is the identity on the far and lateral sides of a fixed small box. On its support $(Z_\lambda,Y,y)$ has size at most $C_L\delta$ with $\Re Z_\lambda\asymp t$ and satisfies (OP.1) with margins comparable with $t$ in both holomorphic variables. The estimates (OP.2) at fixed low orders give $|H_z|+|H_y|\le C_L\delta$ here, also for the other real graph.

The coercivity and holomorphic solution argument of PD3–4 holds on this box. To check the only extra term, write $h=\lambda\nabla_{Y,y} f_t$ and $d_1=1+\lambda (f_t)_X$. For the central identity matrix the new blocks are $(1+h^t h)/d_1,-h^t,-h,d_1\mathrm{Id}$. Weight the first variable by $|d_1|$. Since $\Re d_1=1+O(c_0)$ and $|\Re\lambda|\,|d_1|\le C c_0$, the real part dominates a fixed positive multiple of the identity in these weights. Indeed the weighted first entry is
$$
   (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
     2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1
$$
and the real mixed entries are $O(c_0)$. The actual matrix error in this comparison is bounded by $C_L |d_1|\delta\le C_L(\delta+\kappa^2)$. The real mass stays bounded, absorbed by Poincaré in $Y$. Thus the zero-boundary inverse costs a fixed power of $1/t$. The true deformed solution $W_\lambda$ with the real boundary lift has polynomial bounds in every fixed Sobolev order on a smaller half-ball about $(t,0,0)$ of radius comparable to $t$, as in PD4. In this application the equation for the solution correction has zero boundary conditions on all six sides. The real lift gives the same box boundary data under real changes, since there is zero trace on the two near walls. No spectral inverse on the whole chamber is needed.

The signed $Y$ derivative at $(t,0,y)$ for $y$ near zero is the physical $a$ derivative on the test surface for real $\lambda$, with sign $\sigma$ as in PD4. Its derivatives of each fixed order $l$ in $y$ at zero therefore give holomorphic continuations in $z=t+\lambda\delta$. Use the differences of these two signed derivatives for the exterior and chamber fields of each phase and call their continued $y$ derivatives at $y=0$ $D_l(z)$, suppressing the phase label. They differ from the corresponding derivatives of the conormal test only by the product rule with a common nonvanishing smooth factor on the real arm. As in PD4 they are well-defined on a common disk $\Re z>D_1|z|^2$ after increasing $D_1$ and have at most polynomial growth in $1/|z|$, allowed to depend on $l$. All real jets in the two variables vanish by the hypothesis on $f_l$ (there the subscript denotes phase).

We establish
$$
 |D_l(z)|\le C_l |z|^{-M_l}e^{-c_l N}
 \quad\text{if }\quad t=\Re z,\quad
   |\Im z|<\delta,\qquad \sqrt t\le c_*/(N A),\quad N\ge4 .      \tag{OP.11}
$$
In (OP.11) we restrict to the common disk just selected. Choose $c_*$ small, independent of $N$. For each real field $W$ on its quadrant use the comparison
$$
      W_\lambda^{\rm app}
             =W+P(Z_\lambda,Y,y)-P(X,Y,y).
$$
It has the required boundary values since every $P_i$ vanishes on both axes. Its residual for the deformed divergence-form operator is supported at $X\asymp t$, $Y,|y|\le C L\delta$. On this support (OP.10) with $\rho_0=C_L A\delta$ controls $W-P$ in real $H^2$ by $C t^{-M} e^{-c' N}$ after unscaling, since $A\delta\le C c_*/N$ and $A\le C t^{-1/2}$. Work inside the region where the scaled cutoff is one by reducing $c_*$. Here and below fixed constants and powers may change. Multiplication by the coefficients and their first derivatives and the derivatives involved in the operator costs at most a polynomial in $1/t$.

For the polynomial part, the deformed operator on $P(Z_\lambda,Y,y)$ is the original operator evaluated on $P$ at those arguments times $d_1$, by the algebraic change of variables. On the real chart the original operator is the strong equation times a smooth nonvanishing density with these same algebraic extensions. In scaled variables terms of the strong equation on the polynomial vanish through degree $N-3$. For a derivative of order $j$ acting on degree $i$ in this polynomial, retain the coefficient up to degree $N-3-i+j$, interpreted as no term for a negative upper index. By (OP.6) the remainder times that derivative is bounded by
$$
           C_4^{N+1} N!\,\rho_0^{N-2}
$$
on the complex support. Indeed the needed remainder starts at $k=\max(0,N-2-i+j)\le N$, $k+i\le N$, and $i-j+k\ge N-2$, with polynomial derivative factors absorbed in the exponential. Here $i\ge2$, terms differentiated to zero can be omitted and a zeroth remainder uses the bounded actual coefficient. The monomial norm estimate after (OP.10) in the sense of the preceding paragraph of OP3 gives the bound for each differentiated $P_i$. Thus the residual is exponentially small in $N$ up to a polynomial in $1/t$, after reducing $c_*$, including the scaling factor $A^2$. This and the preceding $H^2$ bound prove
$$
          \|W_\lambda-W_\lambda^{\rm app}\|_{H^1}
                              \le C t^{-M}e^{-c' N}              \tag{OP.12}
$$
by the zero-boundary inverse. The support and the boundary values were essential for this use of coercivity.

On the local half-balls both $W_\lambda-W_\lambda^{\rm app}$ and $W-P$ have polynomial bounds in $1/t$ in every **fixed** smooth norm. For $W_\lambda$ this was proved above, for $W$ it is ordinary fixed-order smoothness, and for $P$ it follows by summing $C_3^{i+1}i!\rho_0^i$ with fixed powers of $i$ and the scale factors from differentiation. One may enlarge $\rho_0$ by a fixed factor to make this estimate by Cauchy's formula, decreasing $c_*$ first. Interpolation with (OP.10) and (OP.12) gives the exponential bounds for the evaluated first derivatives and their fixed $l$ derivatives in $y$, with a smaller positive exponent and a polynomial in $1/t$. Explicitly rescale to a unit half-ball, interpolate $L^2$ with $H^m$, $m>l+4$, to reach $H^{l+3}$, and apply embedding. The replacement of $t^{-1}$ by a polynomial in $1/|z|$ follows from the disk. At the evaluation point the only remaining terms are the signed derivatives of $P(Z_\lambda,Y,y)$. Their differences cancel exactly before estimation, since the signed real $Y$-derivative Taylor polynomials agree by the assumed all-order conormal equality and common geometric factor, and $f_t$ is constant locally. This proves (OP.11).

## OP5. The series and the true equality

Suppose one $D_l$ is not identically zero. Multiply it by a power of $z$ sufficient both to bound it on a small tangent disk and to absorb $|z|^{-M_l}$ in (OP.11). Normalize its absolute value to be at most one. Choose $h>0$ sufficiently small with nonzero center value at $z=h$ and with the closed disk $|z-h|\le h$ except for zero inside the continuation. Choose it also with $\sqrt{2h}<\kappa$, ensuring $|\Im z|<\delta$ on its boundary away from zero, since $t=|z|^2/(2h)$. The boundary integral of minus the log modulus is finite. Indeed the submean inequality for the log modulus on smaller concentric circles bounds these nonnegative integrals from above, then Fatou's lemma applies. No boundary value at the single zero endpoint is needed.

For $N=2^j$ select arcs in the upper half of this boundary with
$$
       \frac{c_*\sqrt{2h}}{2NA_N}
       <|z|<
       \frac{c_*\sqrt{2h}}{NA_N}.
$$
They are pairwise disjoint since $A_N$ is nondecreasing. Each has length at least a fixed multiple of $1/(NA_N)$ for all sufficiently large $j$. By (OP.11) the integral there is at least $c_l'/A_N$. This contradicts (OP.3). Hence all $D_l$ vanish identically for both phases. Returning to conormals on the positive real face, the product rule gives vanishing of all angular derivatives at the fixed angle on an open interval of positive radii. The actual conormals are real analytic at every open point by analytic boundary regularity for the homogeneous equation with analytic zero Dirichlet data. Identity continues first on an open patch and then throughout the connected $\Sigma$. The physical gluing, actual boundary conditions, outgoing behavior and scaling are exactly those of PD6.

Finally convergence of the series with finite constants forces $\log j/B_{2^j}\to0$: use the tail from $\lceil\sqrt j\rceil$ through $j$ and monotonicity. Dyadic bracketing gives the stated necessary rate. Infinite terms in the running bound cause no ambiguity since the reciprocal is zero thereafter.

The proof needs a sequence of scales with the divergent total weight in (OP.3) on **one** geometry. Neither smoothness with no rate nor a construction changing with the order supplies this. There is no claim of necessity of (OP.3) for matching.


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

## FC2. Uniform field estimates

Write
$$
       L_*=1+\|v_1\|_{L^2(Q)}+\|v_2\|_{L^2(Q)}
$$
for the two real modes. Temporarily divide **all** four fields and pressure errors by $L_*$. The room fields now have uniformly bounded energy, by the Dirichlet equation. The exterior energy in fixed bounded truncations is bounded since it is fixed. Constants until unnormalization refer to these bounds.

For completeness the local $H^2$ regularity used for the real-field cutoffs in OP follows on each smooth right-angle chart from elementary reflection. In local coordinates given by the two smooth signed distances and nearest seam arclength, the second-order weak gradient matrix is identity on the seam. To make its mixed normal terms zero on both coordinate planes $x_i=0$, $i=1,2$, add to each other coordinate $x_k$ on a collar of the $i$th side the correction
$$
  -x_i \zeta(x_i/x_{3-i})\frac{A_{ik}(x|_{x_i=0})}
                                      {A_{ii}(x|_{x_i=0})}
$$
where $A$ is the gradient matrix, and $\zeta$ is one near zero and supported at ratios less than $1/3$ in absolute value. The two collars do not overlap. The quotient is $O(x_{3-i})$ with bounded first two derivatives. The corrections extend $C^{1,1}$ to the edge with zero differential there and uniformly bounded second derivatives, by differentiating on the two collars. The near-identity transformation preserves each side and eliminates each indicated mixed term by its differential on the plane. Reflect the solution oddly in both planes, the matrix by coordinate reflections acting on its indices and the mass evenly. The result is a Lipschitz elliptic gradient coefficient, and the weak equation across the planes follows by taking the odd parts of tests, which vanish on the planes. Interior difference quotients give $H^2$, uniformly on smaller charts by the common Lipschitz and ellipticity bounds. Returning to the original chart preserves $H^2$. The reflection argument in (OP.4) applies as well to $H^2$ annular solutions with zero trace by the trace theorem for each plane. All the identities for Taylor polynomials use only the assumed finite regularity near the center.

The constants in OP3 can be used uniformly through the available prefix. Here is the initial bound in place of a uniform smooth estimate for the fields. Use first the **unscaled** small real ball and a fixed cutoff, supported inside a radius $\epsilon$. For this cut-off solution the norm $\mathcal E_2(W)$ is finite individually by the regularity and the two zero faces at the point. In (OP.4) at $n=2$ the term from $\mathcal D W$ costs at most $C\epsilon\mathcal E_2(W)$, since the second-order coefficients are $O(r)$ and the others bounded. The cutoff commutator costs a fixed constant from the preceding energy estimates. Absorb the first term by a uniform choice of $\epsilon$. This bounds $\mathcal E_2$ on a fixed neighborhood of zero. Upon scaling by $A=A_N$, the weighted second norm on a fixed small scaled ball costs at most $C A^{-3/2}$, since $r^j\nabla^j$ and the measure defining the norm are invariant. New cutoff terms on fixed scaled annuli have bounded $H^1$ from this bound, and $\mathcal E_1$ is bounded as well. This verifies the start and the forcing estimates in OP3. Equations (OP.6)–(OP.10) now hold with common constants, for $4\le N\le2^J$ with $B_N$ finite. In the real chart the low-order bounds needed here use only the stated real prior.

## FC3. A short angular change after meridian continuation

We need an open two-real-dimensional patch from the one-point estimate. Use $D(z,y)$ for the **difference** of signed $Y$ derivatives of either normalized pair evaluated at the boundary, as in OP4, before the common conormal factor and without taking angular derivatives. The same letter $D$ in (OP.1) is a disk constant, not this function. First, uniformly over the full circle,
$$
     |D(z,y)|\le C |z|^{-M},\quad
     \Re z>D_0 |z|^2,\qquad |\Im y|<c_1\Re z .                  \tag{FC.3}
$$
This is a joint holomorphic continuation. We detail a small-width version of the simultaneous tilt in HC5 to make the uniformity transparent.

Work in the periodic real quadrant boxes. Set $\delta=\kappa\sqrt t$, $f=\delta\eta(X/t)\beta(Y/(L\delta))$ as in OP4, without angular cutoff, and $g=(t/\delta) f$. Make the two-parameter change
$$
 Z'=X+\lambda f,\quad y'=y+\mu g,\qquad
 u=Z'+H(\sigma Y,y),\quad a=\sigma Y+H(Z',y'),
                  \qquad y_{\rm phys}=y'.                        \tag{FC.4}
$$
The last symbol denotes the physical arclength coordinate, with the same constant scale $b$. The negative-arm term has **real** variables throughout. Take the rectangle for $\lambda$ in OP4 and $|\mu|<c_2$ small. On the supports $X\asymp t$ and $|Z'|\le C\delta$, $\Re Z'\asymp t$. The holomorphic chart margins are comparable with $t$ after choosing $c_2,\kappa$ small. In particular the first derivatives of the positive graph are $O(\delta^3/t)=O(\delta)$ by the cubic assumption, Cauchy's estimate and fixed $\kappa$. More precisely the bound is $C\kappa^3\sqrt t$ for small enough $t$, with $C$ independent of sufficiently small $\kappa$. For real parameters this is a small $C^1$ reparametrization of the same real box, preserving all boundary images, since on $Y=0$ it simply changes the graph parameters and on all other faces it is fixed. This also follows by interpolation from the identity chart through locally invertible maps and the boundary restrictions.

To check coercivity let $J_0$ denote the triangular change for $(Z',Y,y')$ and $d_1=1+\lambda f_X$. First set $\mu=0$; the weighted computation in OP4 applies. For general $\mu$, $\det J_0=d_1$. The inverse changes only in the last row, by
$$
       \left(-\frac{\mu g_X}{d_1},\
                    \frac{\mu g_X\lambda f_Y}{d_1}-\mu g_Y,\ 0\right)
                 =O(|\mu|/|d_1|),
$$
using $|d_1|t/\delta\le C$. Thus in the matrix $d_1J_0^{-1}J_0^{-t}$ weighted by $\mathrm{diag}(|d_1|,1,1)$ on both sides the error is $O(|\mu|)$, since the weighted inverse has bounded norm. The full physical Jacobian factors as $(\mathrm{diag}(1,\sigma,1)+O_L(\delta))J_0$, since the first derivatives of $H(\sigma Y,y)$ are $O_L(\delta)$ before multiplication by the bounded inverse. The cylindrical metric and density in these coordinates are identity and one at the seam with $O_L(\delta)$ changes. Hence the further weighted error, and the mass error relative to $d_1$, are $O_L(\delta |d_1|)$. This suffices as in OP4. Outside the support the charts are unchanged.

The local solution and boundary estimates of PD4 now give (FC.3), using only a fixed number of derivatives. Specifically for first derivative evaluation take up to four derivatives of the field in the half-balls about $X=t,Y=0$, using differentiated coefficients through order at most four. These use at most five derivatives of the real wall and polynomial bounds on positive complex charts from Cauchy. The lift has uniform energy. At evaluation the changes $f,g$ are locally constant so that the derivative relation is still the signed physical $a$ derivative. Analyticity in the two parameters gives (FC.3) by the rectangles for $z=t+\lambda\delta$ and disks for $y'=y+\mu t$. These continuations agree by the real identity, taking overlapping rectangles and angular disks with real centers.

Second, for real $|y|\le c_3\sqrt t$ at the marked point, where $c_3$ is a sufficiently small fixed number, (OP.11) holds for $D(z,y)$ with the **same** conditions on $t,N$. Here we use the localized meridian change of OP4 with no angular tilt. The cutoff is constant on this interval and the fixed-power estimates hold on half-balls of radius comparable to $t$ about every such point. The polynomial cancellation takes place on the entire interval: the two signed derivative polynomials in the variables $X,y$ agree, by mixed Taylor equality through degree $N-2$ at the marked point. The proof of (OP.12) therefore applies unchanged on this interval. For its interpolation only a uniform $H^4$ estimate up to polynomial factors is needed for first derivatives; this follows for the actual deformed and undeformed fields by the same local argument as for (FC.3). The fixed bound on real derivatives at complex meridian arguments in OP4 uses the cubic assumption exactly as above. No common high-order $C^m$ bound on the buried walls or on the modes is used.

Consider the line functions
$$
                  z\longmapsto D(z,\tau z^2),\qquad
                         |\tau|\le\tau_0,\quad \tau\text{ real}. \tag{FC.5}
$$
Choose a fixed small $\tau_0>0$ and decrease the tangent disk. At $t=\Re z$ the imaginary angular part is bounded by $2\tau_0 t |z|$, and the real part by $C t$. The exponential estimate extends from the real interval to this value by a two-constants argument. Indeed on the disk of angular radius $c_1 t/2$ about $\Re(\tau z^2)$ use (FC.3) as the upper bound. On the real diameter use (OP.11) with the uniform bounds just proved. On either half-disk the harmonic measure of the diameter has a fixed positive lower bound on its concentric half-radius part (by scaling and the elementary maximum principle, or the sine barrier on an inscribed rectangle near the center). We can require $|\Im(\tau z^2)|\le c_1 t/8$. Applying the maximum principle to the log modulus gives an estimate of the form (OP.11), with possibly a smaller fixed exponential rate and larger polynomial, for (FC.5). This use of a quadratic line keeps the angular shift small even next to the imaginary directions. All constants are uniform in $\tau$.

## FC4. Paying the finite sum

On a fixed disk $|z-h|<h$ as in OP5 multiply (FC.5) by a fixed power $z^M$ and a fixed constant so the modulus is bounded by one, and increase $M$ to absorb all prefactors with negative powers. Write $G$ for the result. The boundary except at zero is interior to the continuation. The proof of OP5 gives for each available $N=2^j$ above a fixed starting order, on disjoint arcs of length at least $c/(NA_N)$, the bound
$$
                     -\log|G|\ge c N .
$$
Constants are uniform, and boundedly many initial orders contribute just a fixed constant to $S_J$. The supermean inequality for $-\log |G|$ gives the Poisson-weighted lower bound from any finite selection of these arcs. One can first take smaller concentric circles then use Fatou's lemma on nonnegative integrands. Vanishing identically causes no problem. At any real $s\in[h/2,h]$ the Poisson kernel is bounded below by a positive constant. Thus on the fixed real patch
$$
                h/2<s<h,\qquad |y|<\tau_0 s^2
$$
both normalized pressure errors are bounded by $C\exp(-c S_J)$ after restoring the ordinary real geometric factor.

This estimate passes to each compact subface with possibly different constants. We give the quantitative justification. On compact subsets the test surface has fixed analytic charts with common complex neighborhoods on a finite cover. Each point has a two-sided ball meeting only the two required phases of the geometry in the sense of the two domains $E,Q$, with no buried wall, uniformly by the safe choice of the buried graphs. Flatten the test face by its analytic real graph and use each half-box separately. A small constant translation in the two tangential coordinates times a cutoff equal to one near the center and supported off the other sides is a real reparametrization, with analytic dependence of the weak coefficients on the two translation parameters. For complex parameters in a fixed small polydisk the gradient form remains coercive after absorption of the mass on the zero-boundary space by the small box size. Taking the original normalized fields as boundary lifts and applying the half-box estimates as before gives bounded holomorphic pressure functions in uniform complex chart neighborhoods. Smallness on a real chart subdisk propagates to a smaller complex polydisk by applying the two-constants estimate above successively in the two coordinates, losing only a fixed positive power. A finite chain of overlapping real subdisks then propagates the estimate by the ordinary three-circle inequality on complex lines through the centers. On chart changes use smallness on the real overlap to restart. Compactness, connectedness and fixed paths provide finite chains covering the desired compact portion. This proves the stated normalized bounds.

Now $L_*$ is uniformly bounded whenever $S_J$ is sufficiently large. Otherwise take a subsequence with both $S_J,L_*\to\infty$. At least one normalized room mode has mass bounded below. The safe graph ball with the stated bounds gives a subsequence of rooms with identifications converging in the bi-Lipschitz sense to a limit, i.e. the transition maps from the limit tend to identity in $W^{1,\infty}$. This follows by $C^1$ precompactness and the cutoff identifications in HR1. Alternatively, use the separate signed graph coordinates on the common corner charts and extend the small displacement with smooth cutoffs away from the seam. The modes are bounded in $H^1$; their pullbacks converge weakly in energy and strongly in mass along a subsequence. The weak equation passes to a nonzero Dirichlet solution in the connected limit. On the fixed patch its normal derivative is zero because the normalized exterior pressure tends to zero and the difference tends to zero. This follows by local Green tests supported away from the other faces, or by ordinary local compactness there. Its zero Cauchy data imply it is zero by zero extension and continuation, a contradiction. Equivalently the lower bound for the norm of the conormal on that fixed patch per unit mass is uniform by this same compactness argument. The normalized estimates henceforth give the original estimates for large $S_J$.

## FC5. From the patch to the full loss

For all real angular positions the meridian continuations in (FC.3) are polynomially bounded and the unscaled differences of interest on the positive real line are bounded uniformly. To see the latter near the edge without charging high norms, use the real Dirichlet zero values and right-angle geometry. We detail a power estimate, which will also be used for (FC.2).

At an arbitrary seam point use a fixed small real quadrant chart and a cutoff, as in FC2. One need not assume $C^2$ of the solution there. The chart $H^2$ bound gives a Hölder bound with exponent $1/2$, and the function is zero at that point. We claim for the cut-off function a uniform bound
$$
      \sum_{j=0}^2\|r^{-3/2} r^j\nabla^j W\|_*\le C.              \tag{FC.6}
$$
Here use real unscaled charts. To verify it, the same sum with weight $r^{-1/4}$ is finite and bounded. For the zeroth term use the Hölder estimate, for the first derivative use the local $L^6$ bound and Hölder on annuli, and for the second use the $L^2$ bound. After multiplication by $r^2$ the right side in the cut-off equation (OP.5) gains one power in these norms, plus a fixed outer annulus term. We may therefore pass first to weight $r^{-1}$ and then to $r^{-3/2}$ by the inverse for the comparison Laplacian. Here are details of that shift. Oddly reflect the cut-off solution as in OP2. All spherical harmonics appearing have degree at least two by oddness in two planes. For each mode of degree $l\ge2$ the inverse on the logarithmic line of $(\partial_s-l)(\partial_s+l+1)$ is convolution with
$$
    -\frac1{2l+1}\big(e^{ls}\mathbf1_{s<0}
                     +e^{-(l+1)s}\mathbf1_{s>0}\big).
$$
This follows by differentiation and the unit jump in the derivative. It is the same convolution for all three weights since they have exponents strictly between $-l-1$ and $l$. For each of these exponents the conjugated multiplier estimate of OP2 is uniform in $l$ for the two derivative norm, with no pole. The old solution thus has the new estimate whenever the weighted right-hand side does. Two applications yield (FC.6) in a uniform small chart.

On half-balls of radius proportional to $s$ at positive real $X=s,Y=0$ in the corresponding chart, (FC.6) gives an $O(s^{3/2})$ rescaled mass norm (use ordinary volume on the rescaled ball). Uniform regular boundary estimates after rescaling, as in PD4 or by difference quotients through order four, give
$$
                       |D(s,y)|\le C s^{1/2}                     \tag{FC.7}
$$
uniformly around the circle by centering at that meridian.

For the one-point assertion, the estimate on real $[h/2,h]$ is already uniform on the whole angular circle by the compact subface result. By the two-constants argument on a fixed half-disk it holds with a modified exponential constant on a small interior complex disk, which we may center at $h$ by taking a slightly larger real compact interval. Apply the three-circle inequality centered at $h$ to the bounded holomorphic functions $c z^M D(z,y)$ of each real angle. One can use outer radius tending to $h$ and fixed inner radius. At $s\in(0,h/2)$ on the positive real axis the smallness exponent is bounded below by $c s$, because $\log(h/(h-s))\ge s/h$. Hence for all real angles
$$
                   |D(s,y)|\le C s^{-M} e^{-c s S_J}.
$$
Combine with (FC.7) by cutting at $s=S_J^{-1/2}$ for large $S_J$. This proves a uniform $C S_J^{-1/4}$ bound on the full face, increasing constants for the region outside the collar.

In the uniform whole-rim case apply the arc estimates directly to the meridian at each angular center. Here the common $A_N$ can be used even when the individual constants are smaller. At $s<h/2$ the Poisson kernel of the tangent disk on a boundary point $z$ with $|z|\le s$ is at least $c/s$, by the formula $(h^2-|s-h|^2)/|z-s|^2$. The indices whose arcs are not wholly in $|z|\le s$ contribute at most $C(1+\log(1/s))$ to $S_J$, since their dyadic orders $2^j$ are at most $C/s$ and each term is bounded. If $s\ge e^{-\epsilon S_J}$ with sufficiently small fixed $\epsilon$, at least half the sum for large $S_J$ is therefore paid on arcs inside $|z|\le s$. This gives
$$
                   |D(s,y)|\le C s^{-M} e^{-c S_J/s}.
$$
For smaller $s$ use (FC.7). These two estimates give uniform exponential decrease on the whole face.

In either case restore the real conormal factor. Subtract the room modes from the actual auxiliary Robin solutions with the same two loads. The differences have the conormal discrepancies as Robin right sides. The imaginary part identity and Cauchy give $\sqrt\Phi\le C\|(f_1,f_2)\|_{L^2(\Sigma)}$, since the room modes have zero trace. For bounded $S_J$ use the same inequality with zero comparison modes and fixed $g$. This proves (FC.1)–(FC.2).

Now the sequences in FC1 have true Robin losses bounded by $C e^{-c'j}$. The conclusions and costs follow from HR. If there is no $C^{1,1}$ completion even in the closure, then $S_J$ is uniformly bounded by the same result and (FC.1). But $S_J\ge c(\log J)/B_{2^J}$ for large $J$ by monotonicity, yielding the asserted finite-prefix obstruction.

The estimate measures how the *actual* full error would have to shrink under simultaneous enlargement of the jets and control of the signed wall. The measured ranges involve only geometry through a finite number of orders at each step and two actual Dirichlet modes at that step. Producing a sequence with the stated divergent payments and resolution in a single safe graph ball remains a separate problem.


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

## RP2. Getting derivatives from the height at one point

For clarity use the slightly more precise constants
$$
  A_N^\circ=\max\left(2,\ \max_{h,\ 1\le m\le N}
       \left[\sup_{\mathcal X}
        \frac{|h(z,y)-T_{m-1}h(z,y)|}{(|z|+|y|)^m m!}
       \right]^{1/m}\right),                                    \tag{RP.4}
$$
for the six functions of OP, reducing the chart radius by a fixed factor. For (RP.4) it suffices to take the complex arguments of OP.2 with real $y$. The proofs of OP and FC hold with $A_N^\circ$ in place of $B_N\log(e+N)$ and series terms $1/A^\circ_{2^j}$. Indeed the only use of $B_N$ before summing the boundary arcs was to give bounds $(A_N)^m m!$ through $m=N$ in the coefficient argument. Monotonicity of $A_N^\circ$ still gives disjoint arcs. The counting estimate in FC5 uses just a common upper bound on the individual terms.

We prove, for one dyadic integer $K$ fixed in terms of the sector margins, the following estimate at **each order** $m$ of (RP.4):
$$
 \sup_{\mathcal X}\frac{|h-T_{m-1}h|}{(|z|+|y|)^m m!}
       \le \left[C\log(e+m)L_{K m}\right]^m
                        (C m \log(e+m)L_{K m})^2 .               \tag{RP.5}
$$
Constants also use the low real $C^4$ bound of the signed wall. The extra square will be accounted for explicitly.

Set $n=K m$, $B=C_0 n \log(e+n)L_n$ with $C_0$ a large fixed number, and $P=T_{n-1}H$. Each homogeneous part of degree $i<n$ has complex monomial coefficient sum at most $B^i$, by (RP.2), scaling down on real rays and polarization, increasing $C_0$ if necessary. Let $R=|z|+|y|$ be small, initially with $BR<1/100$. On the **real** disk $|x|+|y'|\le 8R$ we have
$$
  |H-P|\le (8BR)^n,\qquad |\nabla^4(H-P)|\le C B^4 .
$$
The last bound uses the real prior and the geometric sum for the polynomial. Taylor interpolation on segments yields for $i\le2$ on the disk of radius $4R$
$$
                    |\nabla^i(H-P)|\le C B^i(8BR)^{n/2}.          \tag{RP.6}
$$
For example use forward differences exact on polynomials through degree three, with step $B^{-1}(8BR)^{n/4}$ times a small fixed constant, fitting in the larger disk for $n\ge8$. The value error costs the inverse $i$th power of this step times $(8BR)^n$, the fourth derivative remainder costs $C B^4$ times its $(4-i)$th power. Polarization gives the mixed estimates as well. This proof uses no spatial derivative bound through order $n$.

On a strictly smaller but still wider-than-half-plane complex sector and a smaller real angular interval, every derivative of $H$ through order two is bounded by a fixed constant. Indeed Cauchy gives the bound $C|z|^{2-i-j/2}$ on $\partial_z^i\partial_y^jH$ for $i+j\le2$. For any complex point of $\mathcal X$ use the annular sector
$$
             |z|/2<|\zeta|<2|z|,\qquad
                  |\arg\zeta|<\pi/2+\epsilon/2
$$
at the **same real** $y$. There the derivative errors are bounded by $C B^2$ for $BR<1/100$, and on the positive diameter they have the stronger bound (RP.6). The two-constants theorem therefore gives an upper bound
$$
                       C B^2(8BR)^{\alpha n/2}
$$
at the chosen point, with $\alpha>0$ depending only on $\epsilon$. For instance use log polar coordinates. On the upper rectangle of width $2\log 2$ and height $\pi/2+\epsilon/2$ the harmonic measure of its base has a fixed positive lower bound on the center vertical interval through height $\pi/2$, by the product of the first sine in the horizontal variable with the corresponding hyperbolic sine vanishing at the top and normalized to one at the base. The lower rectangle gives the other sign. This works without a lower bound on $|z|/R$.

Choose $K$ dyadic with $\alpha K/2\ge1$ and $K\ge8$. The difference between the corresponding derivative of $P$ and $T_{m-1}h$ has degrees $\ge m$ and costs at most $C B^2(C BR)^m$ by the coefficient bound. For $BR\ge1/100$ use just the fixed bound on $h$ and sum the finite coefficient bounds on $T_{m-1}h$ to obtain the same form with an increased constant. This also covers real negative inputs, using (RP.6) for the small values. Division by $m!$ and $m^m/m!\le e^m$ give (RP.5).

## RP3. No loss of the terminal series

Write $L_i'=L_{2^i}$, $K=2^q$. Grouping (RP.5) for $2^{k-1}<m\le 2^k$, including $m=1$ separately, yields
$$
        A_{2^j}^\circ
        \le C\max_{1\le i\le j+q} i L_i'\,(L_i')^{C_1/2^i}.     \tag{RP.7}
$$
Here $q,C_1$ are fixed, since $(m\log(e+m))^{2/m}$ is bounded. At index $n=j+q$ call the index exceptional if for some $i\le n$
$$
              i (L_i')^{C_1/2^i}>2n .
$$
For a fixed $i$ causing an exception one has $L_i'>2^{2^i/C_1}$. Its possible contribution to the **sum over exceptional indices** of $1/(nL_n')$ is at most
$$
              \frac{1}{i L_i'}+
                   \frac{C_1\log L_i'}{2^i L_i'} .
$$
This follows by summing the harmonic series up to $i (L_i')^{C_1/2^i}$ and using monotonicity. The sum of these bounds over such $i$ is uniformly finite, including for varying finite experiments. For all other $n$ we have $A_{2^{n-q}}^\circ\le 2C n L_n'$. Thus for $J\ge q+2$
$$
             \sum_{j=2}^{J-q}\frac1{A_{2^j}^\circ}
                 \ge c\sum_{n=2}^J\frac1{nL_n'}-C'.               \tag{RP.8}
$$
In particular the proof needs bounds only through the available prefix, and the omission of the last $q$ **pressure** levels costs no problem. All arguments apply to the uniform supremum over centers as well. This proves the two replacements by OP and FC. The growth statement follows from monotonicity on the tail from $\lceil\sqrt j\rceil$ through $j$ as in OP5.

For clarity, with a fixed smooth graph starting in degree three the larger sector (RP.1) already supplies FC's cubic bound on a smaller tangent disk with angular width $c'\Re z$. For real $y$ the positive real Taylor expansion through an arbitrarily high **fixed** order is uniform. Subtract that polynomial at the same $y$ and use the same annular rectangle estimate, with the original $O(|z|^2)$ bound in the sector. Choosing the order sufficiently high gives $O(|z|^3)$ at real $y$ throughout the smaller sector. This real-angular estimate holds on an interval about each center. In a complex angular disk of radius comparable to $\sqrt{|z|}$ use the two-constants estimate on a half-disk with that real diameter. At distance $O(|z|)$ from its center the harmonic measure of the semicircle is $O(\sqrt{|z|})$, as follows by odd reflection across the diameter of the harmonic measure and the interior gradient estimate. Thus the exponent lost is at most $C\sqrt{|z|}$ and $|z|^{-C\sqrt{|z|}}$ is bounded. This last observation uses fixed positive geometry only.

The wide positive hypothesis is substantial. The proof does not transfer a real-annulus smallness estimate to an imaginary direction on the boundary of the domain. In particular it gives no automatic payment for the analytic profiles used to obtain divergent density in a narrower region.


Use AGENTS.md to verify the above proof for the statement.