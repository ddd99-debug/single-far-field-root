# Incoming point masses of shell eigenfields and a finite angular test for each fixed pair

## Statement

At fixed distinct admissible sound-soft bodies in three dimensions and on a chosen compact positive frequency band, the finite-measure incidences producing identical complete complex far fields form at every frequency a finite-dimensional space. Uniformly in the incident direction and frequency on that band, finitely many spherical harmonic moments determine whether a candidate in that space is the coefficient-one atom at the tested direction, with the weighted estimate below. There is no uniform finite order in smooth neighborhoods of the specific separated spherical template in the proof. The explicit C095-based examples and their Sobolev costs show why the high angular tail, or local angular agreement with an atom, cannot by itself imply pure-plane matching. The construction uses mixed incidence.

## Proof

## Incoming amplitude and the two-wall question

For \(k>0\) and a complex finite measure \(\alpha\) on \(S^2\), write
\[
 I_\alpha(x)=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha(\omega).
\]
The incoming amplitude of \(I_\alpha\), and of \(I_\alpha\) plus any smooth outgoing scattered field, is \(-2\pi/(ik)\) times the antipodal pushforward of \(\alpha\), in the convention with radial factor \(e^{-ikr}/r\). Indeed the degree-\(\ell\) multipliers of \(I_\alpha(r\,\cdot)\) are \(4\pi i^\ell j_\ell(kr)\). Resolving \(j_\ell\) into its incoming and outgoing parts gives the incoming multiplier \(-2\pi(-1)^\ell/(ik)\) for each fixed harmonic. This identifies the angular distribution, including at a point mass. We use the incident convention \(\alpha\) below.

The archived corrected C095 local-input construction produces two connected complete real-analytic Dirichlet walls at strictly positive separation whose common exterior field has \(\alpha=\delta_d+h\,d\omega\), with \(h\) smooth. Both walls are sound-soft and the shell field is a genuine Dirichlet eigenfunction continuing to the physical exterior of the inner solid. Two choices are worth distinguishing.

* The unmodified affine input of Module K gives \(h\) a spherical polynomial with degrees zero and three. Thus the full analytic and smooth wavefront sets and every angular harmonic of degree above three agree with those of the pure atom.
* The forward-band construction permits \(h\) supported in a closed belt disjoint from \(d\). In an open neighborhood of \(d\), the actual incoming distribution in the incident convention is exactly \(\delta_d\), including its complete distribution germ.

The physical two-wall input and its proof scope are recorded in [the corrected C095 interface](./resume-forward-aperture-07.md). Its complete original proof is blob **aad2488611d5e0b451474284eecbd49bc3db2687** of the local bare repository *history.git*. For the first choice, the initial controls along \(q_{t,\lambda}=(1-t)q_0(\lambda)+t p\) have opposite nonzero winding on the two boundary circles of the parameter cylinder, so an actual interior parameter kills both controls. Division by this fixed \(t>0\) gives \(h\) from \((1-t)q_0/t\). Here \(q_0\) has precisely the two stated regular spherical-wave degrees. For the second choice the same winding is preserved by approximation in the input norm by belt-supported densities. For both choices the small wall deformations can be confined to a neighborhood in which the two true obstacles distinguish the pure plane. The sphere seed's degree-one scattering coefficients differ. These examples therefore disprove incoming smoothing or removal of the atomic germ as a consequence of positive shell width, even with real analytic walls. We next give an exact fixed-pair implication and a limitation on its uniformity.

## A fixed-pair angular test

Fix any two distinct admissible solids \(A,B\), including a strictly nested pair, and a compact positive frequency interval. There is a finite angular degree \(L+1\), uniform over the interval and over all \(d\in S^2\), with the following property. If a matching finite incident measure \(\alpha\) has the same harmonics as \(\delta_d\) through degree \(L+1\), then \(\alpha=\delta_d\). More quantitatively, on the matching measure space,
\[
 \int_{S^2}(1-d\cdot\omega)\,d|\alpha|(\omega)
 \ \le C\,\|\Pi_{\le L+1}(\alpha-\delta_d)\|_{L^2(S^2)}. \tag{1}
\]
Here the finite projection of a distribution is represented by its spherical polynomial. Both \(L\) and \(C\) can depend on the actual pair and the interval.

