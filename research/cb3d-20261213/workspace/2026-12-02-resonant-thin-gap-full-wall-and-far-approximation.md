# Exponentially close whole-wall and far-field data at a plane-driven cavity resonance

## Statement

Given \(k>0,\ d\in S^2\), let \(p(x)=e^{ikd\cdot x}\). There are strictly nested pairs \(\bar C_n\subset D_n\) of bounded connected sound-soft materials, with connected compact smooth one-sided walls and connected own exteriors, all contained in one fixed ball. There are constants \(a,b,c>0\), a sequence \(\epsilon_n\downarrow0\), a fixed bounded open set \(O\), and a compact \(K\Subset O\) meeting every \(\bar D_n\), for which
\[
\begin{split}
  c\epsilon_n^2 &\le |D_n\cap O|\le c^{-1}\epsilon_n^2,\\
  \|U_{C_n}\|_{L^2((D_n\setminus\bar C_n)\cap O)}
      &\ge e^{a/\epsilon_n},\\
  \sup_{\partial D_n}|U_{C_n}| &\le e^{-b/\epsilon_n},\\
  0<\|F_{C_n}-F_{D_n}\|_{L^2(S^2)},\qquad
  \|F_{C_n}-F_{D_n}\|_{C^j(S^2)}
      &\le A_j e^{-b/\epsilon_n}\qquad(j=0,1,\ldots),\\
  \#\{z\in\operatorname{Res}(C_n): |z-k|<e^{-c/\epsilon_n}\}
      &\ge2 .
\end{split}                                                        \tag{1}
\]
Here \(U_E,F_E\) are the true total field and its scattered FF4 column for the *same* fixed \(p\), and poles are counted with multiplicity. By passage to a subsequence a fixed open ball of positive radius lies in every \(D_n\setminus\bar C_n\). The region where the pressure estimate is tested is a fluid pipe of the inner obstacle lying inside a thin solid stem of the outer obstacle.

The construction couples the full-wall and full-column approximations to exponential excitation by the original illumination, in a fixed housing with two genuine poles. The estimate for the complex pressure guarantees one large real quadrature. Exact equality of the complete distant data in the original problem remains open.

## Proof

