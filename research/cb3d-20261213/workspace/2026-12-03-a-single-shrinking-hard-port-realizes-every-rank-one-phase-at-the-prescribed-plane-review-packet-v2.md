# A shrinking hard aperture with a prescribed real-frequency phase and a complete limiting scattering kernel

## Statement


Fix \(k>0\) and an ordinary bounded smooth sound-soft solid \(K\subset\mathbb R^3\), with connected material, complete wall \(\Gamma\), and own exterior. Suppose \(K\) contains a closed ball of radius \(\pi/k\) with positive clearance. This allows arbitrary topology and an otherwise arbitrary wall. Put
\[
   q(d,y)=\partial_{\nu_K}U_K(k,d,y),\qquad
   N(y)^2=\int_{S^2}|q(e,y)|^2\,de,\qquad c_k=k/(8\pi^2).
\]
For any one prescribed incident direction \(d_*\), choose a wall point \(y_0\) with \(q(d_*,y_0)\ne0\). Such a point exists since vanishing Cauchy data on the whole wall would force the total to vanish in the connected exterior, contrary to its plane at infinity. The formulas use the outgoing far wave \(e^{ikr}F/(4\pi r)\) and the ordinary, unnormalized sphere area measure.

For every fixed \(\zeta\) on the unit circle there exist smooth original hard obstacles \(C_j^\zeta\) with the same filled limit \(K\), one sealed limiting room \(Q\) of radius \(\pi/k\), and one vanishing aperture at \(y_0\), with
\[
 \lim_{j\to\infty}\big(F_{C_j^\zeta}(\theta,d;k)-F_K(\theta,d;k)\big)
      =\frac{\zeta-1}{i c_k}\,
          \frac{q(-\theta,y_0)\,q(d,y_0)}{N(y_0)^2}.                 \tag{1}
\]
Convergence holds in every \(C^r(S^2_\theta\times S^2_d)\). For \(\zeta=1\) the room is left at its limiting size. For each fixed \(\zeta\ne1\) the room is shrunk by a factor tending to one, by an ambient diffeomorphism supported strictly inside \(K\). The aperture and its distal channel, the entire exterior template, the frequency and the chosen incident direction are identical for the comparison of those two bodies at each index. For each fixed nonidentity phase, before an optional final common inward offset the relative scattering operator \(S_K^*S_{C_j^\zeta}\) has the eigenvalue \(\zeta\) exactly. For the identity phase formula (1) is a limit and the construction uses the unretuned room at every index. The conclusions about the limit kernel and common interior deformation also hold with \(\bar C_j^\zeta,\bar C_j^1\Subset K\).

In particular, at the individual preassigned experiment, for \(\zeta\ne1\)
\[
 \lim_{j\to\infty}
   \|F_{C_j^\zeta}(\cdot,d_*;k)-F_K(\cdot,d_*;k)\|_2
       =\frac{|\zeta-1|\,|q(d_*,y_0)|}{c_k N(y_0)}>0.              \tag{2}
\]
Both sequences have the same hard-space Mosco limit. The reference can be nonsymmetric and its germ at \(y_0\) can be nonanalytic. A consequence for smoothly varying reference bodies appears at the end.

## Proof

## The bounded form at the physical aperture

For \(G_K\) denote by \(\Lambda^\pm\) the outgoing and incoming Dirichlet-to-Neumann maps, differentiating in the wall normal pointing into \(G_K\). Set \(R=(\Lambda^++\Lambda^-)/2\), \(I=(\Lambda^+-\Lambda^-)/(2i)\). Green's identity gives \((\Lambda^+)^*=\Lambda^-\), and real conjugation interchanges the signs, so both \(R,I\) are real and selfadjoint in boundary duality. For \(\zeta=e^{i\phi}\ne1\), \(0<\phi<2\pi\), let \(L=R+\cot(\phi/2)I\).

