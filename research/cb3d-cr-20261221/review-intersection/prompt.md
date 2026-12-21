Run_id: 20261221T114225Z_eb2ddff35732. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Here $\Phi=-\Im\operatorname{tr}V$. In this theorem the seam may be any smooth closed right-angle crossing in the one-room geometry of G1 unless more is specified. The only physical incident field is the one specified in the model. Interpret internal chapter references by their letter prefixes, including any reused notation defined anew. No uniqueness claim for all CB obstacles is made.

Prove K1–K7, F1–F6, JI1–JI6 and AI1–AI2 in the attached proof as a single result. In particular prove bounded invertibility of the trace transfer, the quantitative genuine $2/3$ singular coefficient obstruction independent of all exposed continuations, its infinite-rank variation in every buried patch in the stated sense, its detection for all but discrete scales, its detection at every scale for the stated rotational intersections, and the real family test. Prove all inputs used here from G and B3. The following text from the answer also specifies the conclusions.
## K1. Result

Work at \(k=1\), with \(M(x,y,z)=(-x,y,z)\) and unit incident field \(p=e^{iz}\). Use exactly the assumptions, domains and signs of G1 in the two-sided trace proof. Put
\[
         D=A\cap B,\qquad G_D=\mathbb R^3\setminus\overline D .
\]
Its boundary is \(I\cup MI\cup\Gamma\). Indeed away from the seam the partition and the definition of the buried face give precisely these two open boundary pieces, and the crossing has one quadrant of intersection at the seam. Locally the closure of the open intersection is the intersection of the closures, by transversality there and by the smooth sides elsewhere. The exterior consists of \(E,Q,MQ,\Sigma,M\Sigma\), with the two open faces joining the respective adjacent open pieces. In particular it is connected. The boundary is Lipschitz, with exterior angle \(3\pi/2\). We use its genuine sound-soft total \(Y\), defined using the exact same incident plane and the Sommerfeld condition. It satisfies \(Y\circ M=Y\) by uniqueness. No smoothness condition on this auxiliary material beyond those stated is needed.

Write \(X=L^2(\Sigma;\mathbb C)\). For \(h\) smooth and compactly supported on the open face, solve the **outgoing, zero-incident** problem on \(G_A\) with value \(h\circ M\) on \(M\Sigma\) and zero value on \(I\). Define \(P h\) as its trace on \(\Sigma\). The map extends boundedly to \(X\), and
\[
       \|P\|_{\rm ess}\le 1/\sqrt 2,\qquad
       \mathrm{Id}-P:X\longrightarrow X
                     \text{ has a bounded inverse}.                    \tag{K1}
\]
The physical trace \(\chi_c=U_A|_\Sigma\) satisfies
\[
        \chi_c=(\mathrm{Id}-P)Y|_\Sigma,\qquad
        K^{-1}\|Y|_\Sigma\|_2\le\sqrt\Phi
                          \le K\|Y|_\Sigma\|_2 .                         \tag{K2}
\]
The objective uses the current envelope total \(Z\), its true conormal, and both room problems of G1, including all Dirichlet resonances. The constants are uniform on compact smooth families with fixed positive margins as in G7, using a continuous bounded coercive impedance prescription after surface pullback. In particular a fixed choice \(C=i\,\mathrm{Id}\) is available. If the buried arm and its mirror are unchanged then the auxiliary obstacle \(D\) and its total \(Y\) are unchanged. Both inequalities hold for every such exposed-arm change retaining the hypotheses. In contrast the envelope \(O\), the surface \(\Sigma\), the operator \(P\), and the actual pressure used in \(\Phi\) generally change.

## F1. Precise setup and assertions

Use the one-room mirror geometry of G1 in the two-sided trace proof, with true incident \(e^{iz}\), model frequency one and \(B=MA\), \(M(x,y,z)=(-x,y,z)\). Use \(D=A\cap B\), its exterior \(G_D\) and its actual Dirichlet total \(Y\) of K1 in the intersection proof. In particular \(\partial D=I\cup MI\cup\Gamma\), \(G_D=G_A\cup G_B\) is connected and has angle \(\alpha=3\pi/2\) at the smooth closed seam. The only condition on the exposed continuation of \(I\) is that the resulting materials retain the stated geometry, including their true smooth joining and all the physical conditions. The assignment of the two buried sides is fixed. Thus \(I,MI,\Gamma\) determine \(D\). For example this follows from the separation by the prescribed two faces and their interior sides, since every component of their complement meets one of those faces locally and the unbounded component is exterior.

Take local signed distances to the smooth extensions of the two crossing walls, together with the arclength \(\theta\) of the nearest point on \(\Gamma\). The distance pair has polar coordinates \((r,\varphi)\) oriented so the exterior occupies \(0<\varphi<\alpha\), the two open buried faces lying at its endpoints. These coordinates are smooth and orthonormal to first order at \(r=0\) in Cartesian transverse variables. They exist in one uniform tube by the orthogonal crossing and compactness. Take mirror-related extensions, so \(M\) sends \(\varphi\) to \(\alpha-\varphi\) and leaves \(r,\theta\) fixed. Angles \(\pi/2\) and \(\pi\) represent the two exposed faces when using the actual smooth physical walls as the extensions. Put
\[
             \nu=\pi/\alpha=2/3,\qquad t=-\log r .
\]
For any smooth complex test \(\psi(\theta)\), define \(a_\psi(Y)\) by the asymptotic formula
\[
      \int_\Gamma \psi(\theta)Y(t,\varphi,\theta)\,d\theta
           =a_\psi(Y)e^{-\nu t}\sin(\nu\varphi)
                   + e^{-\gamma t} R_\psi(t,\varphi),\qquad
      R_\psi\in H^1((T,\infty)\times(0,\alpha)),                        \tag{F1}
\]
where \(\nu<\gamma<1\) is arbitrary and \(T\) is fixed sufficiently large. The product is bilinear. The measure \(d\theta\) is arclength on \(\Gamma\). The angle brackets below, where used, likewise do not conjugate either factor.

The following statements hold.

* Formula (F1) exists, the coefficient is unique and independent of the smooth extensions, and its value is continuous under smooth geometry changes in the usual compact charts with smoothly transported tests. It depends on the true incident field and the buried geometry alone.
* Any equality of the two full complex far fields forces \(a_\psi(Y)=0\) for every \(\psi\). No priors on the exposed continuation are needed for this necessity. A nonzero coefficient excludes **every** such continuation. On compact smooth families with the margins of (K2), the true \(\sqrt\Phi\) has a quantitative lower bound in terms of this coefficient and the constants in the estimates below.
* Fix **any** nonempty open patch \(J\) relatively compact in \(I\). Under real outward material displacements \(h\in C_c^\infty(J;\mathbb R)\) and their reflections on \(MI\), and any \(N\) complex-linearly independent smooth edge functions \(\psi_1,\ldots,\psi_N\), the differential of \(h\mapsto (a_{\psi_j}(Y))_{j=1}^N\) has image spanning \(\mathbb C^N\) over \(\mathbb C\). In particular it has real rank at least \(N\). This is a first derivative of the true incident-plus-scattered solution. No added waves are present.
* The set of buried arms with some \(a_\psi(Y)\ne0\) is open and dense locally in the smooth geometry class, even if variations for density are confined to \(J\) and its mirror, with the seam and its full neighborhood unchanged. At every point where all coefficients vanish, for each \(N\) the exceptional set is locally contained in a real-analytic submanifold of real codimension \(N\) in a Banach chart of patch displacements specified below. Conversely the selected \(N\) independent real scalar conditions can be restored locally by genuine nonlinear patch controls. No simultaneous restoration of infinitely many coefficients is asserted.

## JI1. Results

1. Fix any admissible buried-arm geometry, hence \(D\). Allow arbitrary positive dilations of the buried geometry and arbitrary admissible exposed continuations after dilation. At all but a discrete set of scales there is no matching continuation. The exceptional set has no accumulation at zero and is finite in every bounded interval of scales. This makes no assertion of the existence of even one exceptional matching scale.
2. Suppose \(D\) is invariant under rotations about the \(x\)-axis and has a circular seam of positive radius in the plane \(x=0\). At **every** scale there is no matching exposed continuation. In fact all sufficiently large positive angular orders of the genuine incident field give a nonzero \(2/3\) coefficient after projection. The negative conclusion persists on an open neighborhood of each such buried geometry in the smooth geometry class, including nonrotational perturbations. No compactness prior on the exposed continuations is needed.
3. For the radial family in Section IV of CR with \(f\) replaced by \(\epsilon f\), fix any \(b>0\), including the suggested Bessel scale. Except at a discrete subset of real \(\epsilon\) the corresponding buried arm admits no matching exposed continuation. This includes every sufficiently small \(|\epsilon|\), with the threshold depending on \(b\). On a bounded \(\epsilon\)-interval only finitely many values are left undetermined by this test. We do not infer the status of a specified nonzero parameter from genericity.

The first assertion changes the geometric size at the original frequency. A frequency variable is used below to analyze the rescaled fixed domain. The angular projections in the second assertion use only the given pure incident plane.

# How small pressure error controls the intersection coefficient

This author calculation uses the one-room geometry and notation of G1, K1 and F1. For each fixed smooth seam test \(\psi\) the actual first reentrant coefficient satisfies the estimate
\[
          |a_\psi(Y)|\le K_{\psi,\delta}\tau^{1-\delta},
       \qquad \tau=\sqrt\Phi\le1,\quad 0<\delta<1 .                    \tag{AI1}
\]
All constants are uniform on compact smooth families as in G7, K6 with transported tests. This improves the error power obtained just by optimizing (F4). The proof uses the actual physical field on the two sides of a cut. No control on the continuation of any approximate room solution is assumed.


The radial family is given by
$R=b\exp(P_5(v)/(1+(2v)^6)+v^7/2+\epsilon v^6 f)$ on unit directions, $v=\omega_x$, $P_5(v)=v+v^2+11v^3/6+95v^4/24+(b^2/15+1189/120)v^5$, $f=(\omega_y+2\omega_z+\omega_y\omega_z)/10$.
. Proof:
# theorem thm:intersection_release

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Here $\Phi=-\Im\operatorname{tr}V$. In this theorem the seam may be any smooth closed right-angle crossing in the one-room geometry of G1 unless more is specified. The only physical incident field is the one specified in the model. Interpret internal chapter references by their letter prefixes, including any reused notation defined anew. No uniqueness claim for all CB obstacles is made.

Prove K1–K7, F1–F6, JI1–JI6 and AI1–AI2 in the attached proof as a single result. In particular prove bounded invertibility of the trace transfer, the quantitative genuine $2/3$ singular coefficient obstruction independent of all exposed continuations, its infinite-rank variation in every buried patch in the stated sense, its detection for all but discrete scales, its detection at every scale for the stated rotational intersections, and the real family test. Prove all inputs used here from G and B3. The following text from the answer also specifies the conclusions.
## K1. Result

Work at \(k=1\), with \(M(x,y,z)=(-x,y,z)\) and unit incident field \(p=e^{iz}\). Use exactly the assumptions, domains and signs of G1 in the two-sided trace proof. Put
\[
         D=A\cap B,\qquad G_D=\mathbb R^3\setminus\overline D .
\]
Its boundary is \(I\cup MI\cup\Gamma\). Indeed away from the seam the partition and the definition of the buried face give precisely these two open boundary pieces, and the crossing has one quadrant of intersection at the seam. Locally the closure of the open intersection is the intersection of the closures, by transversality there and by the smooth sides elsewhere. The exterior consists of \(E,Q,MQ,\Sigma,M\Sigma\), with the two open faces joining the respective adjacent open pieces. In particular it is connected. The boundary is Lipschitz, with exterior angle \(3\pi/2\). We use its genuine sound-soft total \(Y\), defined using the exact same incident plane and the Sommerfeld condition. It satisfies \(Y\circ M=Y\) by uniqueness. No smoothness condition on this auxiliary material beyond those stated is needed.

Write \(X=L^2(\Sigma;\mathbb C)\). For \(h\) smooth and compactly supported on the open face, solve the **outgoing, zero-incident** problem on \(G_A\) with value \(h\circ M\) on \(M\Sigma\) and zero value on \(I\). Define \(P h\) as its trace on \(\Sigma\). The map extends boundedly to \(X\), and
\[
       \|P\|_{\rm ess}\le 1/\sqrt 2,\qquad
       \mathrm{Id}-P:X\longrightarrow X
                     \text{ has a bounded inverse}.                    \tag{K1}
\]
The physical trace \(\chi_c=U_A|_\Sigma\) satisfies
\[
        \chi_c=(\mathrm{Id}-P)Y|_\Sigma,\qquad
        K^{-1}\|Y|_\Sigma\|_2\le\sqrt\Phi
                          \le K\|Y|_\Sigma\|_2 .                         \tag{K2}
\]
The objective uses the current envelope total \(Z\), its true conormal, and both room problems of G1, including all Dirichlet resonances. The constants are uniform on compact smooth families with fixed positive margins as in G7, using a continuous bounded coercive impedance prescription after surface pullback. In particular a fixed choice \(C=i\,\mathrm{Id}\) is available. If the buried arm and its mirror are unchanged then the auxiliary obstacle \(D\) and its total \(Y\) are unchanged. Both inequalities hold for every such exposed-arm change retaining the hypotheses. In contrast the envelope \(O\), the surface \(\Sigma\), the operator \(P\), and the actual pressure used in \(\Phi\) generally change.

## F1. Precise setup and assertions

Use the one-room mirror geometry of G1 in the two-sided trace proof, with true incident \(e^{iz}\), model frequency one and \(B=MA\), \(M(x,y,z)=(-x,y,z)\). Use \(D=A\cap B\), its exterior \(G_D\) and its actual Dirichlet total \(Y\) of K1 in the intersection proof. In particular \(\partial D=I\cup MI\cup\Gamma\), \(G_D=G_A\cup G_B\) is connected and has angle \(\alpha=3\pi/2\) at the smooth closed seam. The only condition on the exposed continuation of \(I\) is that the resulting materials retain the stated geometry, including their true smooth joining and all the physical conditions. The assignment of the two buried sides is fixed. Thus \(I,MI,\Gamma\) determine \(D\). For example this follows from the separation by the prescribed two faces and their interior sides, since every component of their complement meets one of those faces locally and the unbounded component is exterior.

Take local signed distances to the smooth extensions of the two crossing walls, together with the arclength \(\theta\) of the nearest point on \(\Gamma\). The distance pair has polar coordinates \((r,\varphi)\) oriented so the exterior occupies \(0<\varphi<\alpha\), the two open buried faces lying at its endpoints. These coordinates are smooth and orthonormal to first order at \(r=0\) in Cartesian transverse variables. They exist in one uniform tube by the orthogonal crossing and compactness. Take mirror-related extensions, so \(M\) sends \(\varphi\) to \(\alpha-\varphi\) and leaves \(r,\theta\) fixed. Angles \(\pi/2\) and \(\pi\) represent the two exposed faces when using the actual smooth physical walls as the extensions. Put
\[
             \nu=\pi/\alpha=2/3,\qquad t=-\log r .
\]
For any smooth complex test \(\psi(\theta)\), define \(a_\psi(Y)\) by the asymptotic formula
\[
      \int_\Gamma \psi(\theta)Y(t,\varphi,\theta)\,d\theta
           =a_\psi(Y)e^{-\nu t}\sin(\nu\varphi)
                   + e^{-\gamma t} R_\psi(t,\varphi),\qquad
      R_\psi\in H^1((T,\infty)\times(0,\alpha)),                        \tag{F1}
\]
where \(\nu<\gamma<1\) is arbitrary and \(T\) is fixed sufficiently large. The product is bilinear. The measure \(d\theta\) is arclength on \(\Gamma\). The angle brackets below, where used, likewise do not conjugate either factor.

