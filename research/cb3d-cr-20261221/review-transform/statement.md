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


In this submission include Y19, PD1–6, and the derivative and nonlinear cost and density conclusions of YC1–YC4. Check also the extra complex width and order assumptions of PD and YC when used on the Y members. The analytic extensions in (PD.1) and YC use **tangent disks** with small angular widths, not the wider radial sector (S1). A sector is available on the V parts before Y, as used in Wd2 below. No actual realization of divergent density is asserted.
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



# Critical density and the cost of interpolation in the actual pressure problem

## YC1. A quantitative test for the method of Y

We use PD1–PD4 from [pressure-disk.md](../cr-20261221/pressure-disk.md) and the actual chart of U10 and Y, within a small neighborhood of one fixed finite member. All estimates below are uniform only with stated bounds. In particular the constants need not be uniform as the passages in U degenerate. Let
$$
                F(s,\theta)=\frac{p_Q-p_E}{2s}                    \tag{YC.1}
$$
with the scaled normalization of Y and the reading parameter $s$ of Y2. The constant real matrix and nonzero analytic scalar in converting from the physical pressures preserve all the equalities. We use the full real pair in (YC.1). The bodies, the isolated complete doublet and its basis, both true pure-plane exterior quadratures and the three-control retuning are those of U. The conclusions below control interpolation of these genuine outputs.

Use successively distinct positive radii $R_j$, all sufficiently small. At the $j$th radius put
$$
   b_j(D)=\prod_{i<j}
        \frac{|R_j-R_i|}{R_j+R_i-2D R_iR_j},\qquad
         \mathcal D_D=\{s:\Re s>D|s|^2\}.                          \tag{YC.2}
$$
We give two estimates. For the first, the graph need not solve the seam equations. Work with bounded graphs and pressure frames in the indicated neighborhood, with uniformly bounded relevant shifted charts, and in particular the positive graph bounds of (PD.1) with power three. Require the small positive-coordinate changes to be holomorphic in such regions, differing from identity by $O(|s|^3)$. This holds with margin in Y including Y19. In defining norms of a velocity one includes the corresponding **analytic** velocity bounds in slightly smaller such regions as well as real geometry and frame norms. Precise finite choices are specified in YC2. Thus we are assessing the analytic construction, not a putative inverse on unrestricted smooth shapes.

**Derivative cost.** Suppose a genuine variation preserves all previous readings to first order and changes $F(R_j,\cdot)$ to first order by $h_j$. Then for some fixed $M,C,D>0$,
$$
                    \|\dot{\mathfrak g}\|_*
                   \ge C^{-1}\frac{R_j^M}{b_j(D)}
                                       \|h_j\|_\infty .             \tag{YC.3}
$$
Here $\mathfrak g$ includes the signed graph and basis, the dependent retuning can be included or estimated. The same estimate holds for a difference of endpoints replacing the derivative, with the difference of their outputs, whenever all previous readings agree between endpoints. The radius bound can be chosen with $D R_i<1/4$ for all radii being used. It suffices to retain any subset of previous small radii in (YC.2).

Consequently **there is no simultaneous interpolation with a fixed polynomial cost in $1/R_j$ at divergent density**, even for one requested constant unit change on the new circle while preserving the old ones. More quantitatively, take any finite or infinite ordering of successive distinct readings and use a bound $C_n$ for such unit changes within each bin $2^{-n-1}<R_j\le2^{-n}$. If $N_n$ is the number of distinct radii inserted there, then
$$
         N_n\le 1+C'\big(1+n+\log^+ C_n\big),\qquad
           \sum R_j=\infty\ \Longrightarrow\
                         \sum_n 2^{-n}\log^+ C_n=\infty .           \tag{YC.4}
$$
The implication refers to the small-radius tail. This is an obstruction to extending the uniform inverse estimates, including any argument using only polynomial losses in the new radial scale.

**Actual recorrection cost.** For every fixed nonnegative integer $a$, if the two endpoints solve all the seam orders and the corresponding scheme has the stronger finite bounds in YC3, one has instead
$$
 \|F^{\rm new}(R_j,\cdot)-F^{\rm old}(R_j,\cdot)\|_\infty
           \le C_a R_j^a b_j(D_a)\,\|\Delta\mathfrak g\|_{*,a}.     \tag{YC.5}