At each frequency \(k\), the vector space \(E_k\) of all matching finite measures injects linearly into the complex Dirichlet eigenspace of a fixed bounded comparison chamber. For a nested pair use the shell. The matched total field vanishes there on both genuine walls by exterior Rellich uniqueness. Zero restriction would make the total zero throughout the connected exterior of the corresponding obstacle. Its entire incident field would then be outgoing and hence zero, and Fourier injectivity for finite angular measures gives \(\alpha=0\). For general pairs one uses the private chamber with the truncation argument in [the fixed-pair concentration proof](./collimated-angular-measures-and-pure-plane-cost.md). Thus \(E_k\) is finite dimensional and nonzero at only finitely many frequencies of the interval.

Consider \(V_k=E_k+\omega_1 E_k+\omega_2 E_k+\omega_3 E_k\) as a subspace of finite measures. Its dimension is at most \(4\dim E_k\). The kernels of \(\Pi_{\le l}\) on \(V_k\) decrease to zero since spherical polynomials separate finite measures. Finite dimension gives an \(L\) for which \(\Pi_{\le L}\) is injective there, and norm equivalence gives \(\|\beta\|_{\rm TV}\le C\|\Pi_{\le L}\beta\|_2\) on \(V_k\). Take maxima over the finitely many frequencies. For \(\alpha\in E_k\), the measure \((1-d\cdot\omega)\alpha\) belongs to \(V_k\), and \((1-d\cdot\omega)\delta_d=0\). Multiplication by its real nonnegative weight takes polynomials of degree at most \(L\) into those of degree at most \(L+1\), with \(L^2\) operator norm at most two. Duality proves (1). At zero error its left side forces concentration at the single point \(d\); the constant moment fixes its mass as one.

This also gives a quantitative estimate in the bounded-Lipschitz dual norm. Write \(\epsilon=\|\Pi_{\le L+1}(\alpha-\delta_d)\|_2\le1\). The same finite-dimensional injectivity bounds \(\|\alpha\|_{\rm TV}\) uniformly, since the finite projection of \(\delta_d\) has bounded norm uniformly in \(d\). For a Lipschitz test \(v\), use \(|\omega-d|^2=2(1-d\cdot\omega)\), Cauchy–Schwarz against \(d|\alpha|\), and the constant moment to obtain
\[
 |\langle\alpha-\delta_d,v\rangle|
 \le C'\big(\operatorname{Lip}(v)\sqrt{\epsilon}+\|v\|_\infty\epsilon\big).
\]
The finite test acts on the incoming data of an already matching measure. Its cutoff is not supplied by the dimension bound alone.

## A finite interval of arbitrarily high harmonic degrees can contain the entire correction

Fix \(k,d\) and fix a spherical-harmonic expansion origin. One can place a pair of distinct concentric seed balls at a fixed point on the \(d\)-axis away from this origin and find the following sequence, conditional only on the corrected physical C095 local section and its two control-loop estimates. For each integer \(m\ge1\) there are strictly nested original solids \(A_m\Subset B_m\) with connected real analytic walls of revolution and an incident measure
\[
 \alpha_m=\delta_d+h_m\,d\omega,\qquad
 h_m\in\bigoplus_{m<\ell\le N_m}\mathcal H_\ell \tag{2}
\]
for a finite \(N_m\), such that the two complete scattered far fields for \(\alpha_m\) agree and are nonzero. Both walls converge in \(C^\infty\) to the fixed seed spheres as \(m\to\infty\). Their separation has a uniform positive lower bound, they stay in one bounded housing, and the norm of the true pure-plane far-field discrepancy stays bounded below. At any prescribed finite set of directions, the spherical polynomial \(h_m\) may also be required to have zero angular jets through any prescribed finite order.

Alternatively all the \(h_m\) can be smooth, supported in the same prescribed nontrivial zonal belt of the strictly forward hemisphere disjoint from \(d\), and still have every angular coefficient through degree \(m\) exactly zero. This supplies exact agreement with the atom on a common open angular neighborhood and on all the prescribed low harmonics. This second choice uses compactly supported densities in place of the finite upper cutoff in (2).

