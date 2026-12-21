In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Write $J(x,y,z)=(x,-y,z)$. Use the $e^{ir}/(4\pi r)$ normalization for outgoing far fields.
Prove Theorem W below from the full mathematical argument including the actual recomputation and convergence of its deformations. Earlier auxiliary constructions and estimates are included in the proof to justify all dependencies. They do not transfer their spectral data to this example. In particular all-order exterior correction from other examples, full matching or any general CB conclusion is outside this assertion.
# Exact whole-circle matching of the two real leading conormals

## W1. The theorem

**Theorem W.** In the model mirror problem there are genuine finite smooth one-seam pairs $A,MA$ with no hidden common fluid, with both individual exteriors connected, with $JA=A$ and with the fixed five-jet of O1, for which the following assertions hold on the **same** difference chamber and outer envelope.

1. The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5 .
$$
Its even part at one with respect to $J$ has dimension two.
2. The true exterior pressure under the sole unit wave $e^{iz}$ has leading coefficient $G(\theta)$ in $g=sG+O(s^2)$, with two independent directions. Here $s$ is distance on $\Sigma$ from the edge. There are two independent real functions $v_1^*,v_2^*$ from the genuine even part of that complete eigenspace such that
$$
       \partial_{\nu_Q}(v_1^*,v_2^*)^{\mathsf T}|_\Sigma
                              =s G(\theta)+O(s^2)
                  \quad\text{on the entire circle}.                \tag{W.1}
$$
The agreement is exact in every angular frequency at this order, including the constant mode. Neither pure-wave quadrature is replaced by freely chosen exterior data.
3. At the time of the leading-order alignment the graph displacements on the central wall may be taken flat at the seam, including on the buried side. The chamber and the true exterior are recomputed at all steps, including the distant end movements restoring the spectrum.

This statement concerns the first coefficient in the distance variable, not the entire face or infinitely many distance orders. The proof alone does not enforce $T_{10}=0$ or any analytic continuation criterion on the open exposed face. In particular it is distinct from the all-order *exterior-only* theorem. Here we use smooth controls compactly supported on successively smaller annuli. A positive-side analyticity requirement of an exact mirror solution would be a further issue for those controls.


Also prove the strengthened Theorem H on the same physical problem. Using a different central geometry of the kind specified in B, the full-circle equalities W can be accompanied by the additional exact condition $d_Q(\theta)=0$ at all angles, hence agreement of both true pressures with the two corresponding chamber conormals through order four in the seam distance on $\Sigma$, while retaining the entire triplet at one. Check the uniform hypotheses needed to solve all angular modes. No claim at the next free order is made.

In addition prove Theorem J below. On one actual legal finite geometry of the kind in H (the geometric parameters can be chosen anew) match through distance order six in both physical components on the entire circle and simultaneously kill the true exterior degree-ten obstruction. Preserve the exact complete triple and all the stated symmetries and physical conditions. Do not infer a match on the face.

Prove the following all-orders actual assertion on the same single final geometry, with all its dependencies, including the angular and radial limits, retuning and real plane-wave normalization. No identification on the open face or final CB claim is requested.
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


Prove also the extension V: the entire open positive arm can be real analytic without a rotational open patch, simultaneously with all the conditions in Theorem N including the conormals of the true physical exterior and chamber. The holomorphic estimates asserted mean precisely (S1) below and the indicated $O(|u|^2)$ bound. There is no assumption of bounded growth at additional angles or uniform continuation inside a far spherical cap. S2–S4 are included only for the analytic chart and kernel estimates used here. There is no need to verify unrelated calibrations, any independent assertion called NC1, or any further claim of exclusion. In particular V by itself is not intended to prove a match or to control all other completions.
0<|u|<r_0,\qquad |\arg u|<\pi/2+\epsilon,\qquad
 |\Im\theta|<c\sqrt{|u|}                                      \tag{S1}
$$
for some $\epsilon,c>0$, with $|H|\le C |u|^2$,
# Analytic positive arm in the two-sided all-order construction

## V1. Scope and reference charts

**Proposition V.** Theorem N can be achieved with the entire open positive arm real analytic and with no rotational open patch there. Its graph in the physical seam coordinate extends to a sector of the form (S1) of the analytic exterior chapter, with $|H|\le C|u|^2$ and hence satisfying the wall extension requirement of (NC1). Both conormal jets still agree to all orders on the same geometry. The strict end and neck regime of N is retained, so this change of regularity alone cannot overcome a remote obstruction on that geometry.

