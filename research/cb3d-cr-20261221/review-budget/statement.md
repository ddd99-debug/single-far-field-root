In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. Here (NC1) for the graph means the bounded holomorphic extension under the (S1) bounds as in V. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.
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


Now prove the following simultaneous strengthening UC1–5 for a selection of U, including the proof of DP1–5 on which it relies. Verify the entire chain used for this quantitative actual sequence, including all true incident data. For the pressure fit in the local divergence assertion the error that must tend to zero is that of the chosen complex combination relative to the actual complex $q_j$. For the separate real lower bound it is a single real mode relative to a real unit projection. No exact zero, or exclusion for all geometries, is asserted.
# The unavoidable physical payment on the very same all-jet approximation

## UC1. Selection and claims

Choose the finite members of Theorem U with one extra **accuracy** in the analytic approximation of U10. There is a fixed ball $V$ inside the common physical collar at a transition point of the limiting remote end. On it use a small fixed patch chart, writing $P_j$ for its open test patch of $\Sigma_j$, containing the portion in the ball. Write $Q_j$ for the room, $v_j=(v_{1j},v_{2j})$ for the basis in U and $\alpha_j$ for the positive scale in (U.13). Use any of the indicated impedance operators with a uniform bound on their norms as well as the lower bound on their dissipative parts. Define
$$
 d^{\rm loc}_j=\inf_{c\in\mathbb C^2}
        \|\partial_\nu(c\cdot v_j)-q_j\|_{L^2(P_j)},\qquad
 t_j=U_{A_j}|_{\Sigma_j},\qquad D_j=\|F_{A_j}-F_{MA_j}\|_{L^2(S^2)}.
$$
Then for **each** $\gamma>0$, eventually
$$
 \begin{split}
 \min\{d^{\rm loc}_j,\sqrt{\Phi_j},\|t_j\|_{L^2(\Sigma_j)}\}
     &\ \ge\ c_\gamma \alpha_j^\gamma,\\
 D_j &\ \ge\ \exp(-\alpha_j^{-\gamma}).
 \end{split}                                                    \tag{UC.1}
$$
Every one of these errors tends to zero by U. The first conclusion still holds with the pressure target on the patch replaced by **any unit real projection** of $q_j$ and the approximation by real combinations. For each of the three errors on the first line, every fixed real projection of the associated solution as in DP1 has diverging local mass norm in $V\cap Q_j$ faster than every fixed power of the reciprocal error, uniformly in the projected phase, for the complex pressure fit, the impedance pair and the true physical field respectively. For the pressure fit this applies to every choice with the corresponding error tending to zero.

There is also a restriction on actual *movement*. For some $c>0$ and all sufficiently large $j$, no **exact** completion with this fixed envelope can be reached by changing $Q_j$ by a bi-Lipschitz map (identical on $\Sigma_j$ and respecting the interface) with $\|T-\mathrm{Id}\|_{W^{1,\infty}}\le c\alpha_j$, provided the common collar ball is retained, say at half radius. We mean rooms in the same one-chamber setting. The same exclusion holds if the envelopes move as well by such maps respecting the two sides, with the same bound on displacement, when their closed faces converge smoothly to the same limit with the exterior identifications of DP1 and with the local collar. This last assertion is sequential on such families. In fact small ambient changes in $W^{1,\infty}$ of the original material pair automatically retain the smaller ball.

These are restrictions on **one selection** of U, not a prescribed lower bound on attainable errors over all one-room geometries. No far-field sign or nonzero point discrepancy was stipulated during its construction.


Prove in addition BF1–BF6, DT1–DT5 (the U-family assertions **only**) and DF1 below. For DT the separate all-completions-excluded Z family, including its housing obstruction and its assertion about further descent under four-power tests, is not within this submission. Check all inputs actually used in this strengthened U construction from the original single plane. In the following setup the four-power prescription means the following one fixed operator for descent. In a face geodesic collar of $\Sigma$ let $s$ be distance from the seam, $\theta$ arclength on it, $\chi$ a real smooth cutoff supported in the collar and equal to one near zero. Put
$$
 a_p=\chi s^{\alpha_p},\quad
 128\alpha=(34,35,38,44),\quad i(p)=(1,2,1,2)_p,\quad
 \zeta=(1,1,i,i),\quad
 C=i\,\mathrm{Id}+\epsilon\sum_{p=1}^4
 \zeta_p(a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p).
$$
Here $(a\otimes g)w=a\int_\Sigma gw$ and $0<\epsilon$ is sufficiently small as specified below. 