The off-diagonal Schwartz kernel of \(L\), relative to surface area measure, is strictly positive on all sufficiently close distinct pairs in a wall chart about \(y_0\). Here is the sign argument. The two exterior Dirichlet-to-Neumann maps have principal symbol \(-|\xi|_{g}\) in the induced boundary metric. Freezing coefficients in boundary normal coordinates gives the decaying tangential Fourier mode \(e^{-t|\xi|_g}\) on the inward side of the exterior Dirichlet chart \(t>0\); the usual boundary factorization supplies a classical order-zero remainder. The same local principal symbol holds with either radiation condition and the fixed Helmholtz lower-order term. Thus \(L\) has this real principal symbol. The inverse Fourier transform of \(-|\xi|\), off the origin in two dimensions, is \(c|z|^{-3}\), \(c>0\), as is seen by differentiating the positive Poisson kernel at \(t=0^+\). A frozen positive metric and the coordinate density preserve positivity, with a uniform strict leading coefficient in each direction on a smaller chart. An order-zero symbol has off-diagonal kernel \(O(|z|^{-2})\), by the dyadic Fourier bound and integration by parts above frequency \(1/|z|\). This proves the sign. The local factorization is also the usual proof that \(L-\Lambda_0\) is order at most zero, with \(\Lambda_0\) the decaying harmonic exterior map. In particular \(-\langle Lg,g\rangle\ge-C\|g\|_{L^2(\Gamma)}^2\), since \(-\Lambda_0\) is nonnegative by the exterior harmonic energy. [Dirichlet-to-Neumann factorization and boundary symbol](https://doi.org/10.4171/JST/399)

Take any sufficiently small aperture disk in this chart and an original \(C\subset K\) obtained by opening a connected room and pipe there. The closed \(C\) agrees with \(\bar K\) along the outer wall outside the disk. Use the fixed smooth domain \(K\) for the form, with
\[
 V=\{w\in H^1(K):w=0\ {\rm a.e.\ on}\ C\},\qquad
 a[w]=\int_K|\nabla w|^2-\langle L\gamma w,\gamma w\rangle .
                                                                    \tag{3}
\]
This is a closed Dirichlet subspace. Its traces vanish off the closed aperture disk. The local overlap of the walls at the rim can be tangent, without a Lipschitz requirement on the cut shell \(K\setminus\bar C\). The compact \(L^2\) trace on the fixed smooth \(K\) and the preceding lower bound imply \(a[w]+C'\|w\|_2^2\ge c\|w\|_{H^1}^2\), with constants independent of the removed room and pipe. The ground value of (3) for the \(L^2(K)\) norm has a real minimizer.

One may take such a minimizer nonnegative. For nonnegative real \(g_+,g_-\) with disjoint separated supports in the small aperture chart, \(\langle Lg_+,g_-\rangle\ge0\) by the kernel sign. The same inequality applies to the positive and negative parts of a single \(g\in H^{1/2}(\Gamma;\mathbb R)\) supported in the small disk. Approximate \(g\) in \(H^{1/2}\) by smooth real functions supported in a slightly larger disk within the sign chart. For a smooth approximant take its positive and negative parts truncated at a strictly positive level; their supports are separated. Pass down to level zero and then to \(g\). The truncation and positive-part maps are continuous in \(H^s\) for \(0<s<1\), as follows from the difference quotient norm: the increments after composition by a 1-Lipschitz map are bounded by the original increments, and strong convergence of those weighted increments supplies uniform integrability of their squares. Consequently \(\langle L|g|,|g|\rangle\ge\langle Lg,g\rangle\). Replacing real \(w\) by \(|w|\) preserves its norm and interior Dirichlet energy, and cannot increase (3).

When the ground value equals \(k^2\), let \(w\ge0\) be a real minimizer, \(g=\gamma w\). Then \(g\ge0,\ g\not\equiv0\). If \(g=0\), variational testing near any interior point of the open aperture shows that extension by zero from the room and pipe to the exterior solves the free Helmholtz equation across the aperture. The normal jump is zero by (3), and the Dirichlet jump is zero by assumption. Unique continuation from the exterior into the connected fluid room and pipe gives \(w=0\).

## Tuning at the prescribed \(k\)

Take for \(Q\Subset K\) a ball of radius \(\pi/k\) centered at \(x_0\), so its simple first Dirichlet eigenvalue is \(k^2\). Join it to \(y_0\) by one smooth embedded narrow tube in \(K\), with the center arc otherwise disjoint from \(\bar Q\) and \(\Gamma\). Such an arc exists since removing an interior ball leaves the material connected: paths through that ball can detour in a thin connected annulus about it. At the wall use a straight normal last segment in collar coordinates. For tube radius \(\epsilon\to0\) widen and round the two junctions by removing material in \(O(\epsilon)\) neighborhoods. Use a smooth profile meeting the original wall with all derivatives at the lip, leaving an actual open aperture in a disk of radius \(C\epsilon\) about \(y_0\). At the room junction retain the whole open \(Q\). These operations replace a disk of the old boundary by a smooth indented disk. The open room and the pipe join the original exterior, the remaining material is connected (paths meeting the single finger can be detoured along its material side), and its whole boundary is connected and smooth. Denote this material by \(C_\epsilon(1)\).

For \(a\) in a small fixed interval \([1-\delta,1]\), use an ambient diffeomorphism \(\Psi_a\) agreeing near \(\bar Q\) with \(x\mapsto x_0+a(x-x_0)\), identity near the aperture and outside a compact subset of \(K\), and tending to identity in \(C^\infty\) as \(a\to1\). For example take the time \(\log a\) flow of a compactly cut off radial vector field. Put \(C_\epsilon(a)=\Psi_a C_\epsilon(1)\). Let \(\mu_\epsilon(a)\) be the first eigenvalue of (3) for this material and the fixed \(L\). It depends continuously on \(a\), by pullback to the fixed form domain at that \(\epsilon\), with identical boundary trace form.

At \(a=1\), extending the \(Q\)-ground state by zero into \(K\) gives \(\mu_\epsilon(1)\le k^2\). This inequality is strict. In case of equality the very same extension would solve the Helmholtz equation in the connected open room and pipe, while vanishing on an open piece of the pipe beyond \(Q\). For each sequence \(\epsilon\to0,\ a\to a_0\) one has
\[
                         \mu_\epsilon(a)\longrightarrow k^2/a_0^2 .
                                                                    \tag{4}
\]
Compactly supported tests in the limiting ball \(x_0+a_0(Q-x_0)\) give the upper bound. Normalized ground states are bounded in \(H^1(K)\) by uniform coercivity. Along a subsequence they converge strongly in \(L^2(K)\) and in \(L^2(\Gamma)\) trace. They vanish in the limiting material away from the shrinking tube arc, which has zero volume. Their limits belong to \(H^1_0\) of the smooth limiting ball. Their traces converge strongly to zero because the traces were supported in a shrinking disk. The boundary form has negative part bounded by \(C\|\gamma w\|_2^2\) in the lower bound for (3). Weak lower semicontinuity of the gradient norm gives (4).

For small \(\epsilon\), (4) gives \(\mu_\epsilon(1-\delta)>k^2\), while the strict test gives \(\mu_\epsilon(1)<k^2\). Choose a root \(a_\epsilon\in(1-\delta,1)\) of \(\mu_\epsilon(a)=k^2\). Every such sequence tends to 1 by (4). Use \(C_\epsilon^\zeta=C_\epsilon(a_\epsilon)\) and \(C_\epsilon^1=C_\epsilon(1)\). Both have the asserted hard-space limit on each enclosing ball. Weak \(H^1\) limits vanish in the interior of \(\bar K\setminus Q\) off the limiting arc, hence almost everywhere on the material and in trace on its smooth interfaces. For recovery, compact smooth tests in the two limiting fluid components stay admissible eventually; use density on this disjoint smooth exterior and ball. The reverse statement of exact enclosure is deliberately different at \(a_\epsilon\) and \(1\): all of \(Q\) lies in the fluid of the latter material. The one-sided convergence theorem therefore gives (1) with \(\zeta=1\). [The endpoint scattering theorem](2026-12-03-one-sided-cavity-openings-at-exact-resonance-and-exclusion-of-true-fixed-wall-matches.md)

## The physical incoming eigenvector and its limit

On the tuned material take a nonnegative ground state and its nonzero nonnegative trace \(g_\epsilon\). Let \(v^\pm\) be the exterior incoming and outgoing solutions on \(G_K\) with this trace, with \(+\) indicating outgoing. They are complex conjugate for real data. Put
\[
       b=\frac{\zeta}{\zeta-1},\qquad v=bv^++(1-b)v^- .
\]
The trace of \(v\) is \(g_\epsilon\) and its outward normal derivative is \(L g_\epsilon\), since \(b=\tfrac12-\tfrac i2\cot(\phi/2)\). It glues across the entire outer wall to \(w\) in \(K\), giving a genuine scattering state for \(C_\epsilon^\zeta\). In detail the joined function is \(H^1_{\rm loc}\) after extension by zero in \(C_\epsilon^\zeta\) and vanishes there. Each compact Dirichlet test restricts on \(K\) to \(V\); the weak boundary term in (3) cancels the exterior boundary term. This proves the equation on the full physical exterior, including the lip. The exterior state \(v-v^+\) satisfies the Dirichlet condition on \(K\). The two states have the same nonzero incoming coefficient and their outgoing coefficients are in the ratio \(b/(b-1)=\zeta\). Subtracting the Herglotz wave with that incoming coefficient leaves outgoing corrections. Thus \(S_{C_\epsilon^\zeta}h_\epsilon=\zeta S_K h_\epsilon\) for the normalized incident angular density. This derivation uses no full-data equality hypothesis. [Relative phase identity for strictly nested smooth walls](all-relative-phases-of-two-nested-physical-obstacles-below-shell-levels.md)

Write \(B_g(\theta)\) for the FF4 outgoing coefficient of the exterior Dirichlet solution with boundary trace \(g\). Green's representation with the Dirichlet Green function and mixed reciprocity gives
\[
                       B_g(\theta)=\int_\Gamma g(y)q(-\theta,y)\,dS_y .
                                                                    \tag{5}
\]
Indeed differentiate in the source-wall normal the far-field identity for the Dirichlet point Green function, whose FF4 amplitude is \(U_K(x,-\theta)\) at its source point \(x\). The material-outward sign is positive in the Dirichlet Poisson representation. Alternatively the same formula follows by the bilinear Green identity with the true plane total.

The incoming half coefficient of \(v^-\) is \(\overline{B_g(\theta)}/(4\pi)\) in the \(e^{-ikr}/r\) convention. For a Herglotz incident density \(h\) the incoming and outgoing coefficients are respectively \(-2\pi h(-\theta)/(ik)\) and \(2\pi h(\theta)/(ik)\). The physical outgoing coefficient replaces \(h\) by \(S_K h\). In particular the zero-Dirichlet field \(v^- - v^+\) shows
\[
                S_K\big[\overline{B_g(-\,\cdot)}\big]=B_g(\cdot)
                   \quad\hbox{for real }g.                          \tag{6}
\]
The scalar phase of the tuned eigenvector can therefore be fixed by \(h_\epsilon=\overline{B_{g_\epsilon}(-\cdot)}/\|B_{g_\epsilon}\|_2\). This vector is nonzero by outgoing uniqueness and the nonzero boundary trace. Divide (5) by \(\int_\Gamma g_\epsilon>0\). The densities so normalized are probability densities supported within \(C\epsilon\) of \(y_0\). Smoothness of the true fixed-wall conormal in both variables yields, in every \(C^r(S^2)\),
\[
       h_\epsilon\longrightarrow h=\overline{q(\cdot,y_0)}/N(y_0),
       \qquad S_K h=q(-\,\cdot,y_0)/N(y_0).                          \tag{7}
\]
This step identifies the response at the preassigned \(d_*\) without choosing a frequency-dependent illumination or rotating the reference.

Only one limiting room eigenfunction occurs at \(k^2\). The finite-rank exterior reduction yields
\[
       S_K^*S_{C_\epsilon^\zeta}-I\ \longrightarrow\
                                  (\zeta-1)h\otimes h^*
\]
as smooth two-angle kernels by (7) and the exact finite-stage eigenphase. Multiplication by \(S_K\), using (6) and (7), proves (1), and taking the norm of its \(d_*\) column gives (2). [Finite-rank reduction and its simple-phase consequence](2026-12-03-finite-rank-exterior-defect-for-unordered-multicavity-limits.md)

For strictly interior versions, choose one common smooth ambient inward offset near \(\Gamma\), supported away from the region of the room deformation, moving \(\bar K\) compactly into \(K\). At each fixed index both ordinary smooth scattering problems are continuous under this offset in any fixed two-angle \(C^r\) norm (smooth pullback to a fixed ball and the outgoing boundary condition). Choose its size positive, less than \(1/j\), so that both kernels change by at most \(1/j\) in \(C^j\). The resulting two materials remain related by the same interior diffeomorphism, now commute with the supported exterior offset, retain the same limiting hard spaces and give (1). This last offset is used only for the strict interior version of the limiting statement.

## Exclusion for varying smooth reference bodies

Fix \(\zeta\ne1\) and \(q(d_*,y_0)\ne0\). Let \(A_j\) converge smoothly as ordinary one-sided walls to an ordinary \(A\). Suppose an exterior half-neighborhood of \(\Gamma\) at \(y_0\) lies in the unbounded joint fluid of \(A,K\). This holds in particular whenever \(\bar A\subset\bar K\), including contact at \(y_0\). The full \(d_*\)-column of the tuned \(C_j^\zeta\) stays a positive \(L^2\) distance from that of \(A_j\) as \(j\to\infty\).

Indeed the \(A_j\) columns converge to the \(A\) column. Equality with the limit in (1) would make \(U_A-U_K\) equal in the unbounded joint fluid to a nonzero multiple of the Dirichlet Poisson kernel \(P_K(x,y_0)=\partial_{\nu_y}G_K^+(x,y_0)\), by (5), Rellich and continuation. Its Dirichlet trace on \(\Gamma\) is the point mass at \(y_0\). One way to identify the trace is to take distributional boundary data in the local Dirichlet Poisson operator; the leading boundary parametrix in the collar converges to the identity in distributions, and the correction for the actual global exterior has zero prescribed trace. Equivalently, the usual local Poisson kernel has leading term \(1/(2\pi t^2)\) on the exterior normal ray at distance \(t\) in three dimensions, obtained from the frozen positive Poisson symbol \(e^{-t|\xi|_g}\) in orthonormal tangential coordinates. A bounded function in a full exterior half-neighborhood cannot have a boundary point mass as its distributional trace, by testing the bounded restrictions on parallel surfaces. Both original smooth-body fields are bounded there up to any actual wall. This is impossible. A compact family of smooth references all lying in \(\bar K\) therefore has a common positive distance from this limiting single column, by continuity and compactness.

The limiting extra term in (1) arises from a vanishing aperture in actual homogeneous Dirichlet scattering. The two finite stages can have a macroscopic separation in their single-plane data after an arbitrarily small deep-room deformation. This gives a concrete failure of unrestricted convergence at a sealed-room resonance and an exclusion for smooth limiting reference bodies visible at the mouth. The original unrestricted CB equality question remains open.