### Simultaneous local approximation with exact angular conditions

It suffices to construct at \(k=1,d=e_3\). Let \(L_0\) be the local input radius for the C095 norm \(X_{L_0}\) about its physical center, and choose \(M>L_0\) large enough to contain the apparatus. Place this center at \(x_0=a e_3\) so that \(\overline B_M(x_0)\) and a positive-radius \(\overline B_\sigma(0)\) are disjoint. These balls and the housing stay fixed for the whole construction.

We first prescribe \(w(s)\ge0\) for \(-1\le s\le1\). For (2) take a real polynomial \(w\) positive except at finitely many points. To prescribe jets at directions \(\omega_j\), include factors \((s-\omega_j\cdot d)^{2r}\), with \(2r\) above every required order. For the belt alternative take a smooth nonnegative bump supported in its closed latitude interval and positive in its interior. The regular fields with densities \(w(\omega\cdot d)P(\omega\cdot d)\), with \(P\) any complex polynomial, approximate jointly in \(L^2\) any prescribed pair of regular zonal local Helmholtz fields on neighborhoods of the two closed balls.

Here is the duality proof of this approximation. An annihilating \(L^2\) functional can be averaged over the axial rotations on this rotation-invariant union of balls. Its pairing with the azimuthal average \(V_s\) of the plane at latitude \(s\) is an entire function \(f(s)\). Indeed \(V_s(x)=e^{isx_3}J_0(\sqrt{1-s^2}\sqrt{x_1^2+x_2^2})\) has a locally normally convergent Bessel series for bounded \(x\). The equations \(\int w(s)P(s)f(s)\,ds=0\) for all polynomials imply \(f=0\) on the interval where \(w>0\), and hence everywhere. By axial invariance the functional annihilates all individual real plane waves. Its conjugated representing density, extended by zero from the union, has zero far field for its outgoing volume potential, from the plane-wave formula for that far field. Rellich and connectedness of the complement imply that this potential is supported in the two closed balls. Pairing its distributional Helmholtz equation against smooth cutoffs of the desired local solutions then annihilates those targets. Hahn–Banach proves the assertion.

Given a target \(v\) near the physical center, prescribe \(v\) there and zero on \(B_\sigma(0)\). For an approximant \(H[wP]\) its finitely many density moments through degree \(m\) tend to zero with its \(L^2(B_\sigma(0))\) norm. In fact the exact squared norm there is \((4\pi)^2\sum_{\ell}|\widehat{wP}_{\ell0}|^2\int_0^\sigma j_\ell(r)^2r^2\,dr\), with positive weights. The \((m+1)\)-by-\((m+1)\) Gram matrix
\[
 G_{ij}=\int_{-1}^1w(s)P_i(s)P_j(s)\,ds,\qquad 0\le i,j\le m ,
\]
for real Legendre polynomials is positive definite because \(w>0\) on an open interval. Subtract \(w\) times the unique polynomial of degree at most \(m\) that cancels all these moments. For fixed \(m\) its coefficients and its physical field on the other ball tend to zero with the initial approximation error. This proves arbitrary accuracy at the physical center with **exactly zero angular modes through \(m\)**, preserving the factor \(w\). In the polynomial case only finitely many harmonics remain. In local coordinates at \(x_0\), axial regular waves obey \(\|u\|_{X_{L_0}}\le C\|u\|_{L^2(B_M(x_0))}\). This follows by separating harmonics and \(j_\ell(r)=r^\ell(1+O_M(1/\ell))/(2\ell+1)!!\), with the summable geometric ratio \(L_0/M<1\). See also [the local-norm calculation](./2026-12-02-compact-nonspherical-double-walls-and-the-cost-of-local-plane-calibration.md). Thus this approximation preserves the norm that the exact nonlinear section requires.

### Physical incidence and the two complete traces