The following statements hold.

* Formula (F1) exists, the coefficient is unique and independent of the smooth extensions, and its value is continuous under smooth geometry changes in the usual compact charts with smoothly transported tests. It depends on the true incident field and the buried geometry alone.
* Any equality of the two full complex far fields forces \(a_\psi(Y)=0\) for every \(\psi\). No priors on the exposed continuation are needed for this necessity. A nonzero coefficient excludes **every** such continuation. On compact smooth families with the margins of (K2), the true \(\sqrt\Phi\) has a quantitative lower bound in terms of this coefficient and the constants in the estimates below.
* Fix **any** nonempty open patch \(J\) relatively compact in \(I\). Under real outward material displacements \(h\in C_c^\infty(J;\mathbb R)\) and their reflections on \(MI\), and any \(N\) complex-linearly independent smooth edge functions \(\psi_1,\ldots,\psi_N\), the differential of \(h\mapsto (a_{\psi_j}(Y))_{j=1}^N\) has image spanning \(\mathbb C^N\) over \(\mathbb C\). In particular it has real rank at least \(N\). This is a first derivative of the true incident-plus-scattered solution. No added waves are present.
* The set of buried arms with some \(a_\psi(Y)\ne0\) is open and dense locally in the smooth geometry class, even if variations for density are confined to \(J\) and its mirror, with the seam and its full neighborhood unchanged. At every point where all coefficients vanish, for each \(N\) the exceptional set is locally contained in a real-analytic submanifold of real codimension \(N\) in a Banach chart of patch displacements specified below. Conversely the selected \(N\) independent real scalar conditions can be restored locally by genuine nonlinear patch controls. No simultaneous restoration of infinitely many coefficients is asserted.

## JI1. Results

1. Fix any admissible buried-arm geometry, hence \(D\). Allow arbitrary positive dilations of the buried geometry and arbitrary admissible exposed continuations after dilation. At all but a discrete set of scales there is no matching continuation. The exceptional set has no accumulation at zero and is finite in every bounded interval of scales. This makes no assertion of the existence of even one exceptional matching scale.
2. Suppose \(D\) is invariant under rotations about the \(x\)-axis and has a circular seam of positive radius in the plane \(x=0\). At **every** scale there is no matching exposed continuation. In fact all sufficiently large positive angular orders of the genuine incident field give a nonzero \(2/3\) coefficient after projection. The negative conclusion persists on an open neighborhood of each such buried geometry in the smooth geometry class, including nonrotational perturbations. No compactness prior on the exposed continuations is needed.
3. For the radial family in Section IV of CR with \(f\) replaced by \(\epsilon f\), fix any \(b>0\), including the suggested Bessel scale. Except at a discrete subset of real \(\epsilon\) the corresponding buried arm admits no matching exposed continuation. This includes every sufficiently small \(|\epsilon|\), with the threshold depending on \(b\). On a bounded \(\epsilon\)-interval only finitely many values are left undetermined by this test. We do not infer the status of a specified nonzero parameter from genericity.

The first assertion changes the geometric size at the original frequency. A frequency variable is used below to analyze the rescaled fixed domain. The angular projections in the second assertion use only the given pure incident plane.

# How small pressure error controls the intersection coefficient

This author calculation uses the one-room geometry and notation of G1, K1 and F1. For each fixed smooth seam test \(\psi\) the actual first reentrant coefficient satisfies the estimate
\[
          |a_\psi(Y)|\le K_{\psi,\delta}\tau^{1-\delta},
       \qquad \tau=\sqrt\Phi\le1,\quad 0<\delta<1 .                    \tag{AI1}
\]
All constants are uniform on compact smooth families as in G7, K6 with transported tests. This improves the error power obtained just by optimizing (F4). The proof uses the actual physical field on the two sides of a cut. No control on the continuation of any approximate room solution is assumed.


The radial family is given by
$R=b\exp(P_5(v)/(1+(2v)^6)+v^7/2+\epsilon v^6 f)$ on unit directions, $v=\omega_x$, $P_5(v)=v+v^2+11v^3/6+95v^4/24+(b^2/15+1189/120)v^5$, $f=(\omega_y+2\omega_z+\omega_y\omega_z)/10$.

## proof
# Two-sided physical trace control, both phases and the whole spectral cluster

Author calculation for CR, Sections III and VI. The status of CB stays OPEN. This file is independent of the shape derivative or a fractional-power expansion of the Robin problem. All constants below are estimates for the specified domains. No assertion of uniformity over unrestricted CB geometries is intended.

## G1. Setting and results

Work at \(k=1,d=e_z\). Use the exact incident field \(p=e^{iz}\). Let \(A\) be legal, \(B=MA\), where \(M\) changes just the sign of \(x\). Assume the one-room geometry of Section III of the CR prompt. More explicitly, the connected exterior \(G_A\) is partitioned into the connected open room \(Q=B\setminus\overline A\), the connected unbounded exterior \(E\) of the envelope \(O=\operatorname{int}\overline{A\cup B}\), and their open common face \(\Sigma\). The boundary of \(Q\) consists of \(\Sigma\), the buried face \(I\) and their common smooth closed edge \(\Gamma\). The boundary of \(E\) consists of \(\Sigma,M\Sigma,\Gamma\). The entire smooth wall of \(A\) consists of \(I,M\Sigma,\Gamma\). Both dihedra have interior angle \(\pi/2\) along \(\Gamma\). These subdomains are Lipschitz with smooth faces extending smoothly past the edge. In particular \(\overline\Sigma\cap\partial A=\Gamma\). The room is nonempty and lies in \(x<0\). The room volume alone gives \(|A\triangle B|>0\). All hypotheses on connectedness, smooth embedding and the partition are assumptions to check in any proposed construction.

Write \(L=-\Delta-1\), \(n\) for the normal on \(\Sigma\) pointing from \(Q\) to \(E\). Let \(U=U_A\) be the physical Dirichlet total, \(Z\) the outgoing Dirichlet total of \(O\) with the same incident field. Set
\[
 q=\partial_n Z,\qquad g_1=\Re q,\quad g_2=\Im q,\qquad
 f_A=U|_\Sigma,\qquad U_1=\Re U,\quad U_2=\Im U.
\]
The pressure is taken on the \(E\) side. The operator \(C=R+iH\) on \(L^2(\Sigma)\) is bounded, with \(R,H\) complexifications of real symmetric operators and \(H\ge c\,\mathrm{Id}\), \(c>0\).
Denote by \(v_j\) the solution of
\[
 Lv_j=0\ \text{in }Q,\quad v_j=0\ \text{on } I,\quad
 \partial_n v_j+C t_j=g_j,\quad t_j=v_j|_\Sigma.
\]
Let \(V_{ij}=\int_\Sigma g_i t_j\), \(\Phi=-\Im\operatorname{tr}V\),
\(w=v_1+i v_2,\ f=t_1+i t_2\).

For every fixed ball \(B_R\) containing \(\overline O\) in its interior there is a finite \(K\) such that
\[
 K^{-1}\sqrt{\Phi}\le \|f_A\|_{L^2(\Sigma)}
       \le K\|f\|_{L^2(\Sigma)}\le K^2\sqrt{\Phi},                      \tag{G1}
\]
\[
 \begin{split}
 &\|U-Z\|_{L^2(E\cap B_R)}+\|F_A-F_O\|_{L^\infty(S^2)}
       +\|F_A-F_B\|_{L^\infty(S^2)}+\|U-w\|_{L^2(Q)}
 \\
 &\hspace{12mm}+\sum_{j=1}^2\left(
       \|U_j-v_j\|_{L^2(Q)}+\|\Im v_j\|_{H^1(Q)}\right)
       \le K\sqrt\Phi .                                                \tag{G2}
 \end{split}
\]
Here \(R\) in \(B_R\) denotes a radius and \(F\) uses the coefficient of \(e^{ir}/(4\pi r)\). The quantitative control of both phases requires an estimate in addition to the bound for \(w\).

For the entire real Dirichlet spectral projection \(P_\delta\) of \(-\Delta_Q\) onto \([1-\delta,1+\delta]\), \(0<\delta\le1\), put \(e_j=P_\delta\Re v_j\). Then, with constants independent of \(\delta\),
\[
 \begin{split}
 \|L e_j\|_2&\le K\sqrt{\Phi},\\
 \|U_j-e_j\|_{L^2(Q)}+
 \sup_{\Psi\in H^2(Q),\,\Psi|_I=0,\,\|\Psi\|_{H^2}\le1}
 \left|\int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)\right|
     &\le K\delta^{-1}\sqrt{\Phi}.                                    \tag{G3}
 \end{split}
\]
Here \(\gamma\) means restriction to \(\Sigma\). We give consequences for physical lower bounds in G6 and G7.

## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).

**Robin inverse.** On \(X_Q=\{u\in H^1(Q):u|_I=0\}\) use the sesquilinear form
\[
 a(u,z)=\int_Q(\nabla u\cdot\nabla\bar z-u\bar z)
        +\int_\Sigma (C\gamma u)\overline{\gamma z}.
\]
The trace into \(L^2\) is compact on this bounded Lipschitz domain, so the form operator is an invertible positive shifted bulk operator plus a compact perturbation. In its kernel the imaginary part forces trace zero on \(\Sigma\). The normal derivative vanishes there too, in the weak sense. Extension by zero across an interior piece of \(\Sigma\) solves the homogeneous equation weakly and is zero on an open set. Thus the kernel is zero. This proves the bounded inverse on the full dual, including at any Dirichlet resonance. In particular \(L^2(\Sigma)\) Robin data give an \(H^1(Q)\) estimate.

**A trace estimate and its transpose.** If \(z\) solves the room Robin problem with datum \(h\in L^2(\Sigma)\), its trace on \(\Sigma\), extended by zero on \(M\Sigma\), belongs to \(H^1(\partial E)\) with norm at most \(K\|h\|_2\). The outgoing and incoming exterior Dirichlet to Neumann maps \(T_+,T_-\), using direction \(n\) into the exterior on \(\Sigma\) and the analogous direction on \(M\Sigma\), satisfy
\[
 \|T_\pm u\|_{L^2(\partial E)}\le K\|u\|_{H^1(\partial E)}.               \tag{G4}
\]
Each is symmetric for the bilinear pairing by the second Green identity and the vanishing of the sphere pairing between two outgoing solutions or two incoming solutions. The same estimate holds for the smooth exterior \(G_A\).

Here is a proof of the regularity needed for these statements. On a bounded patch of the room use a real smooth vector field \(X\) chosen globally so that \(X\cdot N\ge c_0>0\) on \(\Sigma\) and \(X\cdot N\le-c_0\) on \(I\), with \(N\) the outward normal of the room. At the edge take the difference of the two extended unit normals and combine the local choices by a partition of unity. Integrate the divergence of
\[
 X|\nabla z|^2-2\Re\big((X\cdot\nabla\bar z)\nabla z\big).
\]
The volume integral is bounded in absolute value by \(K(\|z\|_{H^1}^2+\|\Delta z\|_2^2)\) by cancellation of the mixed second derivatives. On \(I\) the boundary integrand for zero trace is \(-(X\cdot N)|\partial_N z|^2\). On \(\Sigma\) it is
\[
 (X\cdot N)(|\nabla_\tau z|^2-|\partial_N z|^2)
 -2\Re((X_\tau\cdot\nabla_\tau\bar z)\partial_N z).
\]
Absorbing the cross term bounds the tangential gradient on \(\Sigma\) and the normal derivative on \(I\) in \(L^2\) by \(K(\|z\|_{H^1}+\|\Delta z\|_2+\|\partial_N z\|_{L^2(\Sigma)})\).

For the initially weak solution use \((-\Delta+1)z=2z\) with fixed right side and approximate the Neumann data \(h-C\gamma z\) by smooth functions supported inside \(\Sigma\). The shifted mixed problem is coercive, hence these solutions converge in \(H^1\). Each belongs to \(H^2\) by the reflected homogeneous mixed estimate above near the edge and a smooth local Neumann lift away from it. The divergence identity for \(H^2\) functions is valid by the trace theorem and integration by parts. Each approximating trace on \(\Sigma\) vanishes along \(\Gamma\), since \(H^2\) embeds in continuous functions on this three-dimensional Lipschitz room by Sobolev extension. Thus it admits the asserted \(H^1\) zero extension on \(\partial E\) by the surface trace theorem. The uniform bounds and weak compactness give the claim for \(z\).

In the exterior choose a compactly supported \(X\) with positive dot product against both outward domain normals on the two faces. Use their sum near the edge. Apply the same identity with the opposite sign to bound the unknown normal derivative by the tangential gradient and local bulk norms. First take restrictions of smooth ambient functions for boundary data, subtracting their lifts to obtain \(H^2\) by the Dirichlet estimate. Such restrictions are dense in \(H^1\) on the Lipschitz boundary. Indeed one may localize by ambient smooth cutoffs to Lipschitz graph patches, approximate in the graph base by smooth functions, then extend in the vertical direction with a cutoff equal to one on the relevant graph. The exterior \(H^1\) estimate and weak definition of normal derivative pass the bound to the limit. This proves (G4).

## G3. Exact zero, including the physical normalization

Symmetry of the bilinear form \(a(u,\bar z)\) yields \(V=V^\top\). Its sesquilinear version gives
\[
 \Phi=\sum_{j=1}^2\int_\Sigma\bar t_j H t_j
 \quad\text{and}\quad
 c\sum\|t_j\|_2^2\le\Phi\le\|H\|\sum\|t_j\|_2^2.
\]
Neither real pressure can be omitted. If \(a_1g_1+a_2g_2\) vanished on any open face patch with real constants, \(a_1\Re Z+a_2\Im Z\) would have zero Cauchy data and hence vanish in \(E\). Its asymptotic on a ray with \(z\) increasing is \(a_1\cos z+a_2\sin z+O(|x|^{-1})\) where \(|x|\) here means Euclidean distance to the origin. This forces both constants to vanish.

Suppose \(\Phi=0\). Then both \(t_j=0\). Across \(\Sigma\), \(w\) and \(Z\) have zero value and the same derivative \(q\) in direction \(n\). Consequently their union gives an \(H^1_{\rm loc}\) function in \(G_A\) with finite \(H^1\) norm up to the physical wall on every bounded region. This follows from the weak first derivative formula on the Lipschitz pieces, whose interface terms cancel. The weak Helmholtz identity follows by the normal derivative cancellation for tests compactly supported in \(G_A\). The edge belongs to the boundary of \(G_A\) and the wall trace is zero on \(I\) and \(M\Sigma\), hence zero as a full Sobolev trace. Density of zero-trace tests also gives the weak equation up to the wall. There is no additional edge term. The field has the prescribed incident part and outgoing scattered part by its exterior restriction. It is \(U\) by uniqueness. Since \(M\) fixes the incident field and \(E\), uniqueness gives \(Z\circ M=Z\) and \(U_B=U\circ M\) in \(G_B\). Therefore \(F_A=F_B\) everywhere.

