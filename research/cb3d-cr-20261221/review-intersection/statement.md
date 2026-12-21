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
