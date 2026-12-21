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