In local coordinates \(y=x-x_0\) the two functions in \(q_0(\lambda,y)\) are \(j_0(|y|)\) and \(j_3(|y|)P_3(\hat y\cdot d)\), with uniformly bounded continuous coefficients on the compact seed cylinder. Apply the preceding approximation independently to these two targets times \(e^{id\cdot x_0}\). Combine the two approximants with the seed coefficients, obtaining a continuous family of global densities \(g_\lambda\) satisfying the angular restrictions just proved. Choose \(t=t_m>0\) small, tending to zero, and use the global unnormalized incident field
\[
 t p(x)+(1-t)H[g_\lambda](x).
\]
After multiplication by \(e^{-id\cdot x_0}\) and translation into local coordinates this approaches \((1-t)q_0(\lambda,y)+t p(y)\) arbitrarily closely in \(X_{L_0}\), uniformly in \(\lambda\), for each fixed \(m,t\). Choose the error smaller both than \(t\) and than the positive margin preserving the two endpoint windings at this \(t\). The opposite nonzero windings force both real controls of the true section to vanish at one parameter \(\lambda_m\). The inner wall has zero trace by its physical outgoing Dirichlet solve and the full outer trace is zero by the converged section. Its nonzero scattered monopole in local coordinates persists from the seed. Divide the fields by \(t\), giving \(h_m=(1-t)g_{\lambda_m}/t\); all exact angular conditions persist. The corrected section's uniform small increments and its fixed residual analytic strip imply convergence of the walls to the seed spheres in each \(C^j\) as \(t_m\to0\).

The pure plane distinguishes those seed spheres: their radii \(b=a_0+2\pi\) satisfy \(|j_1(b)y_1(a_0)-j_1(a_0)y_1(b)|=(b-a_0)/(a_0^2 b^2)>0\), and the pure plane has a nonzero zonal coefficient of degree one in centered coordinates. Translation of both balls changes their far-field discrepancy by a unimodular angular phase. Continuity of exterior scattering on smooth normal graphs gives a uniform positive discrepancy on the nearby true pair. In particular \(h_m\ne0\). The physical rotation and dilation returning to prescribed \(k,d\) preserve harmonic degrees about the chosen origin.

It follows that the fixed-pair cutoff in (1) has no uniform bound in any neighborhood of this pair of separated analytic balls in the smooth topology, even with one common bounded housing and uniformly positive separation. The expansion origin in this construction is outside both balls and is the same for all \(m\).

## Angular cost and scope

If a smooth correction \(h\) with \(\Pi_{\le m}h=0\) matches any pair in a sufficiently small fixed neighborhood of those seed balls, then for each fixed \(s\ge0\)
\[
 \|h\|_{H^{-s}(S^2)}
 \ge c_{s,R}\frac{(m+1)!}{(m+2)^s(kR)^{m+1}} . \tag{3}
\]
Choose \(R\) so that the walls lie a fixed distance inside \(B_R(0)\). The pure plane's uniform positive far-field discrepancy and equality under \(\delta_d+h\) give a lower bound \(c>0\) for \(\sup_{B_R}|Hh|\). Indeed the map from any regular entire input to the far-field difference is bounded uniformly there by its \(B_R\) supremum, using interior elliptic estimates for its wall trace and uniform bounds of the exterior Dirichlet solver on those nearby normal graphs.

For \(|x|\le R\), the terms \((ik\omega\cdot x)^j/j!\) with \(j\le m\) of the plane Taylor series pair to zero with \(h\). Each degree-\(j\) polynomial has spherical \(H^s\) norm at most \((1+j(j+1))^{s/2}\) times its \(L^2\) norm. Summing the Taylor tail gives
\[
 \left\|e^{ik\omega\cdot x}-\sum_{j=0}^m(ik\omega\cdot x)^j/j!\right\|_{H^s_\omega}
 \le C_{s,R}(m+2)^s(kR)^{m+1}/(m+1)!.
\]
Duality gives (3). The same factorial lower bound without \((m+2)^s\) holds for \(\|h\|_{L^1}\), by the scalar Taylor remainder at real arguments. Hence agreement with the atom on successively longer complete coefficient blocks is compatible with exact mixed double walls; the angular corrections diverge in every fixed negative Sobolev norm. Equation (1) explains why they cannot all occur at the same fixed pair, even though the walls can converge smoothly to one fixed pair. A proof of uniqueness for a general prescribed pure plane still requires excluding the exact positive-weight kernel \((1-d\cdot\omega)\alpha=0\) in the matching space.
