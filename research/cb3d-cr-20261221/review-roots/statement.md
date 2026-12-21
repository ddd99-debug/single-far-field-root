In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Prove the following extension and analyticity theorem M with its improved hypotheses in N and its local version. Include verification of Theorem X (the analytic algebra), the physical implications used from E,A,B,G2 and the missing-sector continuation and single-valuedness argument. Only the analytic estimates of B3,B4 and G2 are used, not any calibration or construction of separate examples. Only the first-order, second-order and other finite data explicitly assumed are available. There is no inference of the sector or simple critical point assumptions from physical smoothness alone.
## M1. What the real two-phase test forces

Use E, A and B. Let $W=\sqrt{\rho/b}\,Z$ be the physical even exterior field. Use (E7) through order five, with all the actual logarithms absent. Use the wide-sector hypothesis of G2 on the positive arm, including its power asymptotics on smaller sectors with a fixed angular strip. For the proof it also suffices to assume directly the **conclusion** of G2 for the physical field with its power asymptotics in the characteristic variables. Suppose there is a constant $\xi_0\ne0$ such that
$$
 c_1=\Re(\bar\xi_0 c)>0,\qquad c_2=\Im(\bar\xi_0 c),\qquad
 \omega=c_1 c_2'-c_2 c_1'
$$
on the real circle, and $\omega$ has at least one simple real zero. Here $c$ is the degree-two amplitude of E. The indices $1,2$ in this chapter label real phases. In particular $c_2$ **in this chapter** denotes the second real component. Primes are angular derivatives. The hypotheses hold in the wide-sector version of the calibrated construction in G and R.

**Theorem M.** The following conditions are equivalent.

1. The residual $\mathcal R$ in (B5) vanishes on a nonempty open subset of the small connected negative collar.
2. Both real phases have single-valued characteristic data through a full turn at the vertex.
3. The physical $W$ is real analytic across the circular edge.
4. The positive graph $H_+$ is real analytic at the circular edge.

Condition 1 means an open set of the surface, with both its coordinates free. By real analyticity in the open negative collar it gives the entire collar. Neither the selected common sites of G nor the infinitely many complete rings of R entail this condition.

In particular **any** genuinely nonanalytic positive germ satisfying these hypotheses rules out a match for **every** choice of smooth buried completion. It is enough that the positive germ fail to be jointly analytic at one point of the edge. No lower bound on the size of a real residual at an individual site enters this criterion. Conversely, in the analytic case all the actual log conditions suffice for a common local negative wall, namely the unique continuation of that germ. They do not ensure that it closes into a global physical chamber.

Only the implication from 1 to 2 needs a substantial new argument. We prove it below. The difficulty is that the physical residual of B, even if flat to every order, can be nonzero. Also a single zero wall need not transmit both phases after a turn. We use **two** real zero walls together with a simple angular zero of $\omega$. The proof derives a transport equation for a primitive of the exact one-turn difference. Its higher angular derivatives obey a cancellation estimate in the radial integral kernel. We give that estimate and the uniqueness argument for flat solutions explicitly.

# Two common graphs continue the physical data through the missing sector

## N1. A smaller sector suffices

Use E, A, B and M. We prove the following strengthening of M using the analytic algebra in X.

**Theorem N.** The equivalence in M holds with the wide-sector hypothesis of G2 replaced by (B1) and its full power asymptotics on smaller products. Thus the positive arm need have angular half-width only **strictly larger than $\pi/2$** in $u$, with a fixed complex strip in the circular variable. The true field and its characteristic data then initially need only the corresponding half-width strictly larger than $3\pi/4$. All other assumptions of M remain. In particular the first phase has positive degree-two coefficient and the angular Wronskian has a simple real zero. Under these assumptions a positive arm genuinely nonanalytic at the edge rules out every smooth matching completion.

The hypothesis on $u$ approaches the angles of the tangent disk in (NC1). We do not replace the strict inequality by that disk and do not deduce the fixed complex strip from smooth physical matching. The proof needs the two real negative arms to be common on an open collar, as would be necessary in a match. It then continues the characteristic data through a fixed number of additional sectors. This uses the two phases together. The characteristic data of an arbitrary log-free solution on a single given wall are not asserted to extend this far.

Here is a local version. Suppose $W_i,f_i$ in (M1) are initially holomorphic on independent characteristic sectors of half-width
$$
                         T_0>3\pi/4                            \tag{N1}
$$
and for the angle near $\theta_*$ where $c_1\ne0,\ \omega=0,\ \omega'\ne0$. Assume the power asymptotics of (M1)–(M2) and both common negative arms in addition to the exposed arms. Then the data admit an angular neighborhood, possibly smaller, and **full disks** in the two characteristic variables near zero. We prove this first. In the setting of the theorem, angular propagation to the whole edge then follows separately.