**The resonators and the frequencies.** Use the two identical rooms, joined bulbs and straight parallel pipes of [the hard resonator construction](./2026-12-02-two-hard-resonators-local-plane-amplification.md). We give the estimates needed beyond the peak excitation proved there. Work first in the auxiliary coordinates of that construction, in which the rooms and outer envelope bulbs have fixed size. Each room \(H\) opens near \(z=0\) into a straight circular fluid pipe of radius \(\epsilon\) through an annular hard sleeve of outer radius \(2\epsilon\). The lateral walls are exactly straight through \(0<z<L\). Past \(z=L\) the open rim can be smoothly rounded inwards within \(|x'|\le 2\epsilon\). The bulbs are joined at their sealed backs with a fixed smooth handle, away from both pipe axes. Outside the thin sleeves their material lies below \(z=L/200\). These conditions are compatible by increasing \(L\) relative to the fixed bulbs. Call the resulting genuine connected hard material \(C_\epsilon\). Let
\[
       P_i=\{|x'_i|<\epsilon,\ .01L<z<.02L\},\qquad i=1,2 ,
\]
in coordinates centred on the two axes. Denote the first eigenfrequency of one comparison room with its pipe sealed at \(L\) by \(\tau_\epsilon\). It tends to \(\tau_0=\sqrt{\lambda_1(H)}>0\). The next sealed eigenvalue stays a fixed distance above \(\tau_0^2\). Indeed any bounded-energy sequence on the sealed domains is strongly \(L^2\)-precompact after zero extension to a fixed ball. Its weak \(H^1\) limit vanishes outside \(\bar H\) and lies in \(H^1_0(H)\). Compact tests inside \(H\) give recovery, so the first two eigenvalues converge by min-max.

The compact quasimodes, local mass estimate and the Stone identity in the linked proof give \(s_\epsilon\to\tau_0,\ \omega_\epsilon\in S^2\) and \(b_*>0\) such that the true plane solution for \(C_\epsilon\) obeys
\[
       \|U_{C_\epsilon}(\cdot;\omega_\epsilon,s_\epsilon)\|_{L^2(P_1)}
                         \ge e^{b_*/\epsilon}.                        \tag{2}
\]
There are also two disjoint normalized true-exterior quasimodes, supported in their respective rooms and pipes, at energy \(\tau_\epsilon^2\) with \(L^2\) residual at most \(e^{-B/\epsilon}\) for some \(B>0\). These assertions apply to the same joined physical object.

At \(s_-=\tau_0/2\) the true fields are bounded on a fixed enclosing ball uniformly in \(\omega\) and small \(\epsilon\). More generally there is such a bound on every compact subinterval of \((0,\tau_0)\). Here is the compactness argument. The Dirichlet spaces of the true exteriors, truncated at a fixed surrounding sphere with unrestricted outer trace, converge in the Mosco sense to the direct sum for the exterior of the two joined *filled* bulbs and the two copies of \(H^1_0(H)\). The limiting core material away from the two entrance points and two shrinking stems is fixed up to smooth convergence. Weak \(H^1\) limits of zero extensions vanish throughout the interior of the permanent material. Each room and the outer fluid have smooth limiting walls and are separated by the positive-thickness shell except possibly at a mouth point. The approximation can also be seen directly by taking compact smooth tests in the rooms, away from the mouth, and exterior tests cut off near the two finite axial segments. The segments and points have zero Newtonian capacity in three dimensions. Ordinary local density at the smooth limiting walls, with unrestricted outer trace, supplies recovery. To see the uniform estimate, normalize a putatively divergent sequence in the \(H^1\) norm of the enclosing ball. Its normalized incident boundary loads at the enclosing sphere vanish. Compactness and recovery give a homogeneous radiating solution on the limiting exterior, and homogeneous Dirichlet solutions in the two rooms. Rellich uniqueness and the strict room spectral gap rule out every nonzero component. Compact \(L^2\) convergence, compactness of the trace into \(L^2\) at the enclosing sphere, and the coercive form obtained using \(-\Delta+1\) with outer DtN at \(i\) then force the normalized \(H^1\) norms to tend to zero. In this last step the difference of the physical and imaginary-frequency DtN maps has order at most zero on the fixed sphere, uniformly on the frequency band; this follows equally from the spherical multipliers.

For the fixed direction \(\omega_\epsilon\) selected in (2), vary \(s\) on the interval from \(s_-\) to \(s_\epsilon\). Real-frequency outgoing uniqueness and Fredholm continuity for each fixed smooth obstacle imply continuity of
\[
       M_\epsilon(s)=
       \left(\sum_{i=1}^2
          \|U_{C_\epsilon}(\cdot;\omega_\epsilon,s)\|_{L^2(P_i)}^2
       \right)^{1/2}.
\]
For any fixed \(0<a_0<b_*\) there is \(\hat s_\epsilon\) on this interval with
\[
                M_\epsilon(\hat s_\epsilon)=e^{a_0/\epsilon}.         \tag{3}
\]
The compact subinterval bound just proved shows \(\hat s_\epsilon\to\tau_0\). We shall choose \(a_0\) using explicit separations of unforced pipe intervals below. In what follows \(U\) denotes this true plane solution at \(\hat s_\epsilon,\omega_\epsilon\).

**Two auxiliary blind pipes.** For \(q=.005L\) or \(q=.42L\) let \(E_\epsilon(q)\) be the joined hard obstacle after filling both rooms, entrances and pipe lumina up to the flat caps at \(z=q\). The exterior includes each blind lumen for \(z>q\) and its open distal mouth. The only new boundary of the obstacle away from the old wall consists of the two cap disks. The solid is Lipschitz at the rims, which suffices here. For either \(q\) the zero-extended truncated exterior Dirichlet spaces converge to that of the two joined filled bulbs. The weak limit vanishes throughout the filled bulbs. For recovery exterior test functions can be cut off about the two polar segments, since all changing material away from the filled bulbs is confined to shrinking tubes about those segments. There is no surviving bounded fluid room. The same normalized argument gives a uniform enclosing-ball \(H^1\) bound for the outgoing and incoming resolvents on compactly supported \(L^2\) volume loads, and for true incident plane fields, on a fixed positive compact band about \(\tau_0\). For angularly differentiated incident planes of any fixed order \(j\) the bound is \(C_j\), since the incident functions and their necessary traces on the fixed enclosing sphere are bounded there. All propagation exponents below can be taken independent of \(j\).

In a blind pipe where a tested solution \(v\) is homogeneous for \(q<z<z_1\), its \(L^2\)-normalized transverse Dirichlet coefficients satisfy
\[
      v_j(z)=v_j(z_1)
       \frac{\sinh\!\big(\kappa_j(z-q)\big)}
            {\sinh\!\big(\kappa_j(z_1-q)\big)},\qquad
      \kappa_j=(\gamma_j^2/\epsilon^2-\hat s_\epsilon^2)^{1/2}.
                                                                    \tag{4}
\]
Here \(\gamma_1^2=\lambda_1(B_1^{(2)})>0\). If \(z_1\) is chosen in a fixed unforced interval \(J\) of positive length, Fubini gives a section with \(\sum_j|v_j(z_1)|^2\le |J|^{-1}\|v\|_{L^2}^2\). On subintervals separated below \(J\) by \(\ell>0\), (4) gives an \(L^2\) bound \(C e^{-\gamma_1\ell/(2\epsilon)}\|v\|_{L^2}\) for small \(\epsilon\). A separate section can be used in each pipe. This argument applies to all the uniformly controlled blind solutions above.

For \(q=.005L\), let \(V\) be the true blind plane solution and put
\[
       S_i=\{|x'_i|<\epsilon,\ .35L<z<.55L\},\qquad S=S_1\cup S_2 .
\]
Apply (4) to \(V\) using \(J=(.75L,.80L)\). It gives \(\|V\|_{L^2(S)}\le C e^{-c_1/\epsilon}\) with \(c_1>0\). To estimate the effect of the two open rooms on this middle section take a smooth axial \(\chi\) equal to zero below \(.012L\) and one above \(.018L\), in each lumen. On the blind fluid put \(Z=\chi U\) in the lumina and \(Z=U\) on the rest of the exterior. These prescriptions agree on the open mouths, and the solid sleeve separates the two definitions elsewhere. Then \(Z-V\) is outgoing and has homogeneous Dirichlet trace and compact volume load \(f=[-\Delta,\chi]U\) supported in \(P_1\cup P_2\). An axial Caccioppoli estimate, tested with a cutoff supported in \(P_i\) that equals one on the support of \(\chi'\), gives
\[
                 \|f\|_2\le C e^{a_0/\epsilon}.                       \tag{5}
\]
The lateral Dirichlet trace gives no boundary term, and the axial cutoffs have fixed derivatives. In particular this estimate does not require bounds on the energy inside either room.

For \(\eta\in L^2(S)\) solve the incoming adjoint blind problem at \(\hat s_\epsilon\) with source \(\eta\), extended by zero. Its enclosing-ball \(L^2\) norm is at most \(C\|\eta\|_2\), and it is homogeneous from the blind caps up to \(z=.35L\). Using \(J=(.25L,.30L)\) in (4) gives norm at most \(C e^{-c_2/\epsilon}\|\eta\|_2\) on \(P_1\cup P_2\), with \(c_2>0\). Outgoing-incoming Green duality thus gives
\[
   |\langle\eta,Z-V\rangle|\le C e^{-(c_2-a_0)/\epsilon}\|\eta\|_2 .
\]
Here both sources are compactly supported, and the adjoint incoming condition cancels the enclosing-sphere term exactly. Choose \(0<a_0<\min\{b_*,c_1,c_2\}/4\). On \(S\), \(Z=U\), so for some \(b_1>0\)
\[
                         \|U\|_{L^2(S)}\le e^{-b_1/\epsilon}.         \tag{6}
\]
Equations (3) and (6) concern the very same unit plane on the very same connected hard body. No estimate on the global norm of the physical open-room field entered the dual argument.

**An enclosing smooth body at the middle of the pipes.** Use \(q=.42L\). Let a second axial cutoff equal zero up to \(.44L\), one from \(.48L\) onwards, and repeat the construction of \(Z\) with the new blind exterior. Its load has norm at most \(Ce^{-b_1/\epsilon}\) by (6) and axial Caccioppoli inside \(S\). Outside the lumina it equals \(U\), so its outgoing far field is the same as that of \(U\). Mixed Green reciprocity for this compact volume source, paired with the total solution for reflected incidence and its angular derivatives on the blind exterior, gives for every fixed \(j\)
\[
              \|F_{C_\epsilon}-F_{E_\epsilon(.42L)}\|_{C^j(S^2)}
                     \le C_j e^{-b_1/\epsilon}.                       \tag{7}
\]
One can equivalently apply the uniform cut-off blind resolvent and read the far pattern on the fixed enclosing sphere.

On the two complete cap disks \(U\) has supremum at most \(Ce^{-b_2/\epsilon}\) for some \(b_2>0\). For the boundary-uniform estimate, extend the pressure from the lumen by zero across its lateral Dirichlet wall and apply the sub-mean inequality on balls of radius \(\epsilon/4\) about disk points. Such balls cannot reach the exterior beyond the sleeve's outer radius \(2\epsilon\), and their axial projections stay in \(S\). More explicitly \(e^{\hat s_\epsilon t}U(x)\) is harmonic in the four-dimensional fluid cylinder. Its squared modulus, zero extended across the wall, is weakly subharmonic: the zero trace makes its normal derivative vanish there in the distributional integration by parts, and the interior Laplacian is twice the squared harmonic gradient. The sub-mean bound costs at most \(C\epsilon^{-3/2}\) times the spatial \(L^2\) norm in (6). The remaining portions of \(\partial E_\epsilon(.42L)\) lie on the true old wall, with zero trace. Consequently the same uniform small bound holds over the entire comparison wall.

For each fixed \(\epsilon\), smoothly approximate \(E_\epsilon(.42L)\) from outside by a strict enclosing solid \(D_\epsilon\), rounding the two blind rims and adding a positive collar as small as desired. These regular neighborhoods may be chosen with smooth connected full wall: the original filled room with its remaining open blind passage is a ball-type bulb with an indentation open at its distal end, and the two bulbs are joined once by a solid handle. Rounding the rims in the meridian and taking a collar leaves this topology unchanged. All boundary points of \(D_\epsilon\) are arbitrarily close to \(\partial E_\epsilon(.42L)\) at this fixed \(\epsilon\). Continuity of the true field, zero extended into \(C_\epsilon\), therefore transfers its uniform small wall bound. The true exterior fields of these enclosing regular neighborhoods tend to the blind exterior solution as the rounding width tends to zero. Indeed weak limits of zero extensions vanish in the fixed blind solid, whose boundary is Lipschitz, and compact exterior tests eventually fit; the normalized outgoing argument above and Rellich uniqueness give convergence on the enclosing sphere, hence in every fixed angular \(C^j\) norm of the far pattern. The collars can be chosen arbitrarily small for each \(\epsilon\); no uniform curvature bound or lower bound on their widths is needed. Take \(\epsilon_n\downarrow0\) and choose the error at index \(n\) at most \(e^{-b_2/\epsilon_n}\) in \(C^n\), reducing \(b_2\) in advance below \(b_1\). Equations (6) and (7) now give the two complete-data upper estimates in (1), with a common smaller exponent. The finitely many initial indices for each \(j\) are absorbed into \(A_j\).

On a fixed short window about each \(P_i\), keep the outer surface of the enclosing stem a literal cylinder of radius \(2\epsilon+h_\epsilon\), with \(0<h_\epsilon<\epsilon/10\) as small as this approximation requires. The outer body is solid throughout the lumen in this window. Hence its volume in any fixed sufficiently narrow, slightly elongated window about the segment is comparable to \(\epsilon^2\), and the fluid of the inner body throughout \(P_i\) lies in \(D_\epsilon\setminus\bar C_\epsilon\). In at least one \(P_i\) the norm from (3) is at least \(e^{a_0/\epsilon}/\sqrt2\). Along a subsequence take the same index \(i\).

**The location of the two poles.** In this selected room and its original pipe, cut off \(U\) by an axial function equal to one near the room and up to \(.49L\), and zero past \(.52L\). This is a Dirichlet test function in the *sealed* comparison domain. Its norm is at least \(e^{a_0/\epsilon}/\sqrt2\), and its volume residual at \(\hat s_\epsilon^2\) is at most \(C e^{-b_1/\epsilon}\), by (6) and Caccioppoli. The spectral theorem shows that \(\hat s_\epsilon^2\) is exponentially close to a sealed eigenvalue. Since \(\hat s_\epsilon\to\tau_0\) and the second sealed eigenvalue stays separated, this eigenvalue is \(\tau_\epsilon^2\). It follows that the original two orthonormal compact quasimodes have exponentially small residual at the *selected* value \(\hat s_\epsilon^2\).

The same uniformly compact outgoing DtN pencil and two-root determinant argument as in [the thin-neck two-pole theorem](./one-sided-thin-neck-local-two-phase-amplification-and-double-resonance.md) give two actual poles of \(C_\epsilon\), with analytic multiplicity, at an exponentially small distance from \(\hat s_\epsilon\). Its inputs are a fixed enclosing sphere, a positive compact frequency band, and a two-dimensional subspace of compactly supported quasimodes with the stated residual and zero enclosing Cauchy data. These hold before rotation and dilation. No conclusion about a separation of the two poles is needed.

**Fixed plane and strict inequality.** Rotate by an orthogonal matrix \(O_\epsilon\) with \(O_\epsilon\omega_\epsilon=d\) and dilate by \(\hat s_\epsilon/k\), about the coordinate origin. The pulled-back incident wave is the exact unit plane in each coordinate system. Angular \(C^j\) norms of the FF4 pattern and volume norms in the pipes acquire only bounded factors, since \(\hat s_\epsilon/k\to\tau_0/k>0\); poles scale by \(k/\hat s_\epsilon\). Extract a convergent sequence of rotations. A fixed slightly larger window contains the selected transformed \(P_i\) while staying clear of all macroscopic material. A small fixed transverse disk in the middle meets each transformed stem. A fixed ball inside the transformed limiting room stays inside all corresponding filled outer rooms and clear of inner material. The pressure-norm lower bound and upper estimates persist after a common reduction of exponential constants.

Finally choose one generator of the outer straight cylinder whose entire forward axial ray misses \(C_\epsilon\). Its radius exceeds \(2\epsilon\), the distal lip was rounded inside that radius, the other unit is transversely separated, and the joining handle is on the sealed backs. If \(F_{C_\epsilon}=F_{D_\epsilon}\) for this plane, exterior Rellich uniqueness and nestedness give \(U=0\) on \(\partial D_\epsilon\). The restriction of \(U\) to the generator then vanishes on a segment and is real analytic on the connected ray in the true inner fluid. It would vanish to infinity, contradicting the unit-modulus incident plane and decaying scattered field there. This proves the strict inequality at every finite stage. Rotation and dilation preserve the argument.
