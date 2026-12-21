In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Here $\Phi=-\Im\operatorname{tr}V$. Prove the following simultaneous physical theorem including all the actual constructions in N and EX and all the estimates used. No full match or CB solution is claimed. The nested preliminary results W,H,J concern lower grades only. The label "power choices" in EX1 refers to any bounded impedance of the indicated class with a positive uniform lower bound for H. No change of impedance is used in adding decreases.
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



# Actual open-face and radiation tests on the same all-orders triple

## EX1. Scope

In the all-orders construction N one may take a sequence of finite final members, selecting the initial small central scale $b\downarrow0$ and taking the physical straight tube radius $\eta$ sufficiently small at each selection. All subsequent infinite iterations are completed **at those fixed scales**. Keep one fixed location $12<R<14$ of the distant ends as in F. There are a fixed small spherical cap $P$ on the negative end, constants $c,c'>0$ and the following simultaneous conclusions on all sufficiently late final members.

1. The true exterior pressures and two actual conormals in Theorem N agree to every order on the whole circle. The **same** pair of modes has
$$
   \inf_{|a|=1}
       \|a\cdot(\partial_\nu v^*-g)\|_{L^2(P)}
                       \ \ge\ \exp(c/\eta),                       \tag{EX1}
$$
where $a\in\mathbb R^2$. Even the best fit from the entire triplet, without the seam requirements, has error at least $c'$ on this cap for each unit direction of the true pressure pair. There is a positive uniform lower bound on the $L^2(S^2)$ norm of the **actual far-field difference** of the two materials.

2. For **every** smooth buried completion of each of these envelopes in the prescribed one-room setting, a mirror match is impossible. No symmetry of the new buried arm other than the defining relation to the competitor is needed. Moreover there is a fixed small open inward collar $K$ on $P$ such that on *all* such replacements with $K\subset Q$,
$$
  \Phi\ge \frac{c'}{1+\|q\|_{L^2(\Sigma)}^2},\qquad
           \inf_{Q,\ C}\frac{\Phi}{\eta}\longrightarrow+\infty .   \tag{EX2}
$$
The infimum in the second formula uses this same inclusion and each current envelope. Throughout (EX2), use fixed bounds $\|C\|\le C_0,\ H\ge c_0\mathrm{Id}>0$. They cover the power choices with the size condition in (5) adjusted by an upper bound on the finite-rank terms for each fixed envelope. Neither statement needs summing decreases for changing impedances. The all-orders chambers themselves contain $K$.

These results distinguish the full three-dimensional pressure error from all its seam coefficients on the **same actual pair**, even under optimization over the whole resonant eigenspace. We give the tests independently of any failure of analyticity at a graph cutoff.