# An arbitrarily large prescribed cost to reach zero from the simultaneous all-order approximation

## BF1. Statement

Use Theorem U and the remote comparison chart of UC2. At **each finite** member already chosen through U9, including the port sizes, the geometry, and the normalization \(\alpha_j\), prescribe a number \(1<K_j<\infty\) as large as desired. For instance take \(K_j=\exp(\exp(\alpha_j^{-j}))\). Complete U10 with additional accuracy chosen after this prescription. This can be done in the selection of UC1. All the conclusions of U and UC for the resulting starting members continue to hold.

For each such final member there is \(c_j>0\) with the following property. Keep its envelope fixed. Allow **every** legal buried completion whose room is an image of this actual starting room by a \(K_j\)-bi-Lipschitz bijection of the closures taking the open exposed face, seam and buried face onto their respective counterparts. We use the Euclidean distances between points of the closures in the two Lipschitz bounds. No closeness to identity, smallness of higher derivatives, common spectral gap, fixed support, restriction on chamber modes or symmetry of the updates other than the required mirror relationship is assumed. Then on all these completions
\[
       \sqrt{\Phi}\ge c_j,\qquad
       \inf_{w}\|\partial_\nu w-q\|_{L^2(P)}\ge c_j.              \tag{BF1}
\]
Here \(P\) is a fixed local open test region of the exposed face about the comparison point as specified below, \(q\) is the actual complex exterior pressure and \(w\) ranges over the full complex Dirichlet eigenspace at one, allowing zero. The same estimate holds for **every unit real projection** of \(q\) with real modes. In (BF1) the order-zero symmetric impedances may vary, subject to common positive coercivity on their imaginary parts and a fixed finite upper norm bound, prescribed before U10. The pressure-test part of (BF1) does not involve these choices. All measurements use the one given pure wave.

In particular the same-member discrete descent in (10) cannot reach arbitrarily small loss within this entire distortion budget, even in infinitely many steps. For flows that transport the rooms by ambient Lipschitz velocities, any route to arbitrarily small loss costs at least \(\log K_j\) in integrated ambient velocity Lipschitz seminorm. This latter length is specified precisely in BF6. For sufficiently small ordinary normal graphs in a fixed safe tubular chart, (BF1) rules out even the full ball where the induced maps on the rooms have distortion at most two, if \(K_j\ge2\). Quantitative lower bounds on that particular chart radius are not needed.

A version allows the envelope to move, and a version includes the actual physical traces and far fields. They will use an arbitrarily small positive tolerance on the **location** of one remote exposed patch. The losses in (BF1) are always recomputed, including the true exterior solution, pressure, surface measure and boundary law at each current geometry. This is an obstruction to cumulative motion. We do not assert existence of a zero outside the budget, or a uniform \(c_j\) independent of \(j\).



# A fixed level, arbitrarily many paid halvings and a sharp motion scale

## DT1. Physical assertion

We give the argument for either of the following sequences of **finite** anchors. A symbol used below refers to the selected sequence.

* The fixed log-free envelope with the internal reservoir, full isolated doublet and housing obstruction of Z. The envelope is the **same** for all the trajectories here, and it admits no exact matching completion by the housing test.
* The all-jet, analytic open arm and full pressure approximation of U. The envelopes can vary between trajectories. The chamber and the physical experiment at the resonant anchor are the ones in U. This version permits the additional selections in UC and BF when invoked.

At the anchor write $a=\alpha_j\downarrow0$ and $E_1,E_2$ for the real Dirichlet basis before the amplification by $1/a$ (we suppress $j$). Its mass Gram converges to identity. Put $N_k=a^{-1}\partial_\nu E_k$ on the entire exposed face and
$$
      d_j=\bigg(\sum_{k=1}^2\|N_k-g_k\|_2^2\bigg)^{1/2}\to0 .
$$
The two bases and the parameters in the two constructions are not to be identified. Use the impedance of the question with its four powers, keeping a single small positive $\epsilon$ and fixed collar cutoff throughout, or any bounded symmetric impedance prescription with uniform bounds and strictly positive uniform imaginary coercivity, **fixed for each whole trajectory**. These trajectories only move the buried arm. Write
$$
      X_1=\Phi,\qquad X_2=\|U_A|_\Sigma\|_2^2,\qquad
      X_3=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$