$$
The previous readings must agree as above. Here $D_a$ can be taken fixed with a common disk for the input bounds and all the required finite orders. In particular along a sequence of endpoints solving the first $j$ readings, with cumulative costs summable in those norms,
$$
                  \sum_j
      \frac{\|F^{j-1}(R_j,\cdot)\|_\infty}{R_j^a b_j(D_a)}
                                       <\infty .                  \tag{YC.6}
$$
The extra norms for high orders concern a finite number of Taylor remainders in the positive complex wedge in addition to real smooth bounds. The proof will show that an individual all-order endpoint also satisfies the upper bound in (YC.5) with $F^{\rm old}$ omitted and the last norm replaced by one, if its prior readings vanish. Thus (YC.3) alone is **not** a proof that cumulative correction is impossible. For example at $R_j\asymp1/j$ the single-output upper bounds permit arbitrarily high inverse powers in the quotient after division by $b_j$. In particular the cost obstruction for a unit change cannot simply be applied as an obstruction for a true residual of unknown size.


Use the Y theorem as a construction with tangent disk before the new changes. Prove also the alteration ZC1–10 **in its place**, for which no (NC1) bound or (PD.1) or wider sector is retained on the final positive arm. In particular check that the complete pressure curves of DIVERGENT total radii, all the real seam jets, the separate strict nonzero reading and the weaker sector coexist on the same physical member. Check all YB inputs used, and AD1–AD5 giving the exclusion of *any* matching completion for these outer envelopes once the additional strict discrepancy is imposed. Check the physical assumptions and all substantive mathematical dependencies. The binding statement in ZC10 uses AD, not an additional assumption of (PD.1) at a match. This is an obstruction to a construction, no exact example or general uniqueness is claimed.
# Divergent density on the actual pressures with loss of the radial complex bound

## ZC1. Statement

Use the true two-sided construction U and the notation Y, YB and PD. Write $H$ for the physical positive graph in the scaled meridian coordinates $u,a$. The actual exterior still uses precisely the prescribed unit plane. All controls modify real geometries and the two actual chamber modes, never the incident field.

**Theorem ZC.** In U, replace only the complex bound (NC1) on the positive arm by the weaker sector assertion below. Keep in particular the whole analytic open face with no rotational patch, the smooth closed faces, the nonparallel true leading directions and their nonvanishing, the isolated complete even doublet at one, the exact all-order conormal agreement around the seam, and the $C^\infty$ approach to zero of the open-face error in the sequence of physical members. One can impose on **each fixed member** all of the following properties.

1. For some $\epsilon_0>0$ and successively sufficiently small scales $r_j\downarrow0$, there are
$$
             m_j=\left\lfloor\frac{\epsilon_0}{j r_j}\right\rfloor
$$
complete angular circles of exact pressure equality in the reference parameters $[r_j,2r_j]$. Their radii are $R_{j,i}=r_j\exp((\log2)i/m_j)$, $1\le i\le m_j$. The physical $u$ coordinates are uniformly comparable to these radii, with quotient tending to one. Thus the genuine equality circles satisfy
$$
                         \sum_{j,i}R_{j,i}=\infty .                 \tag{ZC.1}
$$
Both actual real pressures are read on every circle without any angular projection.
2. On a further fixed interior circle the discrepancy (YC.1) is a prescribed sufficiently small nonzero real vector. No choice of basis can give equality on the whole open face. The Robin loss is strictly positive and the full complex far fields of the legal mirror pair differ.
3. For some positive continuous $\eta(t)\to0$ as $t\downarrow0$ and some $c>0$, the graph is holomorphic for
$$
      0<|u|<a,\qquad |\arg u|<\pi/2-\eta(|u|),\qquad
                            |\Im\theta|<c\Re u .                   \tag{ZC.2}
$$
It obeys there
$$
                   |u|\log^+|H(u,\theta)|\le C\eta(|u|)^2 .       \tag{ZC.3}
$$
We may require $\eta(t)\ge\sqrt t$. In particular the logarithmic growth is $o(1/|u|)$ on a sector with opening tending to $\pi$. The graph cannot satisfy the bound and domain in (PD.1) for any admissible constants, by (ZC.1), the second assertion and PD1. Thus if one uses also a necessary (PD.1) theorem for matching with this nonvanishing leading pressure, that theorem excludes **every** such completion of these outer envelopes, independently of the chosen chamber here.