Conversely that far-field equality makes the two totals identical on \(E\) by outgoing uniqueness outside a ball and continuation. On \(\Sigma\) the trace vanishes by the \(B\)-wall and on \(M\Sigma\) by the \(A\)-wall, so this common field is \(Z\). The two real parts in the sense \(U_1,U_2\) above then solve the room problems with zero trace, by smoothness across the open interface and Green's identity on the room. Uniqueness proves \(\Phi=0\). In particular the impedance contributes nothing at an exact zero. No condition is imposed on any hidden component by this proof, which specifically assumes the one-room partition.

For \(P\) orthogonal with \(Pe_z=d\), \(D_{\rm phys}=k^{-1}P D\), the transformed total is \(U_D(kP^\top X)\). The incident coefficient is one, and the transformed far field is \(k^{-1}F_D(P^\top\omega)\) by the factor \(1/(4\pi k|X|)\). No half-turn is asserted.

## G4. Two jumps and the quantitative direction from Robin to physical traces

Define the piecewise field
\[
 W_Q=w-U,\qquad W_E=Z-U .
\]
It is zero on the corresponding physical faces \(I,M\Sigma\), and outgoing outside a ball. On \(\Sigma\) the jumps are exactly
\[
 W_Q-W_E=f,\qquad
 \partial_n W_Q-\partial_n W_E=-Cf.                                   \tag{G5}
\]
These formulas use \(C\) complex linear and the same direction of differentiation on both sides. We only use the piecewise field in this calculation. It need not belong to global \(H^1\).

Let \(Y\) solve \(LY=h\) with zero physical Dirichlet trace on \(\partial A\), outgoing in \(G_A\), for smooth volume forcing supported inside \(G_A\cap B_R\). Green's identity on the pieces gives
\[
 \int_{G_A}W h=-\int_\Sigma(YCf+f\partial_n Y).                         \tag{G6}
\]
Indeed the two Green integrands are \(Y\partial_N W-W\partial_N Y\) for the respective outward domain normals. The sphere term vanishes since both fields are outgoing. Local \(H^2\) up to \(\partial A\) bounds the trace and normal derivative of \(Y\) on \(\Sigma\) by \(K\|h\|_2\), using restriction of the \(H^2\) estimate to \(Q\). Density and duality bound \(\|W\|_{L^2(G_A\cap B_R)}\) by \(K\|f\|_2\).

For a pointwise far-field version use the adjoint test \(Y=U_A(\cdot;-\omega,1)\) with incident factor \(e^{-i\omega\cdot x}\). This is a mathematical test in a known domain, with no extra observation. The outgoing part has zero sphere pairing. For the incident factor the limit of
\(\int_{\partial B_D}(Y\partial_rW-W\partial_rY)\)
equals \(-F_W(\omega)=F_A(\omega)-F_O(\omega)\). Indeed exterior Green representation of an outgoing field gives the coefficient
\(\int_{\partial B_D}(W\partial_r e^{-i\omega\cdot x}-e^{-i\omega\cdot x}\partial_r W)\)
when the outgoing fundamental solution is \(e^{i|x-y|}/(4\pi|x-y|)\). Thus
\[
 F_A(\omega)-F_O(\omega)=\int_\Sigma (YCf+f\partial_nY).
\]
The local \(H^2\) bounds of these tests are uniform in \(\omega\) by the bounded smooth incident lifts. Reflection doubles the resulting upper bound at most when estimating \(F_A-F_B\).

To recover the two phases separately, note that \(\Im v_j\) solves the same room equation, has zero trace on \(I\), and has Robin datum
\[
 \partial_n\Im v_j+C\Im t_j=-H\overline{t_j}.
\]
This follows by taking the imaginary part of the equation with real \(g_j\). The room inverse bounds \(\|\Im v_j\|_{H^1}\le K\|t_j\|_2\). Combining this with the volume estimate for \(w-U\) proves (G2).

We next justify the interface \(L^2\) estimate all the way to the edge. For \(h\in C_c^\infty(\Sigma)\) use the outgoing \(Y\) in \(G_A\) solving \(LY=h\,\delta_\Sigma\) with zero Dirichlet trace. Its value is continuous across the open face and
\(\partial_nY_Q-\partial_nY_E=h\).
We claim
\[
 \|Y\|_{L^2(\Sigma)}+\|\partial_nY_Q\|_{L^2(\Sigma)}\le K\|h\|_2,        \tag{G7}
\]
with \(K\) independent of the distance of the support to \(\Gamma\).

To prove (G7), put \(G(x,y)=e^{i|x-y|}/(4\pi|x-y|)\), and first take the free layer \(S h=\int_\Sigma G(x,y)h(y)\,dS_y\). The density extends by zero smoothly on \(\partial B\). The potential has the stated jumps. In detail, its distributional equation follows from the fundamental solution. Locally subtract a continuous piecewise smooth function with the same derivative jump, such as \(-h(y)t_+\) times a cutoff in signed distance \(t\) into the plus side \(E\). The difference has \(L^2_{\rm loc}\) forcing and is locally \(H^2\) by interior elliptic regularity. This proves the jumps and piecewise \(H^2\) traces for the smooth densities used here. The trace on \(\Sigma\) is bounded on \(L^2\) by the weak singularity \(|x-y|^{-1}\). The one-sided derivative is bounded too. At a small normal offset \(\tau\) from a point \(x\in\partial B\) the derivative kernel is bounded in local charts by
\[
 K\left(1+|x-y|^{-1}+
          \frac{|\tau|}{(|x-y|^2+\tau^2)^{3/2}}\right),
\]
since \(|n(x)\cdot(x-y)|\le K|x-y|^2\). Both surface integrals of this majorant, in either variable, are uniformly bounded in \(\tau\). Schur's inequality and the one-sided trace limit give the bound.

The transverse layer \(S h|_{\partial A}\) has \(H^1(\partial A)\) norm at most \(K\|h\|_2\). To check this use edge coordinates \((s,\theta)\) on \(\Sigma\), \(s>0\), and \((y,\varphi)\) on \(\partial A\), with \(y\) signed. In nearby charts transversality makes the squared distance comparable to \(s^2+y^2+(\theta-\varphi)^2\), with bounded area densities. The kernel and its first derivatives are bounded by \(K\) times the reciprocal of that expression. Integrating in the edge variable gives a multiple of \(1/(s+|y|)\). The weights \(s^{-1/2}\) and \(|y|^{-1/2}\) satisfy the two Schur inequalities by scaling the integral of \(t^{-1/2}/(1+t)\) on \((0,\infty)\). This argument works in both directions, and the remaining separated pieces have bounded kernels. In particular it controls even derivatives transverse to the target face.

Correct \(S h\) by an outgoing homogeneous Dirichlet solution in \(G_A\) with boundary value \(-S h|_{\partial A}\). This correction has \(H^1\) trace and \(L^2\) normal derivative on \(\partial A\) with the same bound by (G4). Its exterior representation consists of single and double layers on the closed smooth surface \(\partial A\). The single layer, its first derivatives, and the undifferentiated double layer obey exactly the transverse bounds just proved. For a first derivative of the double layer, write \(N(y)\) for either choice of unit normal on \(\partial A\), and sum in \(k\):
\[
 \partial_{x_i}(N_k\partial_{y_k}G)
 =-(N_k\partial_{y_i}-N_i\partial_{y_k})\partial_{y_k}G
     -N_i\Delta_yG.
\]
The bracketed vector field is tangent to the closed source surface. Integrate it by parts there onto the \(H^1\) density and include its bounded surface divergence. The remaining term has \(\Delta_yG=-G\) since the open target face is disjoint from \(\partial A\). This reduces every kernel to the transverse estimates. The correction therefore proves (G7) for the sum \(Y\).

Use the two Green identities again, now with zero volume forcing on each open piece. The interface term gives
\[
 0=-\int_\Sigma\left(YCf+f\partial_nY_Q+W_E h\right),
 \qquad W_E|_\Sigma=-f_A.
\]
This identity is valid also at the level of weak normal traces by density of tests vanishing on the other physical face and the variational Robin equation. In particular the test \(Y_Q\) vanishes on \(I\). No trace of a derivative concentrated on an edge is added to the prescribed weak data. Hence \(\|f_A\|_2\le K\|f\|_2\) by (G7) and density. Finally \(\|f\|_2\le(2/c)^{1/2}\sqrt{\Phi}\).

## G5. Reverse estimate for the physical trace

Let \(\widetilde{f_A}\) be \(f_A\) extended by zero to \(M\Sigma\). This is the trace of \(U-Z\) on \(\partial E\), belongs to \(H^1(\partial E)\) by smoothness of \(U\) and zero physical wall trace at the edge, and
\[
 d=\partial_n(U-Z)|_\Sigma=(T_+\widetilde{f_A})|_\Sigma .
\]
Take \(d_1=\Re d,d_2=\Im d\), \(f_{A,1}=\Re f_A,f_{A,2}=\Im f_A\). The problem for \(U_j-v_j\) has zero data on \(I\) and Robin data \(d_j+C f_{A,j}\) on \(\Sigma\). For arbitrary \(h\in L^2(\Sigma)\), let \(z\) solve the same homogeneous room equation with Robin datum \(h\) and zero trace on \(I\). Then
\[
 \int_\Sigma h(f_{A,j}-t_j)=\int_\Sigma (\gamma z)(d_j+C f_{A,j}).
\]
To estimate the \(d_j\) term, use the two combinations of
\(T_+\widetilde{f_A}\) and \(T_-\overline{\widetilde{f_A}}\)
giving the real and imaginary parts. Move each operator by bilinear symmetry to the zero extension of \(\gamma z\). Its \(H^1(\partial E)\) norm is at most \(K\|h\|_2\) by G2. Thus (G4) bounds the right hand side by \(K\|h\|_2\|f_A\|_2\). This proves \(\sum_j\|t_j\|_2\le K\|f_A\|_2\), and finishes (G1).

Consequently fixed bounded coercive choices of the auxiliary impedance on the same geometry give comparable \(\sqrt\Phi\) by comparison through \(\|f_A\|_2\). This does not justify adding slopes across different objectives without the constants.

## G6. Full spectral band and pressure estimates

Use the Dirichlet Laplacian on the bounded room, with its real orthonormal eigenbasis by compactness and self-adjointness of the shifted form inverse. The domain is \(H^2(Q)\cap H^1_0(Q)\) by G2. For arbitrary \(h\in L^2(Q)\) let \(Y\) be the Dirichlet inverse of \(L\) on the complement of the band, with forcing \((1-P_\delta)h\). Then
\[
 \|Y\|_{H^2(Q)}\le K\delta^{-1}\|h\|_2 .
\]
Indeed its \(L^2\) norm is at most \(\delta^{-1}\|h\|_2\) by expansion, its gradient is bounded using the energy identity, and the Dirichlet estimate applies. Green's identity gives
\[
 \int_Q v_j(1-P_\delta)h=-\int_\Sigma t_j\,\partial_nY .
\]
The \(L^2\) trace bound for this derivative proves \(\|(1-P_\delta)v_j\|_2\le K\delta^{-1}\sqrt\Phi\). Taking \(Y=P_\delta h\) instead, the same Green identity with left side \(\int_Q v_j LP_\delta h\) and \(\|P_\delta h\|_{H^2}\le K\|h\|_2\) gives \(\|LP_\delta v_j\|_2\le K\sqrt\Phi\).

For a real \(\Psi\in H^2(Q)\) vanishing on \(I\), subtract the Green identities for \(\Re v_j\) and \(e_j\):
\[
 \int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)
   =\int_\Sigma(\gamma\Psi)\Re(Ct_j)+\int_\Sigma(\Re t_j)\partial_n\Psi
      +\int_Q(\Re v_j-e_j)L\Psi+\int_Q\Psi L e_j .
\]
This proves the pressure bound and its complexified version. Using (G2) for the real parts gives the other claims of (G3).

Here are two lower bounds. Take any finite collection of real tests \(\Psi_a\) as above. Define \(G_{aj}=\int_\Sigma(\gamma\Psi_a)g_j\) and \(D_\delta e=(\int_\Sigma(\gamma\Psi_a)\partial_n e)_a\) for real \(e\) in the band. Denote by \(P_D\) the orthogonal projection onto the range of \(D_\delta\) in the finite test space. If \(K\) is the bound in (G3), then
\[
 \sqrt\Phi\ \ge\
 \frac{\delta\|(\mathrm{Id}-P_D)G\|_{\rm F}}
      {\sqrt{2}K(\sum_a\|\Psi_a\|_{H^2}^2)^{1/2}} .                      \tag{G8}
\]
Here \(\|\cdot\|_{\rm F}\) is Frobenius norm and at least one test is nonzero. If the band rank is at most one, the numerator norm is at least the smaller singular value of a two-column \(G\) of full rank. Such tests always exist. The smooth real functions supported inside \(\Sigma\) separate \(g_1,g_2\) by G3, and lift by normal extension and cutoff to smooth tests avoiding \(I\). This yields a positive lower bound whenever the band rank is too small. For a fixed room the same method detects failure of exact conormal membership even at arbitrary multiplicity by taking a narrow band containing only the eigenvalue 1, or no eigenvalue. Indeed smooth tests can be chosen injective on the finite real span of \(g_1,g_2\) and all conormals in that band. The numerical value of (G8) requires actual estimates of its operator constants and spectral projections.

A different lower bound uses a fixed subregion \(D\Subset Q\). Define the smallest singular value
\[
 \mu=\min_{a_1^2+a_2^2=1}\|a_1U_1+a_2U_2\|_{L^2(D)}>0
\]
for nonempty open \(D\), by continuation to infinity. Subtracting \(e_j\) from \(U_j\) in (G3) shows that, if \(\sqrt\Phi<\delta\mu/(2\sqrt 2 K)\), the two \(e_j\) span a plane with smallest singular value at least \(\mu/2\) in the room norm. Every unit vector of this plane has \(L\)-image of norm at most \(2\sqrt2 K\sqrt\Phi/\mu\). Hence at least two Dirichlet eigenvalues, counted with multiplicity, lie within this distance of 1. Otherwise a vector of the plane orthogonal to that smaller spectral subspace contradicts its norm bound by eigenfunction expansion. This uses both real phases of the *same* incident wave.

## G7. Consequences for a controlled family

All estimates hold locally uniformly over compact smooth families of nondegenerate one-room configurations. Here this means compact in common smooth ambient coordinate charts carrying all faces and seams and preserving the stated hypotheses, with parameters \(C\) continuous in pulled-back \(L^2\) operator norm and \(c\) uniformly positive. Indeed local ellipticity, chart bounds, partitions, trace estimates, the crossing kernel comparisons and the normal sign bounds in G2 and G4 are uniform on sufficiently small chart neighborhoods. After pullback by smooth ambient changes fixed outside a ball, the volume and surface coefficients of the variational forms vary in operator norm. The bounded inverses at each configuration stay bounded nearby by the Neumann series. The same proof applies to \(U\) and its local derivatives via smooth Dirichlet regularity and the prescribed incident lifts. A finite cover suffices. Thus one can also choose a uniform positive lower bound for \(\mu\) by local interior balls and continuity. Bounds need not persist if charts collapse or invertibility constants diverge. In particular the estimates do not infer compact geometry from small error.

