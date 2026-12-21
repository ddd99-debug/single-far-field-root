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


Prove in addition LM1–4 below using K3 and L of this same proof. Check the chamber parity, the first forced singular logarithm at negative order and its continuation through the next relative resonance, the sign, lower-grade cancellation, the two different transport exponents, and the estimates with one fixed outer envelope. AS2 and AS3 are included for the estimates utilized. In them B2 refers to the angular norm defined just before AS2 with $\Theta_d$ the complex strip $|\Im\theta|<d$ modulo $2\pi$. The translated assertions in LM4 concern configurations satisfying the smallness and analytic strip hypotheses there, no construction of an all-order descent or statement about all CB obstacles. 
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


Prove in addition Theorem BL below, in the actual U-type room with one fixed exterior under BL1, including the extra four real direction hypothesis (BL.1) stated in BL2. Work on neighborhoods with the translated estimates and inverse bounds stipulated, as in AS2–3. The powers of D for varying high orders use uniform lower inverse and low geometric margins as in K4. Verify in particular the true nonlinear estimate despite the logarithmic moment, the closed strip error inversion and the lifting of a grade. Existence of a physical instance of (BL.1) and any actual terminal path are separate questions, not claimed here. Use real angular-even symmetry as in U on the core and parameters which give symmetric controls. 
# Restoring all radial grades while fixing the entire outer envelope

## BL1. The problem near the rim

Use LM, the translated angular estimates AS2–3 and the actual two-mode bordered systems of U7. We spell out the hypotheses for using the following local argument. The application verifies them on real materials. Keep the signed graph and coordinates of LM. The positive wall is fixed, giving the same true exterior $Z$, no exterior logarithms, and the real pressure rows $y_l^E$. Use the fixed initial six coefficients on the buried side too, requiring a smooth signed join. The actual complete doublet is retuned by three remote controls. Use two fixed test moments to specify the frame as in U7. The chamber field in coefficient calculations always includes its actual constant normalization as in F1.

On a fixed neighborhood of the rim use a graph and fields with angular continuation to a small closed strip $|\Im\theta|\le\kappa_0$, in all finite orders, in the sense of AS2. Use real symmetry under $J$ and the simple-zero margins on $c,\omega$ in LM1. For directions off that rim neighborhood we also allow four fixed real parameters $v\in\mathbb R^4$, a linear chart for supported buried controls with the retuning included. Write $D_v y$ for their true row derivatives. Additional external parameters $\xi$ in the proof denote choices of the **buried** configuration, never another incident field or a movement of the envelope. One can work on a fixed bounded complex parameter neighborhood of a real compact parameter set. All formulas using two real components are complexified separately in parameters and angular arguments. Use bounds on the chart and the inverse systems there, allowing a decrease of neighborhoods. We require cost bounds only locally about chosen regular doublets. The smallness of angular translations is imposed on the core change used in AS2, not on an unrelated rotation of a large part of the room.

A principal row always includes all smaller responses by the K3 rules. Use (L.1) only for the annular motion part of its derivative. It means replacing the leading two current entries by $y_2=c$, $y_4=0$ in the coefficients, not replacing the measured output. No substitution is made in the four derivative columns $D_v y$.

 Passage between grades

**Theorem BL.** Under BL1 and (BL.1), from exact (LM.1) through any sufficiently high even grade $m_0$ one can impose it through all degrees by buried changes, keeping the same actual exterior, the doublet and its two moment normalizations. Each rim graph change is flat at the edge. To protect prescribed finite orders of closeness, take $m_0$ sufficiently high first. Instead of an exact initial grade one may start with sufficient smallness for BL3 in its indicated finite norms. In a holomorphic family with uniform margins one can retain the parameter dependence on a smaller common neighborhood. Graph costs through the prescribed orders can be arbitrarily small after an exact initial grade. This asserts equality of the entire **jets**, leaving the open-face problem.