As usual the index $j$ in these additional properties concerns a sequence of scales on a **single finite** geometry. It is not the index approaching a degenerate room in U. The result shows the role of complex control in the density criterion. It does not produce zero loss. The nonzero datum in item 2 is an explicit choice in the construction. We make no assertion here that choosing zero instead produces a match or preserves a bounded holomorphic graph in the tangent disk.

# A test of every completion using one smooth chamber with critical sampling

## AD1. What is automatic and how to use it

Use the one-room right-angle mirror geometry in the statement. The two faces of the envelope are fixed and $\Sigma$ is connected. No analyticity is assumed, even on the open surfaces. The seam can be any smooth embedded closed curve in the mirror plane. By a completion we mean any admissible choice of the interior wall giving that same one-room exterior and the prescribed smooth join; take the same side for $Q$ throughout.

On $\Sigma$ near the seam take coordinates $(u,y)$ where $y$ is nearest seam arclength and $u$ is the projection onto the inward unit conormal of the surface at that seam point. This is a smooth collar by the inverse function theorem. In **one** completion (called the probe), suppose there are two fixed real Dirichlet modes $w_1,w_2$ of its room at one. For each $l=1,2$ use the actual discrepancy
$$
              d_l(u,y)=g_l-\partial_\nu w_l .
$$
No normalization or basis restriction is needed. Suppose on a dense set of $y$ (allowed to depend on $l$) the sum of the positive zero radii of $d_l(\cdot,y)$ tending to zero, weighted by multiplicities in $u$, diverges. Identity on a short interval $(0,\epsilon)$ counts. In particular it suffices to have exact simultaneous equality on disjoint complete graphs at distances comparable with $r_i\downarrow0$ with $\sum r_i=\infty$. The graphs can also be replaced by disjoint winding curves at these distances since they meet every meridian.

**Theorem AD.** Under these hypotheses one of the following holds.

* Both full equalities on the probe hold, and the probe itself gives a counterexample to complete three-dimensional CB.
* There is no matching completion of this envelope, even with a different interior wall and no restriction on its spectrum.

In particular **one** nonzero discrepancy at **one** open point of this probe decides against every completion. The alternatives use no bound whatsoever on the norms of the wall sequence that might have been used to construct the probe. A further sufficient condition for the first alternative, when the open face is analytic, is the tangent disk condition (PD.1) locally along the seam with a common radius and smooth parameters, as in PD for the circle. Below we need only a local version to prove the dichotomy even without analyticity.

The proof includes an automatic continuation fact at a putative match. On some open subarc of **every** open seam arc, the exposed graph has a bounded holomorphic continuation in $u$ to
$$
                 \Re u>D|u|^2,\qquad |u|<r_*,                 \tag{AD.1}
$$
of order $O(|u|^2)$, with all fixed real arclength derivatives of the same order after arbitrary fixed shrinkages. There are full smooth power expansions in that region. Neither a nonzero second-order coefficient everywhere nor a finite angular rank is required. The estimate follows from the single actual smooth wall of a hypothetical match. This fact is used for a **different** room; a conormal of its own exterior field is never substituted for $g_l$.


Furthermore prove LT1–9 for the indicated U chart and actual pure incident pressure. Distinguish the real geometry of one ZC member with divergent mass and weakened complex estimates from the separate LT requirement of a *common* controlled complex disk for groups on nearby geometries. No one positive gap or general uniqueness is claimed. Verify all force and cost estimates needed for the two inequalities and the dense obstruction, from the actual hypotheses.
# The actual pressure discrepancy on a tangent disk and its inverse transform

## LT1. Scope and a two-sided bound

We use the real geometry U10 and its prescribed unit plane, its **actual** retuned isolated complete doublet and the same orientation and pair normalization as in Y1. In the seam chart scaled by $b$ write $u$ for the physical positive meridian coordinate on the reflected open face, and take $\theta$ real. Put
$$
      F(x,\theta)=\left[\frac{p_Q-p_E}{2u}\right]_{u=1/x},
                             \qquad x\gg1 .                         \tag{LT.1}
$$
The $p_\bullet$ are the conormal pairs in Y1. They are now expressed at the physical coordinate $u$ instead of $s$ on the rotational reference. Equality is exactly that of the two physical real pressures in the given frame. All-order agreement in U gives vanishing to all orders at $u=0$. The graph and the notations for the tangent disk in PD are understood after this common scaling.

The following result concerns the cost of correcting **whole groups** of exact pressure equations with common radial complex bounds. It does not assume a positive transform gap for the starting member. In particular it supplies a test of whether such groups of critical size can be realized *near that member*. Perturbations in the lower bound move the real positive and buried geometry and recompute both pressures; the incoming wave never changes.

