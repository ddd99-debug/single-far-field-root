# True hard resonators with exponential plane-wave amplification inside a vanishing material gap

## Statement

For each preassigned \(k>0,\ d\in S^2\) there are smooth strictly nested sound-soft solids \(\overline C_n\subset D_n\) in one fixed three-dimensional housing. Each has connected material, connected complete smooth one-sided wall and connected own exterior. There is a fixed bounded open set \(O\), a fixed compact \(K\Subset O\) meeting \(\overline D_n\), and numbers \(\epsilon_n\downarrow0\) such that
\[
\begin{split}
   c\epsilon_n^2\le\delta_n=|D_n\cap O|\le C\epsilon_n^2,\qquad
   \|U_{C_n}(\cdot;d,k)\|_{L^2((D_n\setminus\overline C_n)\cap O)}
                   &\ge e^{b/\epsilon_n},\\
   \#\{z\in\operatorname{Res}(C_n):|z-k|< C e^{-c'/\epsilon_n}\}
                   &\ge2 .                                           \tag{1}
\end{split}
\]
Poles are counted with analytic multiplicity. The entire construction uses ordinary impenetrable Dirichlet materials in homogeneous air. The region furnishing the large physical pressure is a fluid pipe of radius comparable to \(\epsilon_n\) inside a solid stem of the outer body. The outer fields on \(O\) converge locally in \(L^2\), after extraction, to the freely continuing physical field of a fixed filled body. All its real quadratures are nontrivial there. The absolute value in (1) gives at least one exponentially large real quadrature.