Here is a direct test of a physical exterior logarithm. Fix \(O\) and a smooth edge arc with smoothly varying transverse coordinates \((a,u)\) vanishing at the edge and a longitudinal parameter \(\theta\). Work in a closed angular interval strictly inside \(E\), writing \((a,u)=d(\cos\varphi,\sin\varphi)\). Set \(d=r s,\ 1<s<2\). On the arc and interval assume the following actual expansion in \(L^2(ds\,d\varphi\,d\theta)\) as \(r\downarrow0\):
\[
 Z=\sum_{j=0}^{l} (rs)^j B_j(\varphi,\theta)
      +(rs)^l A(\varphi,\theta)\log(rs)+o(r^l),
 \qquad \|A\|_2>0,                                                     \tag{G9}
\]
with integer \(l\ge0\). One can use both fields multiplied by the same smooth positive weight instead. Assume a common bound for the transverse derivatives of \(U\) up to order \(l+1\) on the radial segments to the edge. This holds on the compact families specified above. Let \(\Pi\) project in \(L^2(1,2;ds)\) off all powers \(1,s,\dots,s^l\). Then
\[
 \|\Pi Z\|=r^l\|\Pi(s^l\log s)\|_2\|A\|_2+o(r^l),\qquad
 \|\Pi U\|\le K_l r^{l+1}.
\]
The first coefficient is positive by independence from the polynomial span. The second bound follows by one-sided Taylor expansion along each ray, whose interior lies entirely in \(E\). Hence for all sufficiently small \(r>0\) the volume norm of \(Z-U\) on the patch is at least
\(\tfrac12 c_0 r^{l+1}\|\Pi(s^l\log s)\|_2\|A\|_2\),
where \(c_0^2r^2\) bounds its physical volume density below in these variables. Equation (G2) yields
\[
 \Phi\ \ge\ \frac{c_0^2}{4K^2}\,r^{2l+2}
              \|\Pi(s^l\log s)\|_2^2\,\|A\|_2^2 .                        \tag{G10}
\]
One fixed small radius works for the controlled family. For an individual wall the same argument gives exclusion with a radius allowed to depend on it. This distinguishes the obstruction to exact matching from a uniform positive infimum. The assertion is conditional on an actual expansion of the specified exterior solution. No nonzero coefficient for a particular envelope follows from formal incompatibility tests on arbitrary leading data alone.

Finally, (G1) detects a nonzero reflected-wall reading at an interior point of \(\Sigma\). If \(|f_A(P)|\ge a>0\) and its tangential derivative is bounded by \(J\) on a surface disk of intrinsic radius \(r_0>0\) about \(P\), then
\[
 \sqrt{\Phi}\ge \frac{a}{2K^2}
       |\operatorname{disk}_{\Sigma}(P,\min(r_0,a/(2J)))|^{1/2}
\]
with the evident interpretation at \(J=0\) and with \(K\ge1\) enlarged as in (G1). This test requires the stipulated interface. It does not transfer a reading from another room or another material.


## B3. Odd cancellation for the true exterior Dirichlet map

For a smooth wall datum \(f\) on \(\partial A\), let \(\mathscr P_A f\) be the trace on \(\Sigma\) of the outgoing exterior Helmholtz solution with that Dirichlet value. This is a complex-linear map. We claim
\[
 \|\mathscr P_A f\|_2\le K\|f\|_{L^2(\partial A)},\qquad
 \|\mathscr P_A f\|_2=o(1)\|f\|_{L^2(\partial A)}
                                                                         \tag{B5}
\]
where the second estimate applies to data supported in \(s\le R\) on the two geodesic arms and satisfying \(f(Y_+)=-f(Y_-)\) at equal \((s,\theta)\). The small factor is uniform in all such functions, including rapidly oscillating ones, as \(R\to0\).

For the first estimate use the outgoing Dirichlet adjoint test \(L_0 Y=h\delta_\Sigma\), \(L_0=-\Delta-1\), with smooth \(h\) of compact support in the open face. The transverse Schur argument of G4 gives
\[
                       \|\partial_N Y\|_{L^2(\partial A)}\le K\|h\|_2 .
\]
Indeed the free single layer on \(\Sigma\) has this normal derivative bound and its Dirichlet trace on \(\partial A\) has \(H^1\) norm \(O(\|h\|_2)\). Both follow by integrating the crossing kernel bounded by \(K/(s^2+v^2+|\theta-\varphi|^2)\) first in the edge variable, then using the Schur weights \(s^{-1/2},v^{-1/2}\) on the two positive distances. The smooth exterior correction has the same derivative bound by the Dirichlet-to-Neumann estimate (G4). The bilinear Green identity against the outgoing solution with trace \(f\) and density of these \(h\)'s prove the first claim.

Use the free outgoing kernel \(G_0(X,Y)=e^{i|X-Y|}/(4\pi |X-Y|)\) and the double layer
\[
             \mathscr D f(X)=\int_{\partial A}
                            \partial_{N(Y)}G_0(X,Y)f(Y)\,dS_Y .
\]
Its exterior trace is \(\frac12 f+K_A f\), where \(K_A\) is the ordinary boundary integral with the weakly singular kernel. To check the sign, for the Laplace kernel \(1/(4\pi |X-Y|)\) its double layer of density one vanishes outside by the divergence theorem. The boundary integral at a point is \(-1/2\) by applying the same theorem inside with a small ball about the point removed, since the removed spherical cap has asymptotically half the sphere area. For smooth \(f\), subtract its value at the limiting point in the singular integral. The remaining density vanishes linearly there and one can pass to the normal trace by splitting off a small disk, using the local normal-offset bound of G4. The Helmholtz-minus-Laplace derivative kernel is bounded and contributes no jump. This proves the formula. The boundary kernel is bounded by \(K/|X-Y|\), since the normal displacement of a second wall point from the tangent plane is quadratic. Thus for data supported in the shrinking strip,
\[
                           \|K_A f\|_2=o(1)\|f\|_2.
\]
Indeed the part with \(|X-Y|\le\delta\) has operator norm \(O(\delta)\) by Schur's inequality. The remaining bounded kernel costs at most \(K_\delta\sqrt R\,\|f\|_2\) by the strip area. By uniqueness
\[
                   \mathscr P_A f=2(\mathscr D f)|_\Sigma
                                           -2\mathscr P_A(K_A f).
\]
For smooth inputs the double layer has the usual piecewise \(H^1\) regularity used here. One direct justification is to lift its value jump \(f\) by a smooth extension on one side constant to first order along wall normals and zero on the other side. Its normal derivative jump is zero. Subtracting the lift cancels the distributional double-layer source since \(L_0 G_0=\delta\) and the source of \(\mathscr D f\) acts by \(\int f\partial_N\) on a test. The remaining volume source is locally \(L^2\), giving local \(H^2\) by interior elliptic regularity. Hence the trace identity also defines the needed Dirichlet correction in the usual Sobolev setting.

It remains to compare the two cross kernels. Use \(X=X(s,\theta)\) and \(Y=Y_\pm(v,\varphi)\), with both \(s,v>0\). Write \(D^2=s^2+v^2+(\theta-\varphi)^2\) in nearby arclength charts. The unit tangent of \(\Sigma\) into the face, orthogonal to \(\Gamma\), is \(N\) at the edge, since this face goes into \(G_A\). The two \(Y\) tangents are opposite and orthogonal to it. Taylor expansion of the smooth embeddings gives
\[
 |X-Y|^2=D^2+O(D^3),\qquad N(Y)\cdot(X-Y)=s+O(D^2).
\]
The two area densities for \(Y_\pm\) are \(1+O(v)\). Thus the two kernels including those densities each equal
\[
                        \frac{s}{4\pi D^3}+O(D^{-1}).
\]
The leading term cancels for the odd data, with no replacement of a measured surface density by an assumed constant. The difference kernel is square integrable in the two surface variables since \(D^{-2}\) is integrable in \(s,v,\theta-\varphi\) near zero. Its Hilbert-Schmidt norm with the source restricted to \(v\le R\) tends to zero by absolute continuity, uniformly by the common geometric majorant. Separated chart pairs have smooth bounded kernels. This and the estimate for \(K_A\) prove (B5).



# The true field of the intersection material controls the moving-envelope objective

This author proof for CR VI concerns the one-room mirror geometry of G1. It supplies a quantitative test when the exposed arm is released. One can keep the buried arm fixed and recompute the entire pressure objective for different exposed arms. Up to bounded factors this amounts to evaluating one actual incident-plus-outgoing field on the new test face. The intersection material used for that field is an auxiliary Lipschitz obstacle, with a \(3\pi/2\) exterior angle. The proof handles the missing edge regularity for the operator estimate.

## K1. Result

Work at \(k=1\), with \(M(x,y,z)=(-x,y,z)\) and unit incident field \(p=e^{iz}\). Use exactly the assumptions, domains and signs of G1 in the two-sided trace proof. Put
\[
         D=A\cap B,\qquad G_D=\mathbb R^3\setminus\overline D .
\]
Its boundary is \(I\cup MI\cup\Gamma\). Indeed away from the seam the partition and the definition of the buried face give precisely these two open boundary pieces, and the crossing has one quadrant of intersection at the seam. Locally the closure of the open intersection is the intersection of the closures, by transversality there and by the smooth sides elsewhere. The exterior consists of \(E,Q,MQ,\Sigma,M\Sigma\), with the two open faces joining the respective adjacent open pieces. In particular it is connected. The boundary is Lipschitz, with exterior angle \(3\pi/2\). We use its genuine sound-soft total \(Y\), defined using the exact same incident plane and the Sommerfeld condition. It satisfies \(Y\circ M=Y\) by uniqueness. No smoothness condition on this auxiliary material beyond those stated is needed.

Write \(X=L^2(\Sigma;\mathbb C)\). For \(h\) smooth and compactly supported on the open face, solve the **outgoing, zero-incident** problem on \(G_A\) with value \(h\circ M\) on \(M\Sigma\) and zero value on \(I\). Define \(P h\) as its trace on \(\Sigma\). The map extends boundedly to \(X\), and
\[
       \|P\|_{\rm ess}\le 1/\sqrt 2,\qquad
       \mathrm{Id}-P:X\longrightarrow X
                     \text{ has a bounded inverse}.                    \tag{K1}
\]
The physical trace \(\chi_c=U_A|_\Sigma\) satisfies
\[
        \chi_c=(\mathrm{Id}-P)Y|_\Sigma,\qquad
        K^{-1}\|Y|_\Sigma\|_2\le\sqrt\Phi
                          \le K\|Y|_\Sigma\|_2 .                         \tag{K2}
\]
The objective uses the current envelope total \(Z\), its true conormal, and both room problems of G1, including all Dirichlet resonances. The constants are uniform on compact smooth families with fixed positive margins as in G7, using a continuous bounded coercive impedance prescription after surface pullback. In particular a fixed choice \(C=i\,\mathrm{Id}\) is available. If the buried arm and its mirror are unchanged then the auxiliary obstacle \(D\) and its total \(Y\) are unchanged. Both inequalities hold for every such exposed-arm change retaining the hypotheses. In contrast the envelope \(O\), the surface \(\Sigma\), the operator \(P\), and the actual pressure used in \(\Phi\) generally change.

## K2. The one-sided transfer at the seam