There is a fixed $\Phi_*>0$. For every prescribed finite number $n$ and all sufficiently late anchors there is a finite legal starting material at $\Phi=\Phi_*$ and a smooth path of actual materials with **strict decrease of all three $X_l$**, reaching successively
$$
                   \Phi=2^{-k}\Phi_*,\qquad k=1,\ldots,n .
                                                               \tag{DT.1}
$$
Only three fixed, real, smooth reservoir controls in a common safe patch are needed. The starting member and all the levels are on one path for the same actual exterior, unit plane and full Robin prescription. In the symmetric construction take the corresponding symmetric controls. At every point of this descending segment
$$
  X_2\asymp X_3\asymp\Phi,\qquad
   -\dot\Phi\ \ge\ c_m a^{-2}\sqrt\Phi\,
                 \|\dot I\|_{C^m}                              \tag{DT.2}
$$
for every fixed $m$ in the common chart, with constants independent of $j,k$. The movement in level $k$ costs at most $C_m a^2\sqrt{2^{1-k}\Phi_*}$, and the entire length at most $C'_m a^2$. The order of this cost for the first halving, and in fact for each attained halving in the Lipschitz metric, is sharp even among arbitrary bi-Lipschitz room changes fixing the exposed face pointwise: each such change from the corresponding level start to at most half its loss must have
$$
        \|T-\mathrm{Id}\|_{W^{1,\infty}}\ \ge\ c a^2\sqrt{\Phi_{\rm start}} .
                                                               \tag{DT.3}
$$
The graph motion and the inverse and forward maps on the closures can be taken within a uniform multiple of the stated upper costs of identity in Lipschitz norm (the last assertion is about these constructed paths).

More precisely the path from $\Phi_*$ reaches all dyadic levels down to a constant times $d_j^2$. In the full three-dimensional scaled parameter ball below each of the three squared losses is uniformly strictly convex, with a unique local minimum in the ball at parameter distance $O(d_j)$ from the anchor. Their minimizers need not coincide. Thus the three-parameter mechanism cannot simply be iterated towards a zero if its minimum is positive. We give no global existence inference from (DT.2). The quantifier in (DT.1) is arbitrary finite $n$ **before** the choice of a sufficiently late anchor.



# Combining the moving and immovable estimates

## DF1. Quantifiers on a single experiment

In the U case one may take the **same** impedance of the four-power prescription on each descending interval. At different U anchors use the transported collar rule with the actual envelope pressure, always with a common sufficiently small $\epsilon$. In fact the pressure norms are uniformly bounded by the exterior estimate in DP2, and the cutoff powers have uniformly bounded norms in the converging charts. The bound $2\epsilon\sum_{p=3,4}\|a_p\|\|g_{i(p)}\|\le1/2$ guarantees $\Im C\ge\mathrm{Id}/2$ by the rank-one norm estimate. Thus this choice is covered by the common bounds in DT and BF. The same holds with any other fixed prescription on each trajectory satisfying their common operator bounds.

Choose any finite numbers $K_j>1$, even after the individual $\alpha_j$ are specified at U9. Apply BF with a distortion allowance of $4K_j$ relative to the final anchor (increasing the comparison allowance there as BF6 requires). Take its U10 selection simultaneously with UC. The response estimate DT uses only U's convergence and its three independent reserved controls, and therefore holds for this selection. In particular for any number of halvings demanded in advance one can take $j$ sufficiently late. The normal motion from each final anchor to its corresponding start of DT.1 has ambient forward and inverse Lipschitz constants at most two for large $j$. For these maps the room faces, the entire physical body, and the envelope are respected. Use the ambient extension of DT3 on the actual buried support and its reflected copy. For the envelope one can also use the identity. Thus any $K_j$-controlled comparison **from the start**, with the fixed envelope and the identifications in BF, is covered by BF by composition. The same argument applies from any point on the descending interval. This proves an individual positive floor for every such comparison, with BF's separate additional hypotheses for the true physical errors or a moving envelope. One can equally apply BF's ambient velocity bound to any such onward path.

The remote comparison patch is untouched by this three-parameter motion. In addition to the comparison by BF, the local pressure and solution bounds of UC apply at the exact doublet anchors themselves. The strict-convexity minima of DT lie inside the controlled comparisons and so are positive. This argument uses an actual $K_j$-dependent accuracy in choosing the analytic arm, not an arbitrarily large budget for one fixed member. In this way a fixed positive loss, arbitrarily many paid halvings, and a prescribed obstruction to *completing* an infinite descent coexist on the same finite experiments. The pressure-jet assertion of U is at the doublet anchor only. Neither the starting member nor the intermediate path is required to have a doublet or those pressure jets.
