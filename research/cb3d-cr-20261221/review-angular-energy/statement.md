In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. Here (NC1) for the graph means the bounded holomorphic extension under the (S1) bounds as in V. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.

Use the entire proof of U, RA and MV in their respective chapters below with all their actual premises. In RA and wherever RI5 is used, RV later in the manuscript supersedes all former instructions on the scalar kernel slots. All increments must use these projections. Omit any optional extensions not needed for the theorems being proved. The common conventions in OM1–2 give the low jets referred to in RC as NS1–2. Prove the last PF theorem including its physical selection, profile consequence, and every earlier result actually required as a dependency. The final chapter supplies detailed verification of the finite algebra which can be recomputed by the exact code appended. Only the radius-twelve option is needed.

Only the radius-twelve case is claimed. Disregard the optional CI and CU large-index paragraphs and any claim limited to an entirely different auxiliary geometry. 
# The radial factor in the physical tensor bound

## RG1. A choice of the actual angular coefficient

Use RC and OM on the MV2 initial sequence, with PR and without the optional high-index end. We can and do require that on each open interval between consecutive zeros of
$$
          \omega(\sigma)=\Im(\bar G G'),\qquad \sigma=b\theta ,
$$
the function $|\omega|$ first increases strictly with positive derivative and then decreases strictly with negative derivative, with just one critical point. All the zeros of $\omega$ are simple. We check the simultaneous selection since two simple zeros alone would not imply the stated derivative signs.

# A physical positive energy test after disappearance of the angular diagonal

## PE1. Claims and actual hypotheses

Continue on the initial MV2 sequence in the fixed reference charts of RC and RF. Keep the moving-graph bounds of MV4–5, fixed prescribed wave, $\eta=a^D$, $D>4$, and $0<t\le\eta^{B_*}$ for sufficiently large $B_*$. We now use
$$
          s=\eta^{7/8},\qquad \eta^{21/20}\le r\le\eta^{19/20}
                    \quad\text{on the input supports}.
$$
Use the notation of RC for the real phase coordinates with $G_1>0$, $p=p_1+i p_2$ on the buried graph (the weighted coordinate pressure), $H$ the graph factor, $\mu=p_2/p_1$. In this chapter $p$ in a harmonic exponent denotes that exponent separately. Let $w=\widetilde W/(t\eta)$ satisfy (OM.5) with actual effective side values
$$
    f_\eta=-h_0 p/(t\eta)+
             \frac{i\eta}{H p_1}\operatorname{div}
                                  (p_1^2 T\nabla\mu).             \tag{PE.1}
$$
Here $h_0$ is real, $T$ is smooth symmetric positive semidefinite with entries $X,rU,D_1$ as in (RC.2), and the functions are supported as above, with equal reflected data. As usual $w$ is the weighted even homogeneous solution in the reference tube. We use these estimates and limits:

1. On the entire reference cut $0<r<3s$ the change of the true weighted total is $t\eta w_o$ up to $o(t\eta^{12})$ in physical $L^2$. The change has derivatives through order two bounded by $O(t\eta^{-C})$ on a fixed interior subcone for $\eta^4<r<3s$, and the old total has bounds $O(\eta^{-C})$ there. The initial comparison of the old weighted value and normal derivative with $0,\partial_n\widetilde Z$ on this latter interval costs $o(t\eta^{15})$. The fixed powers in these derivative bounds are taken before choosing $B_*$. Use a sufficiently small power ball of exposed heights, as in RF5.
2. On the input supports the pressure has the actual comparison expansion of (RD.2) continued through degree five with $O(r^6)$ errors, obtained as in RC1 by the common Taylor series with the true exterior. Require
$$
 \int r^6 |f_\eta|\,dr\,d\sigma=o(\eta^6),\qquad
 \int r^5 f_\eta\,dr=o(\eta^6)
                       \quad\text{weakly in }\sigma .            \tag{PE.2}
$$
The last assertion means against each fixed smooth test. In particular it holds if the inputs of (OM.2) converge with the indicated power weights and $\widehat F(-6)=0$ for the limiting ordinary profile.
3. On each compact interval in $0<x=r/\eta<\infty$, take $X,U,D_1$ bounded and converging uniformly to smooth profiles $X_0,U_0,D_0$. Let
$$
 R=x\left[(3+x\partial_x)(-\omega' X_0/6+\omega U_0)
                            +\partial_\sigma(\omega D_0)\right]  \tag{PE.3}
$$
be nonzero. There is **no** requirement that $D_0$ be nonzero. The limiting profiles need not satisfy a uniform relative bound on $U_0$.

**Theorem PE.** Every such physical sequence satisfies, uniformly over all sufficiently small admissible exposed heights at each member,
$$
                   \Phi_{\rm new}(h)\ge c\,t^2\eta^{14}s^5       \tag{PE.4}
$$
for all sufficiently late members. In particular cancellation of the entire leading symbol, of the flux in (RF.2), and of arbitrarily many low powers at both radial ends does not suffice to escape a power lower bound in this regime. One can use (PE.4) with the finite realizations in GH having **both limiting diagonals zero**.

The proof uses a piecewise regular complex test on the actual sectors. Its buried conormal selects the nonnegative energy of the phase ratio, cancelling **every ordinary real height** there. Its jump on the cut can be tested using only the transverse part of the trace. A regular degree-six moment and the resonant return control the radial terms which would otherwise have no determined sign.

# Releasing the sixth radial moment by an angular phase test

## PF1. Result

Use PE1 but **remove** its last small moment in (PE.2). Assume instead
$$
       \eta^{-6}\int r^5 f_\eta(r,\sigma)\,dr
                \ \longrightarrow\ G(\sigma)h(\theta),\qquad
       h\ \text{real smooth},\quad h(0)=h(\pi)=0.                \tag{PF.1}
$$
Weak convergence on fixed smooth angular tests suffices. The error and first absolute bound in PE1 are unchanged. We keep fixed initial comparison graphs on the support of the expansion in the reference $ca$ tube. As in RC, the initial comparison on the supports may involve polynomial losses on $O(a^\infty)$ errors. These are absorbed there at all fixed orders used. Fix the phase in RC so that $G_1>0$.

**Theorem PF.** There are choices of the actual exterior in U2, PR and MV2, before the initial chambers and all profile choices, for which the lower bound (PE.4) holds with (PF.1). No upper bound on the size of $h$ independent of the sequence is needed. The test used below works for a neighborhood of the indicated low exterior coefficients at small fixed $b$, subject to the original compatibility and symmetry. The conclusion does not follow by perturbing a small right hand side in (PE.10).

In particular one need not impose a vanishing sixth moment anywhere in angle as a separate input for the following class. Assume $F,X_0,D_0,U_0$ are smooth rapidly decreasing limiting profiles as in LG2, satisfying the **whole** meromorphic cancellation of (OM.8) with (PE.3). Assume (PF.1)'s convergence with $h=\widehat F(-6)$, as holds with the weighted input convergence of LG3, and all other physical hypotheses of PE1 apart from its last small moment. Then the endpoint condition follows. Indeed (OM.9) still holds as a moment identity. Its first equation at either zero of $\omega$ forces
$\int x^3(X_0/6+D_0)\,dx=0$
there. The two nonnegative entries vanish there pointwise, so (PE.3) gives $R=0$ there. The full bracket at that angle gives $(z-2)\omega' m(z)\widehat F(z)=0$ there, hence the required endpoint zeros. In particular the theorem does not depend on the value of the limiting angular diagonal, on a fixed support ratio, on extending the actual sector solution through the vertex, or on assuming any fixed nonzero exterior-face mismatch.

The issue is that an unknown angular function multiplying a negative degree-six wave can now affect both flux and observation. We cancel its entire contribution after integration over angle. We give the details of the small-$b$ coefficient and of the angular endpoint argument.


The ending PF assertion is the main theorem. RF through the physical lower bound and PE through PE4 are used as preliminary estimates, without claims on applications to named Gaussian examples LG, GH. Rapid decay means smooth decay of every fixed derivative faster than every power at both endpoints. The degree-three pressure formula referred to in PE as RD.2 is proved in PE3. Verify the mixed Green test, signs, shift-eight calculation and transpose, angular selection and both singular endpoint arguments. No CB decision is asserted.