Use the smooth physical wall of \(A\), its outward material normal \(N\), and the solution map \(\mathscr P_A\) of B3 from arbitrary wall values to the interior test trace. We recall the ingredients of B3. For a smooth wall value \(f\), the outgoing solution with this value has trace on \(\Sigma\)
\[
       \mathscr P_A f=2\mathscr D f|_\Sigma-2\mathscr P_A K_A f,
 \qquad
       \mathscr D f(X)=
         \int_{\partial A}\partial_{N(Y')}\!
         \left(\frac{e^{i|X-Y'|}}{4\pi |X-Y'|}\right)f(Y')\,dS_{Y'} .
\]
Here \(K_A\) is the double layer boundary integral, with trace from \(G_A\) equal to \(\frac12\mathrm{Id}+K_A\). Its kernel is bounded by a constant times reciprocal distance on the smooth two-dimensional wall. Cutting it off at distance \(\delta\) discards an operator of norm \(O(\delta)\) by Schur's inequality and leaves a Hilbert-Schmidt operator. Thus \(K_A\) is compact. B3 proves \(\mathscr P_A\) bounded on \(L^2\) by the transverse Schur bounds and the smooth-wall Dirichlet estimate of G4. Equivalently, pairing against an outgoing solution with surface density \(h\delta_\Sigma\) and zero wall trace, its normal derivative on the wall is bounded by \(K\|h\|_2\) by the free layer and smooth Dirichlet correction. This yields precisely the bounded extension by duality. We use these results with \(f|_{M\Sigma}=h\circ M,\ f|_I=0\). The map \(h\mapsto f\) is an isometry.

Write \(X(s,\theta)\in\Sigma\) in intrinsic distance from the seam and seam arclength, and \(Y'(v,\varphi)=MX(v,\varphi)\). At each seam point the two unit inward face directions are orthogonal, with the one into \(\Sigma\) equal to \(N\) of \(A\). The edge direction is orthogonal to both. In particular close to the diagonal on the seam, with \(z\) the signed short arclength difference and \(r=(s^2+v^2+z^2)^{1/2}\),
\[
  |X-Y'|^2=r^2+O(r^3),\qquad N(Y')\cdot(X-Y')=s+O(r^2).
\]
The arclength interval can be taken periodic. After unitary conversion to \(ds\,d\theta\) and \(dv\,d\varphi\) the area factors differ from one by \(O(r)\). The kernel of \(2\mathscr D\) on this collar therefore differs from
\[
                        \frac{s}{2\pi(s^2+v^2+z^2)^{3/2}}               \tag{K3}
\]
by \(O(1/r)\). This error has square integrable kernel since \((s,v,z)\) have three dimensions. Outside any such common collar and small arclength difference the two surfaces are separated except where the cutoff is already one near the seam diagonal. The remaining kernels there are square integrable. We may use a fixed cutoff between zero and one on (K3), identically one near that diagonal. Consequently \(P=P_0+P_1\), with \(P_1\) compact and \(P_0\) this cutoff kernel in the unitary collar coordinates.

Integrating in \(z\) on the entire real line bounds the integral of the nonnegative kernel by \(s/(\pi(s^2+v^2))\). With Schur weights \(s^{-1/2},v^{-1/2}\) the two constants are
\[
     \frac1\pi\int_0^\infty\frac{t^{-1/2}}{1+t^2}\,dt
        =\frac1\pi\int_0^\infty\frac{t^{1/2}}{1+t^2}\,dt
        =\frac1{\sqrt2}.
\]
For example substitution \(t=u^2\) in the first integral reduces it to the integral of \(2/(1+u^4)\) on the positive half-line, evaluated by the two real quadratic factors of \(1+u^4\). The second follows by inversion. Hence \(\|P_0\|\le1/\sqrt2\). In particular \(\mathrm{Id}-P\) has Fredholm index zero by factoring out the invertible \(\mathrm{Id}-P_0\) and using the Fredholm alternative for a compact operator. It remains essential to prove injectivity for the \(L^2\) extension.

## K3. The potential of an \(L^2\) fixed point

Suppose \(Ph=h\). Approximate \(h\) in \(L^2\) by \(h_j\) smooth with compact support on the face, and let \(W_j\) be the outgoing solutions on \(G_A\) defining \(P h_j\). They converge in \(L^2\) on every bounded part of this exterior, including up to its wall. In fact
\[
 \|W_j\|_{L^2(G_A\cap B_R)}\le K_R\|h_j\|_2.
\]
For smooth compactly supported volume tests \(a\), this follows by the bilinear Green formula against the zero-Dirichlet outgoing solution of \(L V=a\) on \(G_A\), \(L=-\Delta-1\), since \(\|\partial_N V\|_{L^2(\partial A)}\le K_R\|a\|_2\) by the smooth-boundary \(H^2\) estimate. The outgoing sphere pairing cancels. Apply the bound to differences. Write \(W\) for the limit. Interior regularity gives smooth convergence on compact interior sets. The exterior of a large sphere is still outgoing by continuity of the exterior representation from the sphere and local smooth convergence there. On the open buried wall \(I\) the limit is smooth up to the boundary with zero value by local homogeneous Dirichlet estimates, since all \(W_j\) have zero trace there. On the open interior test face \(\Sigma\) the value of \(W\) is \(h\) almost everywhere by interior convergence and \(P h_j\to h\) in \(L^2\).

The following small tube bound will be needed. If \(T_r\) is the part of \(G_A\) within distance \(r\) of \(\Gamma\), then
\[
                      \|W\|_{L^2(T_r)}\le K r^{1/2}\|h\|_2 .            \tag{K4}
\]
Indeed take volume tests \(a\) supported there. They have dual norm at most \(K r\|a\|_2\) on the truncated exterior \(H^1\) space with zero wall trace. In wall normal coordinates integrate each zero-trace test function in the normal direction using its first derivative, since the tube lies within distance \(r\) of the physical wall. Thus \(\|V\|_{H^1}\le K r\|a\|_2\) by the truncated zero-boundary inverse, and locally \(\|V\|_{H^2}\le K\|a\|_2\) at the wall. The elementary multiplicative trace estimate
\[
  \|\nabla V\|_{L^2(\partial A)}^2
     \le K\|V\|_{H^1}\|V\|_{H^2}
\]
with the right side on a fixed collar follows by integrating the derivative of a cutoff times \(|\nabla V|^2\) along wall normals. This gives (K4) by the same pairing and passage to the limit.

On \(E\) the field \(W\) is symmetric. To see this without assuming an \(H^1\) trace solution for \(h\), use the difference \(W_j-W_j\circ M\) there. Its traces are \(P h_j-h_j\) on \(\Sigma\) and the reflected negative on \(M\Sigma\). These tend to zero in \(L^2\). Pair against the zero-Dirichlet outgoing solution in \(E\) with arbitrary smooth compact interior volume test as right side. Its wall normal derivative is \(L^2\) by the right-angle \(H^2\) estimate of G2. The boundary pairing tends to zero and the outgoing sphere term vanishes. Thus \(W=W\circ M\) in \(E\). Define \(\mathcal W\) on \(G_D=G_A\cup G_B\) using \(W\) on \(G_A\) and \(W\circ M\) on \(G_B\). These definitions agree on the open overlap \(E\), so this is an outgoing homogeneous solution there and throughout \(G_D\). It has zero trace and smoothness up to each of \(I,MI\) away from \(\Gamma\). It obeys (K4) on the whole edge tube of \(G_D\), up to a fixed factor, by reflection. At this point ordinary energy uniqueness on \(G_D\) would require justification because \(\mathcal W\) has only a bulk estimate near the edge.

## K4. Decay of energy tests in the reentrant exterior

Let \(V\) now be the energy solution on \(G_D\) with zero boundary trace and compact smooth interior right side \(a\), outgoing at infinity. It exists by the Lipschitz exterior inverse. For any fixed \(\beta\) with \(1/2<\beta<2/3\) and sufficiently small \(r\) depending on the support of \(a\), it satisfies
\[
 \|\nabla V\|_{L^2(\operatorname{dist}(\cdot,\Gamma)<r)}
   +r^{-1}\|V\|_{L^2(\operatorname{dist}(\cdot,\Gamma)<r)}
                              \le K_a r^\beta .                        \tag{K5}
\]
We give the energy argument. Use simultaneous coordinates for the two smooth crossing walls, with transverse axes their signed distances and last coordinate the arclength of the nearest point on \(\Gamma\). At the seam the differential is orthogonal. These coordinates are smooth in a sufficiently small tube by the inverse function theorem with compactness. The exterior is a fixed sector of angle \(3\pi/2\) times the periodic edge, because both material wall equations give exact signed coordinate planes. In transverse polar coordinates \((t,\varphi)\) write \(\nabla_0=(\partial_t,t^{-1}\partial_\varphi,\partial_\theta)\). With \(w\) the pullback of \(V\), the transformed integrated gradient form has matrix \(A_0=\mathrm{Id}+O(t)\) in this frame, and the volume density for the lower order term is \(b_0=1+O(t)\), with product measure \(d\mu=t\,dt\,d\varphi\,d\theta\). Write
\[
                 J(r)=\int_{t<r} |\nabla_0 w|^2\,d\mu .
\]
The angular Dirichlet Poincaré inequality gives \(\|w(r,\cdot)\|_2\le(3/2)\|\partial_\varphi w(r,\cdot)\|_2\) on almost every section, by the interval length and the first sine eigenfunction. It gives \(\int_{t<r}|w|^2\,d\mu\le (9/4)r^2 J(r)\).

For almost every small \(r\) the homogeneous equation on this tube yields
\[
 \int_{t<r} ( \overline{\nabla_0 w}\cdot A_0\nabla_0 w-b_0|w|^2 )\,d\mu
       =\Re\int_{t=r}\overline w\,(A_0\nabla_0 w)_t\,r\,d\varphi\,d\theta .
\]
Use a cutoff approximating the characteristic function of \(t<r\) times \(w\) as weak test and apply differentiation of the section integrals. There is no removal at the edge, since \(V\) is the energy solution. The left side is at least \((1-Kr)J(r)\). At the section, the leading product is bounded by
\[
     \frac32 r\,\|r^{-1}\partial_\varphi w\|_2
                      \|\partial_t w\|_2\le \frac34 r J'(r)
\]
with section norms taken in \(r\,d\varphi\,d\theta\). The coefficient error is bounded by \(K r^2 J'(r)\) by the same Poincaré inequality. Consequently \(r J'(r)\ge 2\beta J(r)\) for sufficiently small radii. Monotonicity of \(r^{-2\beta}J(r)\) gives \(J(r)\le K_a r^{2\beta}\). Together with the interior tube Poincaré estimate and equivalence to the physical distance this proves (K5).

## K5. Removing the edge, invertibility and the true trace

Choose \(\eta_r\) smooth, zero within distance \(r\) of \(\Gamma\), equal to one beyond \(2r\), with derivatives through order two bounded by \(K r^{-j}\) at order \(j\). A cutoff of the radial distance in the smooth normal tube has these properties. In the Green identity on \(G_D\) pair \(\mathcal W\) against \(\eta_r V\). Both have zero values on the two open boundary pieces where the test is active, and the sphere term cancels by outgoing radiation. The cutoff avoids the only edge. Thus for sufficiently small \(r\)
\[
    \left|\int_{G_D}\mathcal W a\right|
       \le K\|\mathcal W\|_{L^2(T_{2r}^D)}
          \left(r^{-1}\|\nabla V\|_{L^2(T_{2r}^D)}
                       +r^{-2}\|V\|_{L^2(T_{2r}^D)}\right)
       \le K_a\|h\|_2 r^{\beta-1/2}
\]
where \(T_{2r}^D\) is the full tube in \(G_D\). Here only the commutator of \(L\) with the cutoff occurs. The last exponent is positive. Hence \(\mathcal W=0\) by arbitrary tests and \(h=0\) by its trace on the open \(\Sigma\). This proves (K1).

Now \(Y-U_A\) on \(G_A\) is outgoing with zero incident term and value zero on \(I\). On \(M\Sigma\) its trace is \((Y|_\Sigma)\circ M\) by symmetry. This is valid in the energy trace sense on the whole wall since the restriction of \(Y\) to \(G_A\) is locally \(H^1\) up to that wall. The \(L^2\) extension of the solution-trace map agrees with the energy solution on this datum. Indeed approximate the entire wall datum in \(H^{1/2}(\partial A)\) by smooth wall values, use continuity of the energy inverse and of the \(H^1\) trace on the interior test face by restriction to \(Q\), and use the \(L^2\) continuity of the full wall map \(\mathscr P_A\). The approximating wall values need not be supported on a single arm. We obtain \((Y-U_A)|_\Sigma=P(Y|_\Sigma)\), proving the identity in (K2). The two bounds follow from (K1) and (G1), using the actual \(Z,g,C\) of the configuration under test.

## K6. Uniformity on moving compact families

Here are details ensuring uniform invertibility in (K1). Use a convergent sequence of the smooth geometries with the stated margins. Identify the faces and walls by smooth maps with unitary area weights. Near the seam use geodesic face distances and a common edge coordinate \(\theta\) from a fixed reference. If its arclength density for the current geometry is \(c(\theta)\), the transformed leading kernel in (K3) becomes
\[
      \frac{c(\theta)s}
          {2\pi(s^2+v^2+c(\theta)^2 z^2)^{3/2}} .
\]
Indeed the two square-root area weights multiply to \(c(\theta)+O(r)\), and the arclength difference equals \(c(\theta)z+O(z^2)\). These identifications can be continued to the remaining faces by a smooth chart change in the ordinary collar. For example near a limiting geometry, a \(C^\infty\)-small discrepancy of two collar maps is interpolated to zero on a fixed intermediate collar using the exponential chart of the limiting face, with small \(C^1\) error and hence preserving invertibility. The wall identification uses the same signed geodesic distances on its two halves. In these coordinates the error kernel in K2 is uniformly \(O(1/r)\) and converges in Hilbert-Schmidt norm by dominated convergence. The leading kernels converge in operator norm since their difference is bounded by a constant times the sup difference of the arclength densities times (K3), with a uniform positive lower bound for the densities. The separated portions also converge in Hilbert-Schmidt norm.

The compact operators \(K_A\) in K2 converge in norm by the uniform \(O(\delta)\) estimate and convergence of the kernels off the diagonal. The maps \(\mathscr P_A\) are uniformly bounded by the transverse argument of B3. They converge strongly on smooth wall tests by continuity of the pulled-back smooth exterior solutions in \(H^1\) using the truncated form, followed by the trace on the transported room. Equivalently use smooth ambient identifications carrying the walls and test faces for this argument. Any change between convergent coordinate identifications acts strongly continuously on \(L^2\) by approximation with smooth functions. Thus the convergence holds on all fixed wall tests by uniform boundedness. Composition on the right by a fixed compact operator upgrades strong to norm convergence, by finite-rank approximation. This proves norm convergence of the compact correction \(\mathscr P_A K_A\) after the isometric extension from the positive arm. Altogether \(P\) converges in norm to the operator of the limit. The bounded inverse of \(\mathrm{Id}-P\) at that limit persists by the Neumann series. Subsequence compactness and G7 give the asserted uniform version of (K2).

## K7. Scope of the test

Holding the buried arm fixed, any vanishing limit of the actual pressure error on a controlled family forces the full exposed test face of the limit to lie in the two-phase zero set of **one** actual \(Y\). An open patch on which the modulus of \(Y\) has a positive lower bound over the swept patch gives a uniform obstruction whenever the swept areas are bounded below and the constants in (K2) are controlled. These statements apply to movements of the envelope and use its recomputed pressure in the objective. The upper bound in (K2) also certifies strict improvement if the new value norm relative to the old is below the reciprocal product of the comparison constants. It does not imply monotonic decrease from an arbitrary reduction of that norm. The auxiliary domain \(D\) has a reentrant corner and has only been used as an auxiliary scattering problem. No proposed change may replace either of the two required smooth physical materials by \(D\).


# A necessary condition on the buried arm alone, with infinite rank in every open patch

Author proof for CR VI. In the one-room mirror geometry one can let the envelope move without any prior restriction on the new exposed shape. The true field of the intersection material has a reentrant-edge coefficient which that release cannot change. At any buried arm, the coefficients have arbitrarily many independent real differentials under changes supported in an arbitrary prescribed open patch of the buried face. This yields an open dense exclusion of buried arms even against **all** smooth exposed continuations in the model. On a controlled family a nonzero coefficient also bounds the actual pressure objective from below. The exceptional buried arms remain candidates, with further conditions unproved.

## F1. Precise setup and assertions

Use the one-room mirror geometry of G1 in the two-sided trace proof, with true incident \(e^{iz}\), model frequency one and \(B=MA\), \(M(x,y,z)=(-x,y,z)\). Use \(D=A\cap B\), its exterior \(G_D\) and its actual Dirichlet total \(Y\) of K1 in the intersection proof. In particular \(\partial D=I\cup MI\cup\Gamma\), \(G_D=G_A\cup G_B\) is connected and has angle \(\alpha=3\pi/2\) at the smooth closed seam. The only condition on the exposed continuation of \(I\) is that the resulting materials retain the stated geometry, including their true smooth joining and all the physical conditions. The assignment of the two buried sides is fixed. Thus \(I,MI,\Gamma\) determine \(D\). For example this follows from the separation by the prescribed two faces and their interior sides, since every component of their complement meets one of those faces locally and the unbounded component is exterior.

Take local signed distances to the smooth extensions of the two crossing walls, together with the arclength \(\theta\) of the nearest point on \(\Gamma\). The distance pair has polar coordinates \((r,\varphi)\) oriented so the exterior occupies \(0<\varphi<\alpha\), the two open buried faces lying at its endpoints. These coordinates are smooth and orthonormal to first order at \(r=0\) in Cartesian transverse variables. They exist in one uniform tube by the orthogonal crossing and compactness. Take mirror-related extensions, so \(M\) sends \(\varphi\) to \(\alpha-\varphi\) and leaves \(r,\theta\) fixed. Angles \(\pi/2\) and \(\pi\) represent the two exposed faces when using the actual smooth physical walls as the extensions. Put
\[
             \nu=\pi/\alpha=2/3,\qquad t=-\log r .
\]
For any smooth complex test \(\psi(\theta)\), define \(a_\psi(Y)\) by the asymptotic formula
\[
      \int_\Gamma \psi(\theta)Y(t,\varphi,\theta)\,d\theta
           =a_\psi(Y)e^{-\nu t}\sin(\nu\varphi)
                   + e^{-\gamma t} R_\psi(t,\varphi),\qquad
      R_\psi\in H^1((T,\infty)\times(0,\alpha)),                        \tag{F1}
\]
where \(\nu<\gamma<1\) is arbitrary and \(T\) is fixed sufficiently large. The product is bilinear. The measure \(d\theta\) is arclength on \(\Gamma\). The angle brackets below, where used, likewise do not conjugate either factor.

The following statements hold.

* Formula (F1) exists, the coefficient is unique and independent of the smooth extensions, and its value is continuous under smooth geometry changes in the usual compact charts with smoothly transported tests. It depends on the true incident field and the buried geometry alone.
* Any equality of the two full complex far fields forces \(a_\psi(Y)=0\) for every \(\psi\). No priors on the exposed continuation are needed for this necessity. A nonzero coefficient excludes **every** such continuation. On compact smooth families with the margins of (K2), the true \(\sqrt\Phi\) has a quantitative lower bound in terms of this coefficient and the constants in the estimates below.
* Fix **any** nonempty open patch \(J\) relatively compact in \(I\). Under real outward material displacements \(h\in C_c^\infty(J;\mathbb R)\) and their reflections on \(MI\), and any \(N\) complex-linearly independent smooth edge functions \(\psi_1,\ldots,\psi_N\), the differential of \(h\mapsto (a_{\psi_j}(Y))_{j=1}^N\) has image spanning \(\mathbb C^N\) over \(\mathbb C\). In particular it has real rank at least \(N\). This is a first derivative of the true incident-plus-scattered solution. No added waves are present.
* The set of buried arms with some \(a_\psi(Y)\ne0\) is open and dense locally in the smooth geometry class, even if variations for density are confined to \(J\) and its mirror, with the seam and its full neighborhood unchanged. At every point where all coefficients vanish, for each \(N\) the exceptional set is locally contained in a real-analytic submanifold of real codimension \(N\) in a Banach chart of patch displacements specified below. Conversely the selected \(N\) independent real scalar conditions can be restored locally by genuine nonlinear patch controls. No simultaneous restoration of infinitely many coefficients is asserted.

## F2. A projected expansion without a full corner calculus

Let \(U\) be any local energy solution on the tube with zero trace on the two buried faces and \(L U=0\), \(L=-\Delta-1\). This includes \(Y\). In the frame \(\nabla_0=(\partial_r,r^{-1}\partial_\varphi,\partial_\theta)\) the pulled gradient form has coefficient \(A_0=\mathrm{Id}+O(r)\), and the mass form has coefficient \(b_0=1+O(r)\), with measure \(r\,dr\,d\varphi\,d\theta\). This follows by smooth change of the Cartesian variables with orthogonal differential on the edge. In the logarithmic cylinder write
\[
         D_0U=(-\partial_t U,\partial_\varphi U,r\partial_\theta U).
\]
Thus the weak equation has gradient form \(\int D_0 U\cdot A_0 D_0 v\) and mass form \(\int r^2 b_0 Uv\) in \(dt\,d\varphi\,d\theta\). In these measures \(D_0 U\) lies in \(L^2\), and so does \(U\) by Poincaré in the angle with zero endpoints. All such norms are bounded by the physical local \(H^1\) norm up to uniform chart constants.

Take \(v(t,\varphi,\theta)=w(t,\varphi)\psi(\theta)\) with compact \(t\) support in the cylinder and zero angular trace. For \(F(t,\varphi)=\int_\Gamma U\psi\,d\theta\) this yields
\[
 \int \nabla F\cdot\nabla w
    =\int (G\cdot\nabla w+H w),\qquad \nabla=(\partial_t,\partial_\varphi).
\]
Indeed the two main transverse terms come from \(\mathrm{Id}\) in \(A_0\). Every remaining coefficient of \(w_t,w_\varphi\) contains \(O(r) D_0U\), and the terms multiplying \(w\) use either \(r\psi'\) with \(A_0D_0U\) or \(r^2 b_0 U\psi\). Consequently
\[
         \|e^{\gamma t}G\|_2+\|e^{\gamma t}H\|_2
                    \le K_\psi\|U\|_{H^1(\text{physical tube})}
                                    \quad(\gamma\le1,\ t\text{ large}). \tag{F2}
\]
Use a fixed smooth cutoff in \(t\), zero near the finite lower endpoint and one above a larger fixed \(T\). Extend the cutoff times \(F\) by zero to the full cylinder \(\mathbb R\times(0,\alpha)\). Its equation has the same weak form with adjusted \(G,H\) satisfying (F2), since the commutators contain only \(F,\nabla F,G\) on a fixed bounded strip. Denote this extended solution by \(F_0\). It belongs to \(H^1\) and has zero angular trace.

Solve the same equation with the requirement \(e^{\gamma t}F_\gamma\in H^1\) on the full cylinder, \(\nu<\gamma<1\), zero angular trace. After conjugation by \(e^{\gamma t}\) the operator has Fourier and angular sine multipliers
\[
                   (\xi+i\gamma)^2+(j\nu)^2,\qquad j=1,2,\ldots .
\]
None vanishes on the real \(\xi\) line, since a zero would require \(\xi=0\) and \(\gamma=j\nu\). Their moduli are bounded below by a positive constant times \(1+\xi^2+j^2\), by the real part at high frequencies and compactness for the remaining frequencies. The conjugated right side is bounded in the dual of the angular-zero \(H^1\) space by (F2), using differentiation of the weight. Fourier inversion and the sine basis therefore give the claimed solution and norm bound, by the \(1+\xi^2+(j\nu)^2\) energy weights and reciprocal dual weights.

The difference \(F_0-F_\gamma\) solves the homogeneous equation on the whole cylinder. Each sine coefficient is \(A_j e^{-j\nu t}+B_j e^{j\nu t}\) by the ordinary differential equation. At \(+\infty\) both solutions are square integrable, forcing \(B_j=0\). At \(-\infty\) the difference times \(e^{\gamma t}\) is square integrable, forcing \(A_j=0\) for \(j\nu\ge\gamma\). Thus only the first decaying term remains. Completeness gives (F1), with \(R_\psi=e^{\gamma t}F_\gamma\) for \(t>T\). Reading the coefficient on a fixed unit strip also gives
\[
          |a_\psi(U)|+\|R_\psi\|_{H^1}
                    \le K_\psi\|U\|_{H^1(\text{physical tube})}.        \tag{F3}
\]
Uniqueness follows from \(\gamma>\nu\). It shows independence of the cutoff and of \(\gamma\) in the indicated range. This argument defines a bounded linear coefficient on the local solution space.

For extension independence keep the same edge parameter and assignment of faces. Two such distance coordinates have identical transverse linear parts and differ by \(O(r^2)\) in the Cartesian distance pair. In \((t,\varphi,\theta)\) the transition has \(\theta\) unchanged, with the other two coordinates differing by \(O(e^{-t})\) and the same bound for their first derivatives relative to the identity. It preserves the angular endpoints. On a strip \(T'<t<T'+1\), the \(L^2\) difference of the two pullbacks of \(U\) is bounded by \(K e^{-T'}\|U\|_{H^1(\text{physical tube})}\). Indeed use the line segment between the coordinate maps, whose intermediate Jacobians are bounded above and below for large \(T'\), then integrate the transverse cylinder derivatives of \(U\). The strip remains in a slightly enlarged strip and the angular interval throughout. This argument for Sobolev functions follows by smooth approximation on the enlarged strip. Since \(1>\gamma>\nu\), the first coefficient on the unit strips cannot change.

Under smooth geometry convergence identify the seam parameters transporting the tests, including their arclength densities. The edge coordinate maps give converging metric coefficients on fixed tubes, with the same \(O(r)\) bounds in current arclength. The actual \(Y\)'s converge after pullback in \(H^1\) on the truncated exteriors. This follows by change of variables in the bounded variational problem with the exact outgoing sphere form, identity changes near the sphere, and continuity of inversion. In particular the right sides of (F3) stay bounded and the projected functions converge on each fixed unit strip. One can read \(a_\psi\) from the scalar product with \(e^{-\nu t}\sin(\nu\varphi)\) on that strip divided by its squared norm, with error bounded by \(K e^{-(\gamma-\nu)T'}\) on the strip starting at \(T'\). First taking large \(T'\) and then passing to geometry limits proves the claimed continuity. This proof also works if only buried data vary in smooth charts with the angle and seam conditions, without choosing exposed continuations from a compact family.

## F3. Connection to the physical zero and the full Robin energy

At equality of the far fields \(U_A\) and \(U_A\circ M=U_B\) coincide on \(E\). They glue as actual solutions on \(G_A\cup G_B=G_D\) with zero Dirichlet value on the open buried faces. They are smooth up to their respective true walls and vanish at the seam points. In particular this glued function is locally \(H^1\) through the exterior tube, with bounded gradients on the two covering domains, satisfies the equation in the open exterior and has zero trace almost everywhere on its Lipschitz boundary. It has exactly the required incident and scattered parts at infinity. By exterior uniqueness it equals \(Y\). Hence \(Y=O(r)\) all the way through the reentrant exterior at the seam. This forces \(a_\psi(Y)=0\) by (F1). It uses only the one-room partition, with no identification through a hidden common component.

For a quantitative test use the actual wall extensions in the coordinates of F1. Let \(\varphi_*\) be either \(\pi/2\) or \(\pi\) giving \(\Sigma\), so \(\sin(\nu\varphi_*)=\sqrt3/2\). On the log strip \(u<t<u+1\) the line trace of \(R_\psi\) at \(\varphi_*\) is bounded in \(L^2(dt)\) by \(K_\psi\|Y\|_{H^1}\), by one-dimensional trace in angle and (F3). The area density on that part of \(\Sigma\) is comparable to \(e^{-u}dt\,d\theta\). By Cauchy-Schwarz in \(\theta\), the trace identity (F1) and (K2) therefore imply
\[
 \sqrt\Phi\ \ge\ c_\psi e^{-u/2}
      \left(c_* |a_\psi(Y)|e^{-\nu u}
                    -K_\psi\|Y\|_{H^1} e^{-\gamma u}\right)_+,
 \qquad c_*=\frac{\sqrt3}{2}\left(\int_0^1 e^{-2\nu t}\,dt\right)^{1/2}. \tag{F4}
\]
Here \(\psi\ne0\) and \(x_+=\max(x,0)\), with norms of \(Y\) local to a fixed edge tube. The constants and a sufficiently large lower bound for \(u\) are uniform in a compact smooth family as in K6, for a fixed transported test. Formula (F4) uses the true recomputed envelope pressure, area and current Robin solutions at each state by (K2). Choosing \(u\) large enough that the second term in parentheses is at most half the first gives a strictly positive bound whenever the coefficient is nonzero. A uniform coefficient margin gives a uniform bound on the specified family. In the absence of compact priors, only the individual exclusion above is claimed.

## F4. The singular test and a boundary formula

Let \(N\) denote the outward material unit normal of \(D\) on its open faces. The letter \(N\) used also for a positive integer in rank counts will be clear from context. Fix a cutoff \(\zeta(t)\) zero near the finite end of the tube and equal to one for large \(t\). Define
\[
       W_0=\zeta(t)e^{\nu t}\sin(\nu\varphi)\psi(\theta),
\]
extended by zero elsewhere. It lies in \(L^2\) since \(\nu<1\), and if \(\psi\ne0\) it does not lie in \(H^1\) near the seam by its transverse gradients. We construct \(W_\psi=W_0+W_1\), with \(W_1\) of local finite energy up to the boundary, zero Dirichlet value and outgoing at infinity, so that \(L W_\psi=0\) in the open exterior.

For this, \(LW_0\) initially tested on smooth compact interior functions has a bounded extension to the test energy space with zero wall trace on a large truncated exterior. In the weak gradient form subtract the transverse flat terms. Their action away from the cutoff transition is zero by the two-variable harmonic equation, with only bounded-strip terms left after integration by parts. The remaining coefficient error multiplies \(D_0 W_0\) by \(O(r)\), and \(r e^{\nu t}\) is square integrable in the cylinder. The flat longitudinal term uses \(r\partial_\theta W_0\) which has the same bound. The mass term has its \(r^2\) factor. These are all bounded functionals by angular Poincaré and the gradient estimate in F2. This defines the extension using local cutoffs at the finite tube end and density of interior tests at the Dirichlet wall. Solve \(L W_1=-L W_0\) with the zero wall and actual outgoing sphere form by the Lipschitz exterior inverse. Thus \(W_\psi\) is homogeneous in the open exterior, smooth up to each open face away from \(\Gamma\), and zero there, by ordinary boundary regularity off the edge. The construction is complex linear in \(\psi\) and \(W_\psi\circ M=W_\psi\), since reflection preserves the singular part, the equation and the inverse.

Let \(V\) be the energy solution outgoing with smooth Dirichlet value \(f\) supported on the open buried faces away from \(\Gamma\), zero incident and no volume source. Then
\[
                     \pi a_\psi(V)=
                 \int_{\partial D} f\,\partial_N W_\psi\,dS .          \tag{F5}
\]
To check the sign and constant, take a cutoff \(\eta(t-u)\) equal to one for \(t\le u\), zero for \(t\ge u+1\), extended as one off the tube. The divergence of \(V\nabla W_\psi-W_\psi\nabla V\) vanishes. Integrating against this cutoff, with cancellation of the outgoing sphere pairing, gives
\[
    -\int_{\partial D} f\,\partial_N W_\psi\,dS
       =\int_{G_D}\nabla\eta\cdot
                         (V\nabla W_\psi-W_\psi\nabla V).
\]
The negative sign comes from the fluid-outward boundary normal. The right hand side is over the moving strip only. The part with \(W_1\) tends to zero by Cauchy-Schwarz, since there \(V,W_1,D_0 V,D_0 W_1\) have vanishing \(L^2\) tails in the cylinder, using zero angular traces. For \(W_0\), replacing \(A_0\) by the identity incurs \(O(e^{-(1-\nu)u})\) times a bounded energy norm. In the flat part let \(F=\int_\Gamma V\psi\,d\theta\). The integral becomes
\[
     \int_{u}^{u+1}\!\int_0^\alpha
        \eta'(t-u)e^{\nu t}\sin(\nu\varphi)
                       (\nu F-\partial_t F)\,d\varphi\,dt .
\]
Insert (F1). The remainder tends to zero by the \(H^1\) bound and \(\gamma>\nu\). The leading term equals \(-2\nu(\alpha/2)a_\psi(V)=-\pi a_\psi(V)\) since \(\int\eta'=-1\). This proves (F5) with no use of an energy norm for the singular part.

## F5. Infinite rank in any buried patch and the local restoration statement

Move \(I\) in its material outward normal by a smooth real scalar \(h\) compactly supported on \(J\), and move \(MI\) by reflection. For a local Banach chart take \(C^m\) displacements on a fixed smaller compact patch with nonempty interior in \(J\), extended by zero as \(C^m\) functions on the wall, \(m\ge3\). Equivalently take the closed subspace of \(C^m\) on the wall with that support. We may choose the smaller patch before the rank argument. Extend the displacements linearly with a fixed smooth taper in a normal tube on each side and use the mirror on the other side. Choose the two tubes disjoint, separated from the seam, mirror plane and exposed faces. Small \(C^1\) norm gives a diffeomorphism equal to the identity near the edge and at infinity, preserving the partition, the joining of the full physical walls, the positive chamber and the connectivity properties. Restrict to smooth displacements whenever claiming legal CB geometries. The Banach chart also allows the finite-regularity perturbations as intermediate parameters of the implicit function theorem.

On the fixed truncated exterior the pulled weak coefficients are real analytic in this displacement, by the Jacobian, matrix inverse and determinant formulas, with a fixed incident functional at the outer sphere. The bounded inverse at the starting state persists with analytic dependence by the operator Neumann series. Near the seam the map is the identity, so (F3) makes each \(a_\psi(Y)\) a continuous linear observation on the fixed local solution space, and hence a real-analytic function of the displacement. More explicitly the Taylor series for the pulled field converges in the local \(H^1\) norm, each coefficient solving the homogeneous equation with zero side values in the unchanged tube. Termwise application of (F3) is legitimate.

For a smooth direction \(h\), the Eulerian derivative \(\dot Y\) is the outgoing zero-incident solution with value \(-h\partial_N Y\) on \(J\), its mirror on \(MJ\), and zero elsewhere. Indeed subtract the extension vector dotted with \(\nabla Y\) from the pulled derivative. The extension vanishes near every nonsmooth boundary point and is supported where \(Y\) is smooth up to the open wall. Differentiating the interior equation on compact subsets and the zero boundary value gives the asserted equation and trace. The exterior beyond the extension sees the derivative of the scattered part only. In the unchanged tube the Eulerian and pulled derivatives coincide. By (F5) and symmetry,
\[
         d a_\psi[h]=-\frac2\pi\int_J
                       h\,\partial_N Y\,\partial_N W_\psi\,dS .         \tag{F6}
\]
This uses the pure incident \(Y\) in the coefficient of the derivative and outgoing tests only for the bilinear pairing.

If a complex linear combination with coefficients \(c_j\) annihilates all the derivatives in (F6), put \(\psi=\sum c_j\psi_j\). Testing against all real smooth speeds on the smaller open patch implies \(\partial_N Y\,\partial_N W_\psi=0\) pointwise there. On some nonempty subpatch \(\partial_N Y\ne0\). Otherwise zero Dirichlet and Neumann data would force \(Y\) zero by extension by zero across the smooth patch and interior continuation, contradicting its incident plane at infinity. Thus \(W_\psi\) has zero Cauchy data on that subpatch. The same extension and continuation imply \(W_\psi=0\) in the connected exterior, which is impossible for \(\psi\ne0\) since its singular part is then outside \(H^1\) while \(W_1\) has finite local energy. Consequently \(\psi=0\) and all \(c_j=0\). This proves the complex span assertion without presuming the \(2N\) real components have full rank.

Write \(a=(a_{\psi_j})_{j=1}^N\). Choose real smooth speeds \(h_1,\ldots,h_N\) so the complex matrix \(B_0\) with columns \(d a[h_l]\) is invertible, using the proved span. The real observation
\[
                         b(h)=\Re\!\left(B_0^{-1} a(h)\right)
\]
has identity differential in these \(N\) directions at zero. If all coefficients vanish initially, \(b(0)=0\). Split the displacement space into their real span and the closed kernel of \(db(0)\). The analytic implicit function theorem gives the local codimension \(N\) zero manifold of \(b\). In particular each sufficiently small displacement in the kernel has a unique small correction in the chosen span restoring \(b=0\), with coefficients of quadratic order in the kernel displacement. Smooth input gives a smooth corrected wall because all correcting speeds are smooth and there are finitely many of them. The exceptional set lies in this manifold. At a point where all coefficients vanish a small nonzero move along a selected speed makes at least one coefficient nonzero by the derivative. At any point where a coefficient is already nonzero its nonvanishing persists by continuity. This proves the claimed open density, also in the smooth topology since a scalar multiple of any fixed smooth speed tends to zero in every smooth seminorm.

## F6. Interpretation for a moving strategy

A true terminal equality must meet these infinitely many necessary buried-arm conditions, independently of how far the positive arm is allowed to travel. Restoring any specified finite list of independent real observations in F5 does not restore the entire coefficient function, and vanishing of that function alone has not been shown sufficient for a second smooth zero wall. In particular the open dense exclusion is compatible with exceptional smooth paths. Formula (F4) places the obstruction in the actual recomputed pressure objective. Neither a dense family of failed paths nor the finite-dimensional restoration controls decide the full three-dimensional conjecture.


# Detecting the true \(2/3\) coefficient for entire classes of buried arms

Author proof for CR VI. Use F1–F3 of the reentrant-edge calculation. The model incident is \(e^{iz}\) and the mirror reverses \(x\). All conclusions concern the smooth physical materials in the one-room model, even though the detection uses the actual exterior solution of their Lipschitz intersection \(D\). Neither physical material is assumed rotational or analytic.

## JI1. Results

1. Fix any admissible buried-arm geometry, hence \(D\). Allow arbitrary positive dilations of the buried geometry and arbitrary admissible exposed continuations after dilation. At all but a discrete set of scales there is no matching continuation. The exceptional set has no accumulation at zero and is finite in every bounded interval of scales. This makes no assertion of the existence of even one exceptional matching scale.
2. Suppose \(D\) is invariant under rotations about the \(x\)-axis and has a circular seam of positive radius in the plane \(x=0\). At **every** scale there is no matching exposed continuation. In fact all sufficiently large positive angular orders of the genuine incident field give a nonzero \(2/3\) coefficient after projection. The negative conclusion persists on an open neighborhood of each such buried geometry in the smooth geometry class, including nonrotational perturbations. No compactness prior on the exposed continuations is needed.
3. For the radial family in Section IV of CR with \(f\) replaced by \(\epsilon f\), fix any \(b>0\), including the suggested Bessel scale. Except at a discrete subset of real \(\epsilon\) the corresponding buried arm admits no matching exposed continuation. This includes every sufficiently small \(|\epsilon|\), with the threshold depending on \(b\). On a bounded \(\epsilon\)-interval only finitely many values are left undetermined by this test. We do not infer the status of a specified nonzero parameter from genericity.

The first assertion changes the geometric size at the original frequency. A frequency variable is used below to analyze the rescaled fixed domain. The angular projections in the second assertion use only the given pure incident plane.

## JI2. Positivity and the first coefficient

Take the \(3\pi/2\) exterior coordinates of F1 and \(\nu=2/3\). Let \(U\) be a real positive solution near the closed seam, of local finite energy and zero trace on both buried sides, satisfying
\[
                     -\Delta U + c(X)U=0
\]
in the exterior tube, with bounded nonnegative \(c\). The expansion (F1) for an angularly averaged field uses only the bounded zeroth order term in the local calculation F2, so applies unchanged to this equation, with the appropriate mass factor. Then the coefficient with the constant test \(1\) is strictly positive.

To prove this, take \(\nu<\beta<\gamma<1\). Inside the angular interval \((0,\alpha)\) choose a concentric smaller interval \((a,a+L)\) of length \(\pi/\beta<L<\alpha=3\pi/2\). Define
\[
       F(v)=\frac1{\beta^2}
              \left(1-\frac{\cos(\beta(v-L/2))}{\cos(\beta L/2)}\right),
                        \qquad 0\le v\le L.
\]
Since \(\pi<\beta L<2\pi\), this function vanishes at its endpoints, is positive inside and satisfies \(F''+\beta^2 F=1\). Put \(w=r^\beta F(\varphi-a)\) in this smaller sector. In physical coordinates
\[
              \Delta w=r^{\beta-2}+O(r^{\beta-1})
\]
uniformly in the entire angular interval, including its endpoints. Indeed the flat transverse Laplacian gives the displayed leading term. The transverse Cartesian second derivatives cost \(O(r^{\beta-2})\), multiplied by \(O(r)\) in the change from the flat principal part. The bounded first-derivative coefficients cost \(O(r^{\beta-1})\). The function is independent of \(\theta\). Hence \((-\Delta+c)w\le0\) for small \(r\), and \(w\) is in the local energy space since \(\beta>0\).

On the outer section of this smaller tube, \(U\) has a positive minimum by interior positivity and compactness, so \(U\ge c_0 w\) there for some \(c_0>0\). On the two new angular sides \(U\ge0=w\). The comparison holds throughout by testing the difference with the negative part of \(U-c_0 w\). The smaller sector tube is Lipschitz and the edge has zero surface measure, so that negative part has zero boundary trace. The inequality initially on compact interior tests extends to the zero-trace space by density, or by the weak form with the nonpositive locally integrable source \(O(r^{\beta-2})\) and angular Poincaré. This gives a positive lower bound \(c_1 e^{-\beta t}\) for the constant projection on any closed angular subinterval in the smaller open sector. By (F1) on consecutive unit strips its first coefficient cannot vanish since \(\beta<\gamma\), and cannot be negative since \(U\) is positive.

## JI3. Analytic dependence on scale

Let \(Y_k\) solve the true exterior Dirichlet problem on the fixed \(D\) at frequency \(k>0\) with incident \(e^{ikz}\). At \(k=0\) take the harmonic potential with zero wall value tending to one at infinity. The map \(k\mapsto Y_k\) in the local energy space up to the wall is analytic about each real \(k\ge0\). We recall a verification also covering the zero endpoint.

Truncate at a sphere of radius \(R\) containing \(\overline D\) strictly inside. The outgoing Dirichlet-to-Neumann eigenvalue on degree \(\ell\) is \(k(h_\ell^{(1)})'(kR)/h_\ell^{(1)}(kR)\). To see the analytic behavior, the outgoing radial solution up to a nonzero constant factor is
\[
 h_\ell^{(1)}(z)=\mathrm{const}_\ell\,
      z^{-\ell-1}e^{iz}P_\ell(z),\qquad
 P_\ell(z)=\sum_{j=0}^\ell
       \frac{(-2iz)^j}{j!}
         \prod_{s=0}^{j-1}\frac{\ell-s}{2\ell-s}.
\]
The empty product is one. This formula follows by substitution into \(h''+2h'/z+(1-\ell(\ell+1)/z^2)h=0\), with a terminating polynomial and a nonzero outgoing coefficient at infinity. For real positive \(z\) the radial solution cannot vanish since the Wronskian of it and its conjugate, multiplied by \(z^2\), is constant and nonzero by the outgoing asymptotics. Also \(P_\ell(0)=1\). Since each factor is at most \(1/2\), these polynomials converge locally uniformly to \(e^{-iz}\) by termwise convergence and the exponential series. Their derivatives converge as well. On some complex neighborhood of any fixed real \(k\ge0\) all \(P_\ell(kR)\) are uniformly bounded away from zero, using also the finitely many initial orders. The eigenvalues
\[
       -(\ell+1)/R+ik+k P_\ell'(kR)/P_\ell(kR)
\]
thus define an analytic operator \(H^{1/2}\to H^{-1/2}\) there, by the uniform bounds after division by \(1+\ell\) and Cauchy estimates. At zero this is exactly the decaying harmonic exterior map.

The truncated volume and boundary forms are now analytic, including the incident functional \(\partial_r p_k-\Lambda_k p_k\) for \(p_k=e^{ikz}\) with the outer sphere map \(\Lambda_k\). At \(k=0\) the left form has gradient energy plus the positive sphere term with weights \((\ell+1)/R\), coercive by Poincaré with a boundary term. For \(k>0\) the usual Lipschitz exterior inverse applies. Analytic inversion by the Neumann series at each point proves the assertion. The constant projection \(a_1(Y_k)\) is likewise analytic. In F2 use mass coefficient \(k^2 b_0\) and the fixed coordinate map. The projected right sides are analytic in the indicated weighted norms by (F2), the cylinder inverse is fixed, and the leading coefficient is read by a fixed linear observation on a unit strip.

The harmonic potential is strictly positive in the connected exterior by the maximum principle and its limit one. For example take a large sphere where its value is positive and use its negative part as test in the truncated domain, followed by the strong interior principle. Consequently \(a_1(Y_0)>0\) by JI2. The analytic function \(a_1(Y_k)\) can have only isolated real zeros, finitely many on each compact interval including zero. Scaling space by \(k\) takes this solution at frequency \(k>0\) to the unit-frequency solution on \(kD\), with incident \(e^{iz}\) and the same outgoing convention. Under dilation the first coefficient is multiplied by \(k^{1-\nu}\), from arclength and \(r\) scaling. Its vanishing is unchanged. This proves the first assertion by F3.

## JI4. High angular orders of the one physical plane for a rotational intersection

Suppose now \(D\) is rotational as in JI1. Write \(z+iy=\rho e^{i\vartheta}\). At unit frequency the plane \(e^{iz}=e^{i\rho\cos\vartheta}\) has coefficient \(i^m J_m(\rho)\) at \(e^{im\vartheta}\) for \(m\ge0\), by expanding the two exponentials in \(e^{\pm i\vartheta}\). Let
\[
          u_m(x,\rho)=\frac{i^{-m}}{2\pi}\int_0^{2\pi}
                    Y(x,\rho,\vartheta)e^{-im\vartheta}\,d\vartheta,
      \qquad
          V_m=e^{im\vartheta}\big(u_m-J_m(\rho)\big).
\]
Rotations commute with the true exterior Dirichlet problem on \(D\). Thus \(V_m\) is the outgoing scattered projection with boundary value \(-e^{im\vartheta}J_m(\rho)\), and \(u_m e^{im\vartheta}\) has zero boundary value. These identities are projections of the prescribed physical solution, with all other modes still present.

We claim that on a sufficiently large fixed sphere \(|X|=R\), for all sufficiently large positive \(m\),
\[
            \Re u_m(x,\rho)>0\qquad(\rho>0).                          \tag{JI1}
\]
A uniform angular bound is needed even arbitrarily close to the two poles. Choose \(R_0>1\) enclosing \(\overline D\) in a smaller concentric ball and leaving room for smooth radial cutoffs. The Bessel series
\[
          J_m(\rho)=\frac{(\rho/2)^m}{m!}
               \sum_{j\ge0}\frac{(-\rho^2/4)^j m!}{j!(m+j)!}
\]
shows that \(J_m e^{im\vartheta}\) has \(H^1\) norm at most \(K L_0^m/m!\) on the ball of radius \(R_0\), for fixed \(K,L_0\). The leading product is \((z+iy)^m/(2^m m!)\), the remaining series and its first Cartesian derivatives are uniformly bounded there, and a polynomial factor in \(m\) is absorbed by increasing \(L_0\). The fixed truncated exterior inverse, using this smooth incident lift on the wall, gives the same bound for \(V_m\) in \(H^1\) on the exterior portion of that ball.

Take a smooth radial function \(\zeta\) vanishing on a smaller ball containing \(\overline D\), equal to one before reaching \(R_0\), with transition inside the ball of radius \(R_0\). Extend \(\zeta V_m\) by zero. Its free outgoing source
\[
              f_m=(-\Delta-1)(\zeta V_m)
                       =-2\nabla\zeta\cdot\nabla V_m-(\Delta\zeta)V_m
\]
is supported there and has \(L^1\) norm at most \(K L_0^m/m!\). It has pure order \(m\). By the outgoing free representation \(V_m(X)\) on large spheres is the integral of \(e^{i|X-X'|}/(4\pi |X-X'|)\) against this source. This follows by convolution and uniqueness of a homogeneous entire outgoing solution. The cutoff is only a device for estimating the existing physical projection.

On \(|X|=R\) put \(\lambda=\rho/R\), \(c=x/R\). For a source point \(X'\) write the primed cylindrical variables analogously. The squared distance is
\[
     R^2-2R c x'+|X'|^2
                 -2R\rho'\lambda\cos(\vartheta-\vartheta').
\]
For \(R\ge16R_0\) the kernel as a function of \(w=\lambda\cos(\vartheta-\vartheta')\) is holomorphic for \(|w|\le R/(8R_0)\) with bound \(K_R\) independent of the real \(c\in[-1,1]\) and source point. Indeed the squared distance there lies in a disk about \(R^2\) of radius less than \(R^2/2\), permitting the physical square root branch. Cauchy's coefficient estimate bounds the degree \(j\) coefficient by \(K_R(8R_0/R)^j\). Powers \(\cos^j(\vartheta-\vartheta')\) for \(j<m\) vanish on integration against the order \(m\) source. The remaining geometric sum gives
\[
              |V_m(X)|\le K_R \frac{L_0^m}{m!}
                            \left(\frac{8R_0}{R}\right)^m\lambda^m .
\]
On this fixed sphere the above Bessel series has sum after the leading factor within \(e^{R^2/(4(m+1))}-1\) of one. Thus for large \(m\),
\[
            J_m(\rho)\ge\frac12\,\frac{(R\lambda/2)^m}{m!}.
\]
Choose \(R\) large with \(16 R_0 L_0/R^2<1\), then \(m\) large for this \(R\). The ratio of the scattered bound to the last positive bound tends to zero uniformly for \(\lambda>0\), proving (JI1).

## JI5. Interior positivity and the fractional coefficient

Take \(m>R\) satisfying (JI1). Write \(v=\Re u_m\), regarded as a real rotationally invariant function. In the bounded exterior portion \(\Omega=G_D\cap B_R\), off the axis,
\[
                        -\Delta v+(m^2/\rho^2-1)v=0 .                  \tag{JI2}
\]
It has zero trace on the buried wall and nonnegative trace on the sphere. It is nonnegative throughout this bounded exterior portion. Here are details for the axis. The energy of \(u_m e^{im\vartheta}\) implies \(v\in H^1\) off the axis with \(\nabla v\) and \(v/\rho\) square integrable there. The same bounds hold for the negative part \(v_-\), absolutely continuous under truncation in the Sobolev sense. Cut off \(v_-\) at \(\rho<\delta\) by a smooth radial factor vanishing there and equal to one for \(\rho>2\delta\), with derivative bounded by \(K/\delta\). The cutoff converges in gradient and potential norms since the derivative error is bounded by \(K\|v/\rho\|_{L^2(\rho<2\delta)}\to0\). Its wall and sphere traces vanish. Testing (JI2) with the cutoff negative part and passing to the limit gives zero integral of
\[
                     |\nabla v_-|^2+(m^2/\rho^2-1)|v_-|^2 .
\]
The positive potential forces \(v_-=0\).

The domain \(\Omega\) is connected since \(D\) lies strictly inside a smaller ball and \(G_D\) is connected. Any path excursion beyond the sphere may be replaced by one in the surrounding obstacle-free annulus. Removing the axis preserves path connectedness, as polygonal paths in the open set can be perturbed to avoid a line in dimension three. The strong maximum principle in balls away from the axis and (JI1) give \(v>0\) throughout \(\Omega\) off the axis.

Near the seam \(\rho=b>0\), (JI2) has a bounded positive potential for this fixed \(m\), so JI2's barrier applies to \(v\). Its constant seam test gives a strictly positive coefficient. Choose the distance coordinates of F1 from rotational mirror-related continuations of the buried curves. They can be chosen locally by smooth extension of the meridian across the seam and rotation. The variables \(r,\varphi\) then depend only on \(x,\rho\), and the seam arclength is \(\theta=b\vartheta\) modulo one full turn. The constant projection of \(v\) in (F1) is exactly the real part of the projection of \(Y\) with test \(\psi(\theta)=i^{-m} e^{-im\theta/b}\). Uniqueness of the coefficient gives
\[
                        \Re a_\psi(Y)>0 .
\]
By F2 the use of these rotational coordinates does not constrain any physical exposed continuation. The argument applies at every size of the rotational intersection, choosing \(R,m\) after the size is fixed. F3 gives the all-scale exclusion and continuity gives its stated stability under small smooth perturbations of the buried geometry. This argument uses neither rotation of the whole physical obstacle nor extension of the physical wall across an unproved analytic neighborhood.

## JI6. A nonrotational one-parameter test on the proposed radial geometry

Let \(v=\omega_x\), \(f(\omega)=(\omega_y+2\omega_z+\omega_y\omega_z)/10\). Take the physical radial graph
\[
 R_\epsilon(\omega)=b\exp\left[
       \frac{P_5(v)}{1+(2v)^6}+\frac{v^7}{2}+\epsilon v^6 f(\omega)\right],
\quad
 P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
                  \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5 .
\]
The material is the open radial interior, including the origin. This is a positive analytic graph on the sphere for each finite \(b>0,\epsilon\in\mathbb R\). The star-shaped material, its full boundary and its exterior are connected, and the wall is embedded and one-sided. The last term is mirror-even. For \(v>0\) the log radius difference with the mirror equals
\[
     \frac{2(v+11v^3/6+(b^2/15+1189/120)v^5)}{1+(2v)^6}+v^7>0 .
\]
The common seam is exactly \(x=0,\rho=b\). There \(R=b\) and \(\partial_v R=b\), independent of angle, so the two meridian tangents in \((x,\rho)\) are proportional to \((1,1)\) and \((1,-1)\), giving the required right angle. On each ray in \(x<0\) the interval between the smaller physical graph and the larger mirror graph forms the chamber, connected over the open hemisphere, with strictly positive volume. The common exterior is the exterior of the maximum radius, connected, and the intersection is the minimum radius. This verifies the one-room partition and the smooth joining of the actual physical wall. The common seam derivatives through order five are those of the proposed logarithmic polynomial regardless of \(\epsilon\). No spectral claim for this material is needed.

At \(\epsilon=0\) the intersection is rotational, so JI5 gives a fixed smooth seam test with \(a_\psi(Y_0)\ne0\), where the subscript here labels \(\epsilon\), not frequency. In this example the coefficient of that test depends real analytically on \(\epsilon\) through the entire real line. We give details because mere continuity would only prove an unspecified neighborhood of zero.

Near any fixed parameter the radial map scaling by \(\exp(\Delta\epsilon\,v^6 f(\omega))\) takes the old pair of faces to the new ones, hence takes the intersection to the new intersection. Cut it off smoothly in radius near the origin and outside a fixed large ball, keeping the displayed map on a neighborhood of both full walls. For instance use a fixed radial cutoff in the exponent, which gives a diffeomorphism for small parameter change by the \(C^1\) bound. It commutes with reflection, fixes the seam and has identity differential along the seam. In particular this ambient identification depends analytically on the parameter in every fixed smooth norm. The true total pulled back to the original truncated \(G_D\) depends analytically in the energy norm by the same form-inversion proof as F5, with no approximation in the scatterer. Use the original edge coordinates in this fixed chart. Since the differential of the radial identification on the seam is the identity, the new cylinder coefficients in F2 still have the form \(A_0=\mathrm{Id}+O(r)\), \(b_0=1+O(r)\), now analytic in the parameter even in the norms of \((A_0-\mathrm{Id})/r,(b_0-1)/r\). Indeed their values at the edge are fixed and the smooth Cartesian derivatives depend analytically in bounded norms. The weighted data in (F2) are therefore analytic, as are the solution of the fixed cylinder inversion and the leading projection. The resulting leading coefficient equals the one in current signed-distance coordinates. As in F2, the transverse logarithmic and angular differences are \(O(r)\) with first derivatives of the same order. If the nearest-point seam coordinate changes, the shift along the seam is \(O(r^2)\) with bounded scaled first derivatives because the ambient map fixes the seam with identity differential there. Its contribution to the strip comparison is bounded by \(K e^{-t}\|r\partial_\theta U\|_2\) on enlarged strips by the same interpolation of maps. This preserves the leading term.

The selected coefficient is thus an analytic function of the parameter, nonzero at zero. Its real zeros are discrete and finite in any bounded interval. This proves JI1's third assertion, testing **all** legal exposed continuations of each nonexceptional buried arm. For small nonzero \(\epsilon\) the buried graph itself is nonrotational about the \(x\)-axis, since \(f\) varies with azimuth at fixed \(v\in(-1,0)\). At fixed nonexceptional parameters the result remains an exclusion under sufficiently small smooth buried perturbations by F1, independent of any exposed variation. It does not locate the possible isolated zeros or infer nonvanishing at \(\epsilon=1\) from the parameter argument.


# How small pressure error controls the intersection coefficient

This author calculation uses the one-room geometry and notation of G1, K1 and F1. For each fixed smooth seam test \(\psi\) the actual first reentrant coefficient satisfies the estimate
\[
          |a_\psi(Y)|\le K_{\psi,\delta}\tau^{1-\delta},
       \qquad \tau=\sqrt\Phi\le1,\quad 0<\delta<1 .                    \tag{AI1}
\]
All constants are uniform on compact smooth families as in G7, K6 with transported tests. This improves the error power obtained just by optimizing (F4). The proof uses the actual physical field on the two sides of a cut. No control on the continuation of any approximate room solution is assumed.

## AI1. Physical jumps on a single cut

Write \(U=U_A\), \(\widehat U=U\circ M\), \(\chi_c=U|_\Sigma\). In \(G_D\), \(D=A\cap B\), use \(U\) on \(G_A=E\cup Q\cup\Sigma\), and \(\widehat U\) on \(MQ\). This is a piecewise solution with a possible jump only across \(S=M\Sigma\), from \(MQ\) to \(E\). Denote it by \(U_*\), and let \(n\) point from \(MQ\) to \(E\) there. Its jumps on this cut, in the indicated order, are
\[
          J_0=\widehat U-U=\chi_c\circ M,\qquad
          J_1=\partial_n(\widehat U-U).
\]
The values and normal derivatives on both sides are smooth up to the edge, since each field is the true solution exterior to its own smooth wall. In particular \(J_0\) vanishes at the edge. The difference \(\widehat U-U\) is outgoing in \(E\) with values \(J_0\) on \(S\) and \(-\chi_c\) on \(\Sigma\). These form an \(H^1(\partial E)\) function by their common zero edge values. By the right-angle Dirichlet-to-Neumann bound (G4),
\[
                   \|J_1\|_{L^2(S)}\le K\|\chi_c\|_{H^1(\Sigma)}.
\]
This uses the two **actual** fields and the common exterior problem with no incident difference.

By (G1) and smooth physical regularity \(\|\chi_c\|_2\le K\tau\) and all its fixed \(C^m\) norms are uniformly bounded, as are those of \(J_1\) on its own closed face. On smooth two-dimensional charts, including half charts, interpolation gives for every fixed \(m\) and every \(\delta>0\)
\[
                 \|J_0\|_{C^m(S)}+\|J_1\|_{C^m(S)}
                            \le K_{m,\delta}\tau^{1-\delta} .           \tag{AI2}
\]
For example, for a function with bounded \(C^q\) norm and \(L^2\) norm \(\eta\le1\), estimate its derivative of order \(m<q\) using the Taylor polynomial on an inward chart box of scale \(a\). Finite-dimensional norm equivalence for the scaled polynomial gives \(K_q(a^{q-m}+a^{-m-1}\eta)\), including at a one-sided boundary. Taking \(a=\eta^{1/(q+1)}\) and large \(q\) proves the bound with an arbitrarily small exponent loss. Apply it first to \(\chi_c\) and then to \(J_1\), distributing the loss twice. The same conclusion at zero error follows by continuity.

## AI2. Pairing the jumps with the outgoing singular test

Use \(W_\psi=W_0+W_1\) of F4, with \(W_0=\zeta(t)r^{-\nu}\sin(\nu\varphi)\psi(\theta)\), \(\nu=2/3\), and \(W_1\) of local finite energy and zero wall trace in \(G_D\). The pieces of \(V=Y-U_*\) have zero boundary values on the two buried faces and are outgoing outside a ball. Across the cut their jumps are \(-J_0,-J_1\). Bilinear Green pairing gives
\[
                \pi a_\psi(Y)=
             \int_S\big(J_0\partial_n W_\psi-W_\psi J_1\big)\,dS .      \tag{AI3}
\]
Here the integrals at the edge can be taken as cutoff limits. To check the identity use the cutoff \(\eta(t-u)\) and divergence calculation of F4 on both pieces. The outward boundary sum from the cut is \(\int_S\eta(-J_0\partial_n W_\psi+W_\psi J_1)\), with opposite face normals and no term at infinity. The volume term against \(\nabla\eta\) for \(Y\) alone tends to \(-\pi a_\psi(Y)\) as in (F5), whose moving-strip calculation uses only the near-edge equation. Each piece of \(U_*\) is \(O(r)\) and has bounded gradients near the edge, by zero physical trace there. Its contribution against \(W_0\) on that strip is \(O(e^{-(1-\nu)u})\) in the cylinder form, and the one against \(W_1\) tends to zero by local energy and angular Poincaré for \(W_1\). This proves (AI3) with the indicated cutoff.

For \(W_0\) both integrals are absolutely bounded by \(K_\psi(\|J_0\|_{C^1}+\|J_1\|_\infty)\) since \(W_0=O(r^{-\nu})\), \(\partial_n W_0=O(r^{-1-\nu})\) and \(J_0=O(r\|J_0\|_{C^1})\). The trace of \(W_1\) on \(S\) is bounded in \(L^2\) by restriction to \(MQ\) and the local energy norm. For its derivative term one may use the harmonicity of \(W_\psi\) at positive distance from the edge and an explicit interior bound. Cover the dyadic part \(a<r<2a\) of \(S\) near the edge by coordinate balls of radius \(c a\), with doubled balls in \(G_D\), uniformly bounded overlap and \(r\asymp a\) on the larger balls. The area of the strip is \(O(a)\). In the interior of this tube,
\[
                  |L W_0|\le K_\psi r^{-1-\nu}.
\]
Indeed the flat transverse leading term is harmonic and the coefficient and curvature corrections cost at most one derivative order less than the flat second derivatives. Ordinary scaled interior \(H^2\) estimates for \(L W_1=-L W_0\) and the scaled trace inequality give
\[
 \|\partial_n W_1\|_{L^2(S\cap\{a<r<2a\})}
   \le K\left(a^{-1/2}\|\nabla W_1\|_{L^2(T_a)}
        +a^{-3/2}\|W_1\|_{L^2(T_a)}
        +a^{1/2}\|L W_0\|_{L^2(T_a)}\right),
\]
where \(T_a\) is an enlarged comparable annulus inside the exterior. One may enlarge to the full angular sector in the first two terms and apply angular Poincaré to bound the second by a constant times the enlarged first term. The last term is \(O_\psi(a^{1/2-\nu})\), using the \(O(a^2)\) volume of the tube annulus. Hence the left side is \(O_\psi(a^{-1/2})\) for \(a\le1\), with constants also using the local energy bound of \(W_1\). Pairing against \(J_0\) gives \(O_\psi(a\|J_0\|_{C^1})\) on each annulus by its area and seam vanishing. The dyadic sum is finite. Away from the edge the test face lies a positive distance inside the exterior, with ordinary smooth estimates.

The local \(H^1\) norms of the corrections \(W_1\) are uniform on the indicated families, since the singular residuals in F4 have the uniform test-space bounds proved there and the Lipschitz exterior energy inverses stay bounded by pulled-back continuity. All chart, cutoff and overlap estimates have the same uniformity. Thus (AI3) and (AI2) prove (AI1). In particular every nonzero selected coefficient yields a power lower bound on the actual pressure error under these priors. This is a one-way estimate and does not control the physical trace by finitely many projections.


Use AGENTS.md to verify the above proof for the statement.