There is a second construction, with a finite housing for each design and no common upper diameter bound, in which a single prescribed unit plane gives **both** large real quadratures locally in two such fluid pipes \(P_{1n},P_{2n}\):
\[
 \inf_{\beta\in\mathbb R}
   \|\Re(e^{i\beta}U_{C_n})\|_{L^2(P_{1n}\cup P_{2n})}
       \ge e^{b'/\epsilon_n},\qquad
 P_{1n}\cup P_{2n}\subset D_n\setminus\overline C_n .                 \tag{2}
\]
Each pipe is the part of a radius-comparable-to-\(\epsilon_n\) stem in a fixed-size local window, and their total outer-solid volume in the two windows is \(O(\epsilon_n^2)\). The geometries in both (1) and (2) can be chosen so the prescribed far fields of \(C_n,D_n\) are different at every stage. These examples realize specific parts of [the necessary two-phase, two-pole thin-neck condition](./one-sided-thin-neck-local-two-phase-amplification-and-double-resonance.md). Simultaneous two-phase amplification with a common bounded housing, and the full zero trace on a proposed outer wall, remain unresolved here. The original uniqueness question remains open.

## Proof

**One sealed comparison cavity.** Use an auxiliary fixed Cartesian system \((x',z)\), \(x'\in\mathbb R^2\). Choose a smooth bounded ball-type room \(H\subset\{z<0\}\) with a flat top disk about zero; its interior near this disk is the lower half-ball. Attach a round straight fluid pipe \(|x'|<\epsilon,\ 0<z<L\), and seal it by the disk \(z=L\) for the auxiliary Dirichlet eigenproblem. The entrance from \(H\) is smoothly rounded in a fixed-profile \(O(\epsilon)\) junction. For example retain the cylinder unchanged for \(z\ge0\), start bending its lateral wall smoothly outwards for \(-\epsilon<z<0\), and join it tangentially with all derivatives to the flat room patch outside a disk of radius \(3\epsilon\), using a surface of revolution. The room reaches a fixed inward cone about the entrance axis down to depth \(O(\epsilon)\); the junction contains balls of radius \(c\epsilon\) along the remaining short central passage. A translation of the effective mouth by \(O(\epsilon)\) makes no difference. We allow a Lipschitz edge at the sealed distal cap since all eventual cutoffs vanish well before it.

Let \(\tau_\epsilon^2\) and \(\phi_\epsilon>0\) be the first Dirichlet eigenvalue and real \(L^2\)-normalized ground state of the sealed room and pipe. Then \(\tau_\epsilon\to\tau_0=\sqrt{\lambda_1(H)}>0\) and the ground states converge smoothly on room-interior compacts to its positive normalized ground state. Indeed compactly supported tests inside \(H\) eventually fit, whereas any bounded-energy sequence zero-extended to a fixed large ball has weak limits vanishing outside \(\bar H\): the added pipe shrinks to a line of zero volume and the junction shrinks to a point. The smooth fixed room identifies the limiting Dirichlet space. Compactness, the min-max principle and the simple ground state give the assertion, with interior elliptic estimates for smooth convergence.

Take \(L\) sufficiently large compared with the fixed room and outer bulb dimensions. In the pipe write \(\gamma^2=\lambda_1(B_1^{(2)})\), and use the orthonormal transverse Dirichlet modes of the disk \(|x'|<\epsilon\), with eigenvalues \(\gamma_j^2/\epsilon^2\). Their coefficients \(v_j(z)\) of \(\phi_\epsilon\) solve on the straight interval
\[
 v_j(z)=v_j(z_0)
    \frac{\sinh[\kappa_j(L-z)]}{\sinh[\kappa_j(L-z_0)]},\qquad
 \kappa_j=(\gamma_j^2/\epsilon^2-\tau_\epsilon^2)^{1/2},\quad z\ge z_0.
                                                                    \tag{3}
\]
Here \(\gamma_1=\gamma\) and all \(\kappa_j>0\) for small \(\epsilon\). At \(z_0=\epsilon\) the first coefficient obeys \(v_1(\epsilon)\ge c\epsilon^M\) for some fixed \(M\). To see this, join a fixed point of the room interior, where \(\phi_\epsilon\) has a positive lower bound, to the entrance by a chain of interior balls of radii comparable to the depth in the fixed cone, successively decreasing by a fixed factor down to \(c\epsilon\). A bounded number of further such balls reaches \(|x'|\le\epsilon/3,\ z=\epsilon\). The interior Harnack bound on each doubled ball is uniform because the scaled coefficient is bounded and the solution is positive. There are \(O(1+\log(1/\epsilon))\) balls, so the solution has a polynomial lower bound on this small disk. Integrate against the positive normalized first transverse ground state, of size at least \(c/\epsilon\) there, to obtain the claimed coefficient bound.

Let
\[
 P_\epsilon=\{|x'|<\epsilon,\ L/100<z<2L/100\},\qquad
                    A=\gamma L/32,\quad B=\gamma L/4 .
\]
By (3), the first coefficient on \(P_\epsilon\) is at least \(c\epsilon^M e^{-\kappa_1(2L/100)}\). In particular
\[
                          \|\phi_\epsilon\|_{L^2(P_\epsilon)}
                               \ \ge e^{-A/\epsilon}.                 \tag{4}
\]
For an upper tail bound select \(z_0\in[\epsilon,2\epsilon]\) with \(\sum_j|v_j(z_0)|^2\le1/\epsilon\) by normalization. Uniformly on \(L/2<z<3L/4\), the transfer factor in (3) is at most \(2 e^{-\kappa_j(z-z_0)}\); its derivative costs at most \(3\kappa_j e^{-\kappa_j(z-z_0)}\). The fixed surplus between \(L/2\) and \(L/4\) absorbs that factor and the polynomial from the sectional norm. Multiplying by a smooth cutoff equal to one up to \(L/2\) and zero from \(3L/4\) onward gives an \(L^2\)-normalized compact quasimode \(u_\epsilon\) for the **true open-pipe exterior Dirichlet Laplacian** \(H_\epsilon=-\Delta_D\), with
\[
 \|(H_\epsilon-\tau_\epsilon^2)u_\epsilon\|_2\le e^{-B/\epsilon},
                  \qquad \|u_\epsilon\|_{L^2(P_\epsilon)}
                              \ge e^{-A/\epsilon}.                    \tag{5}
\]
Normalization changes the cut function only by \(1+o(1)\); (4) has a strict exponential margin. The tail norm beyond the cutoff obeys the same upper bound from (3). The quasimode meets the exact physical Dirichlet walls; extending by zero past its distal cutoff creates no artificial surface source.

**Actual physical material and the outer comparison.** Choose a smooth envelope bulb around the room with a positive wall thickness near the chamber, flattening and rounding its exit near the axial top. It fits below \(z<L/200\) except for the long sleeve. The inner material is the envelope with the room and its open passage removed, including the hard annular sleeve with inner radius \(\epsilon\) and outer radius \(2\epsilon\) beyond the bulb. At its distant end, beyond \(z=L\), round the sleeve rim with an open mouth. This construction is a thick shell about a ball with one open disk and an attached annular pipe, with rounded junctions. Its entire wall is the outside of the bulb, its outer and inner sleeve, and the room's inside wall joined along the open-end rim. It is a connected smooth embedded sphere bounding a connected open material, with connected own exterior through the mouth. Equivalently, before rounding it is a thickening of a sphere with one disk removed, the sleeve lengthening its boundary. These roundings preserve (3) throughout \(0<z<L\), and the inner radius stays \(\epsilon\) there.

For one unit take as outer material the entire filled bulb and a solid, slightly longer stem of radius \(3\epsilon\) on the designated interval, smoothly closing at its distal end. Give the bulb itself a smooth positive outer collar, tending to zero with \(\epsilon\), and blend the stem while retaining strict inclusion. In a fixed small cylinder \(O\) about the designated pipe segment, the only outer material is the solid \(3\epsilon\) stem. Thus \(P_\epsilon\subset(D_\epsilon\setminus\overline C_\epsilon)\cap O\), and the outer material volume there is comparable to \(\epsilon^2\). The compact \(K\) may be a small fixed transverse disk in this window.

For (1) place **two congruent units** at a fixed large transverse separation and join the sealed backs of their hard bulbs by one smooth material handle of fixed positive width. Its rounding stays away from both chambers, mouths and pipe windows. Give the filled outer bulbs an enclosing handle with a collar tending to zero about the same handle. These boundary connected sums preserve connected materials, smooth connected walls and connected full exteriors, and both local quasimodes in (5) are unchanged with disjoint support. The outer materials converge in the usual Dirichlet-space Mosco sense to the connected joined filled bulbs and handle without the narrow stems: exterior compact tests can be cut off about two finite polar line segments with vanishing Newtonian energy, and weak limits vanish inside all fixed filled material. The smooth outer envelopes and collars can be chosen to converge smoothly everywhere away from the two attachment disks. The real-frequency exterior problem of the limit has connected fluid, hence unique outgoing solution. The standard normalized energy argument on an enclosing sphere therefore yields strong local \(L^2\) convergence of true outer fields, also if frequencies and directions converge. The limiting field is free in the pipe window. Any real quadrature that vanished there would vanish throughout its exterior; its nonzero standing-wave term at infinity excludes this.

**From the quasimode to one prescribed physical plane.** The following spectral observation is useful precisely because the illuminated direction is selected from **true plane solutions**. For a real compactly supported \(L^2\) load \(\psi\) in any of the open fluids and any interval \(I\Subset(0,\infty)\),
\[
 \big\|\mathbf 1_I(\sqrt{H_\epsilon})\psi\big\|_2^2
    =\frac1{8\pi^3}\int_I s^2
         \int_{S^2}\left|\int\psi(y)U_{C_\epsilon}(y;\omega,s)\,dy\right|^2
                             d\sigma(\omega)\,ds .                    \tag{6}
\]
For completeness the Stone formula at \(\lambda=s^2\) uses \(\pi^{-1}\Im\langle\psi,(H_\epsilon-\lambda-i0)^{-1}\psi\rangle\), with the \(L^2\) pairing conjugate in its first entry. The imaginary Green identity for the outgoing volume solution equals \(s/(16\pi^2)\) times its squared \(L^2\) far-field norm. Mixed Green reciprocity in the FF4 convention gives its far field at \(-\omega\) as \(\int U_{C_\epsilon}(y;\omega,s)\psi(y)\,dy\). Substituting \(d\lambda=2s\,ds\) proves (6). Each individual obstacle is fixed and smooth in this application; the truncated outgoing Dirichlet inverse is regular at every positive real \(s\) by Rellich, connectivity and analytic Fredholm on a surrounding sphere. Thus its compactly tested resolvent admits continuous boundary values there, as needed for Stone integration. Approximation in \(L^2\) on the fixed compact containing the load gives (6) also for the nonsmooth but real load below.

Take \(\psi=\mathbf1_{P_\epsilon}u_\epsilon/\|u_\epsilon\|_{L^2(P_\epsilon)}\). In the spectral variable of \(H_\epsilon\), let \(J_\epsilon\) have center \(\tau_\epsilon^2\) and radius \(e^{-B/(2\epsilon)}\). By (5) and the spectral theorem the projection of \(u_\epsilon\) outside \(J_\epsilon\) has norm at most \(e^{-B/(2\epsilon)}\). Hence
\[
 \|\mathbf1_{J_\epsilon}(H_\epsilon)\psi\|_2
    \ge |\langle\psi,u_\epsilon\rangle|-e^{-B/(2\epsilon)}
    \ge \tfrac12 e^{-A/\epsilon}.
\]
The interval \(I_\epsilon=\sqrt{J_\epsilon}\) has length \(O(e^{-B/(2\epsilon)})\) and stays in a fixed positive compact band. By (6), some true frequency \(s_\epsilon\in I_\epsilon\) and direction \(\omega_\epsilon\) have
\[
 \|U_{C_\epsilon}(\cdot;\omega_\epsilon,s_\epsilon)\|_{L^2(P_\epsilon)}
    \ge c e^{(B/4-A)/\epsilon}.                                      \tag{7}
\]
The exponent is positive. This argument applies to a single open unit or to the connected fixed-separation pair above, using only the selected unit's quasimode. Translation phases do not affect this bound. To realize the **prescribed** \(k,d\), rotate the whole design by \(O_\epsilon\omega_\epsilon=d\) and dilate lengths by \(s_\epsilon/k\). The pulled-back plane then has coefficient and phase exactly \(e^{ikd\cdot x}\). The dilation tends to \(\tau_0/k>0\); all volumetric factors remain uniformly comparable. Extract a subsequence of rotations converging in \(SO(3)\). A slightly enlarged fixed local pipe window about the rotated limiting segment contains the pressure test and still avoids every other macroscopic part. A fixed transverse disk through its middle intersects the rotated stems for all late indices. This supplies \(O,K\) and the estimates of the statement with the prescribed parameters.

**Two actual poles in the same fixed housing.** At the common \(s_\epsilon\) selected for the connected two-unit material, both orthonormal, disjointly supported quasimodes have \(L^2\) residual at most \(C e^{-B/(2\epsilon)}\) for \(H_\epsilon-s_\epsilon^2\), by (5) and the location of \(I_\epsilon\). Every linear combination satisfies the same bound times its norm. In the real-frequency truncated coercive problem on the fixed enclosing ball and sphere \(\Gamma\), set \(Jv=(v,\operatorname{Tr}_\Gamma v)\) and \(Q=J a_*^{-1}J^*\) for the form \(a_*\) of \(-\Delta+1\) with exterior DtN at \(i\). The outgoing analytic pencil is
\[
        P(z)=1-Q\,\operatorname{diag}(1+z^2,T_z-T_i).
\]
Each compactly supported quasimode has zero enclosing Cauchy data, hence \(P(s_\epsilon)Ju=Q((H_\epsilon-s_\epsilon^2)u,0)\). Thus there is a complex two-dimensional nearly null subspace of \(P(s_\epsilon)\), retaining its volume norm and with uniformly exponentially small residual, since the \(Q\)'s are uniformly bounded.

Apply the two-root lemma proved in [the thin-neck pole theorem, paragraphs beginning “Two poles” and “We provide the uniform two-root step”](./one-sided-thin-neck-local-two-phase-amplification-and-double-resonance.md). The inputs in that step are exactly norm precompactness of the \(Q\)'s on the fixed enclosing ball, a real positive compact frequency band, and this two-dimensional small-residual subspace. Connectedness and the outgoing DtN identify the resulting characteristic values with genuine obstacle resonances. In its finite Schur matrix the determinant has size \(O(\zeta^2)\) and derivative \(O(\zeta)\) for residual \(\zeta\). Uniform local factorization and the two-root estimate there give two roots within a fixed positive power of \(\zeta\), counted with multiplicity. Rotations preserve these roots; dilation by \(s_\epsilon/k\) takes \(z\) to \(kz/s_\epsilon\). This proves the pole count of (1).

**Two independent real pressures in one original plane experiment.** Apply (7), rotate and dilate, to a single open unit for each fixed \(\epsilon\). Write \(u\) for its actual field restricted to the physical pipe segment, so \(\|u\|\ge ce^{b/\epsilon}\). Place a second identical unit at \(t=Lv\), choosing a fixed unit direction \(v\) at this stage with \(d\cdot v\ne0\) and nonzero component transverse to the pipe axes. Take \(L\) through arbitrarily large positive solutions of \(e^{ikd\cdot t}=i\), adjusting the integer with the sign of \(d\cdot v\). The isolated solutions in local coordinates in the two units are \(u,iu\).

For these two **fixed individual** geometries and this real \(k\), the local restrictions of the true two-body solution approach \(u,iu\) as \(L\to\infty\) on the chosen phase subsequence. For example use the exterior Dirichlet combined layer on each complete smooth boundary. Each diagonal inverse is fixed and bounded. In the translated charts every cross kernel and its fixed-order derivatives are \(O(1/L)\); the diagonal-preconditioned inverse therefore converges by its Neumann series. The same layer representation on separated compact pipe subsets gives convergence there. For control of a whole pipe \(L^2\) norm one may use the fixed-obstacle \(H^1\) estimate for each smooth boundary perturbing load, or use a smaller compact cross-section: truncating the interior pipe test to compact subsets at each fixed \(\epsilon\) preserves at least \(0.99\|u\|\). The ideal two-copy field satisfies exactly
\[
          \|\Re(e^{i\beta}u)\|_2^2+
             \|\Re(i e^{i\beta}u)\|_2^2=\|u\|_2^2\quad(\beta\in\mathbb R).
\]
Choose the finite spacing so the combined pipe difference from the isolated solutions is below \(\|u\|/10\). Join the two hard backs by one thin, smooth, positive-width material handle avoiding both windows. At this fixed finite spacing the arc is polar and positive-width handles converge to the disconnected two-body exterior problem in the usual Mosco sense. Radiation uniqueness and compactness give strong local \(L^2\) convergence of the zero-extended actual fields. Choose a positive width with a further error below \(\|u\|/10\). The corresponding filled outer bodies and a smoothly enclosing handle give strict nesting, preserving both pipe segments and the fixed-volume cavities. Taking the infimum over the one global phase gives (2). No uniform bound on the required spacing or the two-body inverse as \(\epsilon\to0\) enters this argument.

**Full-wall countercheck.** Retain a literal circular cylindrical portion of one outer stem in the test segment. Choose a generator so its ray in the positive axial direction misses all inner material: the original open sleeve has radius \(2\epsilon\), the generator lies at \(3\epsilon\), its distal rounding can stay inside \(5\epsilon/2\), and the other bulb and connecting handle can be kept off that ray. This choice is available at fixed transverse separation in (1) and at the indicated large transverse separations in (2). If the two full columns coincided, the inner total would vanish on the entire outer wall by nesting, Rellich and continuation. Its restriction to the chosen generator is real analytic in the ray parameter on a connected open interval reaching infinity inside the true inner fluid. Vanishing on an open segment forces vanishing along the ray. The unit plane has modulus one there and the scattered field decays, a contradiction. Thus the genuine pressure and pole mechanisms do not by themselves enforce the outer trace.