**Theorem LT.** The construction of U can include the angular and complex summability requirements of LT2 below. For any such fixed member there is a unique real pair $h(t,\theta)$ smooth on $\mathbb R\times S^1$, zero for $t\le0$, such that for all sufficiently large $D$ the pair $e^{-Dt}h(t,\theta)$ is Schwartz in $t$, with all angular derivatives, and
$$
             F(w,\theta)=\int_0^\infty h(t,\theta)e^{-wt}\,dt
                    \quad(\Re w>D).                               \tag{LT.2}
$$
Here $F(w,\theta)$ denotes the actual radial continuation of (LT.1). Define
$$
  T=\sup\{a\ge0:\ h(t,\theta)=0\text{ for all }0<t<a,\ \theta\in S^1\}.
$$
There is also a real data formula
$$
       T=\liminf_{n\to\infty}
        -\frac{1}{n}\log\sup_{\theta\in S^1}|F(n,\theta)|,           \tag{LT.3}
$$
with the value $+\infty$ for a term of the sequence when the supremum is zero. The value $T=\infty$ is equivalent to matching in the given frame, and here also to matching in **any** frame.

Define $\mathcal M$ as the supremum of the masses $\limsup_{\ell\to\infty}\sum_{i=1}^{m_\ell}R_{\ell i}$ of groups satisfying the following requirements, including the empty group.

1. For $r_\ell\downarrow0$ the $\ell$th group lies on a legal physical pair approaching this fixed member in all real smooth graph norms, including smooth parameterizations in the common charts, with the same seam and the same two-sided normalization convention. The true doublet and its frame persist and converge as in U10. The pairs still have exact all-order seam agreement. Their positive graphs satisfy **on one common disk** (PD.1) with the bound $C|u|^3$ and with common constants. The ordinary energy norms of the fields and the modes stay bounded; for the lower bound they converge after pullback.
2. The entire group on this pair consists of disjoint full angular graphs of exact pressure equality for both real components in its fixed frame. Their physical $u$ coordinates are $R_{\ell i}(1+o(1))$ uniformly in the index and angle, with $R_{\ell i}\in[r_\ell,2r_\ell]$. The pairs for different $\ell$ need not retain the earlier groups. No additional nonzero reading is required.

Then for a constant $c>0$,
$$
                    c\min(T,1)\ \le\ \mathcal M\ \le\ T/2 .        \tag{LT.4}
$$
When $T=\infty$ also $\mathcal M=\infty$. In particular a strictly positive mass is possible if and only if the pressure transform has a **strictly positive initial interval of vanishing**. The left inequality has a more precise implementation. For each $0<A<\min(T,1)$ and every sufficiently small $r$ one may take $m=\lfloor c A/r\rfloor$ logarithmically spaced radii in $[r,2r]$, on a single actual perturbed pair per $r$. Changes can be bounded in any prescribed finite list of real graph norms and in the common cubic complex bound by $C e^{-c_A/r}$ with $c_A>0$. These pairs can in addition retain the sector and derivative controls through any prescribed finite orders used in LT2. The convergence in all fixed real orders can be obtained by a diagonal choice. No continuation to *successive* groups of positive total mass on a single fixed member is asserted by this lower bound.

The hypotheses for the upper bound allow arbitrary motions, not just the profiles of this proof. The common cubic bound can be relaxed there if the corresponding polynomial growth of both pressures on a common tangent disk is independently proved. The upper bound detects a loss invisible in any fixed finite jet estimate. We give both bounds because limiting Blaschke obstructions alone would not yield the physical attainability result.

# A local obstruction on a dense set of actual full-jet members

## LT9. Vanishing of the admissible limiting mass occurs arbitrarily nearby

This is an application of the two inequalities of LT, independent of the critical divergent examples in ZC. Work with U members with the low strict margins of Y, the angular-shift margins there and the absolute complex controls of LT2, and also allow an arbitrary finite number of the earlier Y insertions on them, with the derivative margins of Y14. We can require arbitrarily small changes in any specified finite graph and pressure tolerances and in the complex bounds of LT2 on smaller common domains. Keep the all-order seam equations and all earlier stipulated readings on the fixed finite list.

**Claim.** Arbitrarily nearby one can realize on a single actual pair both
$$
             T=\mathcal M=0