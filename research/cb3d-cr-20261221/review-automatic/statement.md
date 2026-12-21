Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Assume the two open exposed faces are connected, the indicated surface incidence is exact, and $G_A$ is the union of $E,Q,\Sigma$. Use model frequency one. In the chapters AD and PD the variable naming for the two *real Dirichlet modes* of $Q$ may differ. There is no Robin operator in this test.
Prove AD1–AD5 including automatic continuation and the alternative for all completions, and PD for the separately stated sufficient condition. In AD1 the additional general smooth-frame sufficient condition uses the precise definition given at the end of AD5. Only the circular case of that additional condition uses (PD.1) with complex angle. No actual counterexample is claimed.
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

