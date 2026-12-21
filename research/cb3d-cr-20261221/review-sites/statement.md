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


Prove also BF and UF, including uniformity over the parameter ball and the independent finite collections of local full pressure and true trace jets and global physical tests. Check all necessary inputs from U, UC and the Z7, F, YP and FO auxiliary material. The latter supplies estimates and the transfer on the new U geometry, not a separate claim about any smaller reference envelope. Thus the old housing obstruction, old specific Z1 and any unrelated construction or location conditions of the old example are superseded by U and BF. Check claims only to the extent used in proving the asserted simultaneous conclusions for the actual U sequence. A different finite member may be used at the next index. No equality of the full fields at any individual index is claimed.
# Exact pressure jets and actual trace jets at interior sites on the same all-order approximation

## UF1. Statement

Use the physical geometry, the complete doublet and the simultaneous all-order pressure approximation of U. Write \(J(x,y,z)=(x,-y,z)\) and \(M(x,y,z)=(-x,y,z)\). Use the limit exposed face \(\Sigma\) from U2 and the actual faces \(\Sigma_j\) with the smooth convergent identifications in U. The identifications can and will be \(J\)-equivariant. Take the common direction of differentiation into the unbounded exterior \(E_j\). Write
\[
       \chi_j=U_{A_j}|_{\Sigma_j},\qquad
       R_j=q_j-\partial_\nu(v_{1j}+i v_{2j}),\qquad
       \Delta F_j=F_{A_j}-F_{MA_j}.
\]
Thus \(R_j\) is the negative of the complex form of (U.1) for the basis actually chosen on the actual chamber. Use the same single coefficient-one plane throughout.

In addition to U one can prescribe the following countable lists. At the \(j\)-th member the conditions for the first \(j\) entries of **every** list below hold exactly.

* At any specified sites of the open \(\Sigma\), the full tangential jets through any prescribed finite orders of **both** \(R_j\) and \(\chi_j\) vanish. Sites and orders can vary along the list. In particular every running finite sublist may use the same sites for the two tests.
* For distributions \(\ell\) on \(S^2\), \(\ell(\Delta F_j)=0\). For smooth compactly supported functions \(b\) on the open face, the pairing with the pullback of \(\chi_j\), using \(b\,dS\) on the reference face, is zero.
* For smooth seam tests \(\psi\), the first projected reentrant coefficient \(a_\psi(Y_j)\) of the true total of \(A_j\cap MA_j\), defined in YP1, is zero.

The prescribed jets are at the transported sites in the actual open face. Vanishing through a finite order is independent of the choice of smooth local coordinates. The countable lists may be dense, with orders tending to infinity. The conclusions of UC and the arbitrarily large distortion threshold in BF can be kept on these same members. In particular no finite member so selected has identically zero \(R_j\), \(\chi_j\) or \(\Delta F_j\). The results concern finite lists increasing along distinct members. They give no solution with all these equations on one geometry.

We prove the assertion using the simultaneous construction U, the finite-parameter port argument Z7, the transmission and reentrant identities YP and FO, and a local independence argument for the two kinds of point observations. For clarity, we give the parameter and varying-domain arguments as well as the latter independence calculation.

