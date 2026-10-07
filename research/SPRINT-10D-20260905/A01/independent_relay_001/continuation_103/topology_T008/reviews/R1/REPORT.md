# R1 independent first report — C103 / c018_topology/T008 / submission02

This report reviews only the frozen object identified below. I independently reconstructed its complete mathematical chain and found no substantive error or unsupported carrying implication. The conclusion is confined to the stated neighborhood of axisymmetric, equatorially symmetric walls, this incident family, and each prescribed compact positive-v interval. It is an informal nonauthor mathematical assessment, not a proof-service response, root adjudication, or resolution of general CB/SC uniqueness.

**Terminal verdict: PROVED**

## Binding, role, and exposure boundary

- STATEMENT.md SHA256: 2d172f44e5246e40fd13858af6837379fc17746941f7cc7d6b8c8cc739df6e25
- PROOF.md SHA256: 393cca65e83c6cb23b5f5fdaf1920232c855b553edfdcff01addcc69d7085d5f
- Exact script SHA256: e88ebca8b4592e91908ca0ff2c0480c9ed7a95ade57dbb2dc1383be3d9fcd7ab
- Exact output SHA256: e954e252881d84c619d8289171e1beaf9894944ac1b6c37ab04438a7d87770f0

All six entries in the supplied BINDING.json were checked for both byte count and SHA256. SOURCE_BINDING.json additionally binds BINDING.json itself. Byte-identical copies of the seven permitted inputs are in source_binding/. Line references below refer to the original PROOF.md, counting its first heading as line 1.

Role: R1, fresh NONAUTHOR, RH_MODE=AUDIT_RH. Requested launch settings: model gpt-6-astra, reasoning effort ultra, fork_context=false; backend UNKNOWN. The available reviewer tools do not independently attest the launch configuration. No alternate model or descendant was requested. I saw no peer report, verifier result, memory record, submission01, stage result, author workspace, or root note. EXPOSURE.md records the unavoidable labels in the user instruction and permitted packet.

## 1. Exact claim and physical domains

The claim has the order of quantifiers
\[
 \forall\,0<v_{\min}\le v_{\max}<\infty\quad
 \exists\,\delta>0\quad
 \forall(u,v,\chi,z,t,\rho_A,\rho_B)
\]
with the ranges and symmetry restrictions in STATEMENT.md, including every real z and \(0<t\le1\). It excludes an exact complete outer zero trace for the actual solution of the inner exterior Dirichlet problem. It does not assert a numerical delta or a uniform delta over all positive v.

For sufficiently small graph norms, \(A\Subset B\); the relevant actual fluid for the constructed solution is \(E_A=\mathbb R^3\setminus\overline A\). The annulus \(\Omega=B\setminus\overline A\) is part of that fluid. The total field
\[
 U_A=g+w_A,\qquad w_A=P_A[-g|_{\partial A}]
\]
has its whole inner trace zero by construction. A hypothetical whole outer trace zero makes \(U_A|_\Omega\) a Dirichlet Helmholtz eigenfunction, rather than an independently selectable shell field. Moreover, on the common exterior \(E_B\), outgoing uniqueness identifies \(w_A\) with \(P_B[-g|_{\partial B}]\). No value of the B-scattering field inside B is needed. The shell is used only as part of the A-fluid.

The regular modes and their translations solve the equation everywhere, including their displayed polar-coordinate origins. There is no singular point source at \(-ze_3\). Only the scattered field is required to be outgoing. These distinctions are respected throughout the proof.

## 2. Seed spectrum: complete angular enumeration and multiplicity

I checked Lemma 1, lines 46–115, algebraically.

The positive root T satisfies \(2T^2+15T+75=20\pi^2\). The elementary integral identities in the packet give \(3<\pi<22/7\), hence \(0<T<5\). The definitions imply
\[
 ab=T,\quad b-a=2\pi,\quad
 (a+b)^2=4(\pi^2+T)=(2T^2+35T+75)/5.
\]
Also \(b<22/7+27/7=7\), strictly. The stated polynomial-division identity for the upper bound on pi is correct.

The recurrence produces
\[
 j_\ell(r)=r^{-\ell-1}(A_\ell(r)\sin r+B_\ell(r)\cos r),\qquad
 y_\ell(r)=r^{-\ell-1}(-A_\ell(r)\cos r+B_\ell(r)\sin r).
\]
Since the phases at a and b coincide modulo \(2\pi\), direct subtraction gives exactly the determinant in line 78, with its stated sign. If the reductions modulo \(r^2-sr+p\) are \(A_0+A_1r\) and \(B_0+B_1r\), that determinant divided by \(b-a\) is \(A_1B_0-B_1A_0\).

The executable implements multiplication by r as \((c,d)\mapsto(-pd,c+sd)\), applies the radial recurrence, and substitutes the displayed relation for \(s^2\). This is the exact algebra required by the proof. Its reproduced rational coefficients agree with every Q in lines 84–91. In particular the unreduced
\[
 Q_3=225+105p+6p^2-15s^2
\]
vanishes on the stipulated relation. \(Q_1,Q_2\) are strictly positive; \(Q_4,Q_5\) are strictly negative. For \(Q_6\), its three positive terms are at most
\[
 p^2(819315+945630+147525)=1912470p^2,
\]
less than the negative quadratic coefficient \(3206385p^2\); the negative constant and linear terms only strengthen the strict inequality.

The calculation through degree 6 is not the higher-degree argument. For each \(\ell\ge7\), the integrated radial equation with both Dirichlet traces would give
\[
 0=\int_a^b \{r^2|f'|^2+[\ell(\ell+1)-r^2]|f|^2\}\,dr.
\]
Here the second coefficient is strictly positive, since \(r^2\le b^2<49<56\le\ell(\ell+1)\). Thus no nonzero such radial function exists. This covers the entire angular tail without approximation.

The Wronskian gives \(\phi_\ell'(a)=-a^{-2}\), including degrees 0 and 3, so those solutions are nonzero. One initial Dirichlet condition in the second-order radial ODE leaves one radial dimension. Complete spherical-harmonic decomposition therefore gives full three-dimensional multiplicity \(1+7=8\) at eigenvalue 1. It does not give a simple full-space eigenvalue. In the axisymmetric subspace only \(m=0\) remains: its even and odd dimensions are exactly one each. For comparison, the full-space equatorial parity dimensions are 5 even and 3 odd: at degree 3 reflection acts as \((-1)^{3+m}\). The proof uses only the axial dimensions, correctly.

## 3. Moving-shell compactness and symmetry

For Lemma 2, lines 117–144, the simultaneous radial pullback maps both complete boundary components to the fixed annulus and commutes with rotations and equatorial reflection. Its coefficients are the actual change-of-variables coefficients
\[
 J_n=\det D\Psi_n,\qquad
 A_n=J_nD\Psi_n^{-1}D\Psi_n^{-T}.
\]
They converge uniformly to 1 and I and have uniform ellipticity. Normalizing two physical eigenfunctions in one parity gives weighted pulled orthonormality and unit energy. Thus both pulled functions have bounded \(H_0^1\) norm.

Zero extension to a containing cube and the high-frequency sine-series estimate give strong L2 subsequences. The weights tending uniformly to 1 preserve orthonormality, rather than merely nonzero weak limits. Passing the weak equation to the limit gives two orthonormal axial seed functions in the same parity, contradicting the dimension just calculated. Symmetry and zero traces are closed in the relevant spaces.

This is upper semicontinuity of the multiplicity at the fixed eigenvalue. It does not assume persistence of either eigenvalue, a simple full-space spectrum, or a uniform higher-derivative bound on the graphs.

## 4. Actual forward operator, surface measures, and local normalization

For Lemma 3, lines 146–202, the area-vector formula is correct:
\[
 X(\omega)=r(\omega)\omega,\quad
 N_r=r^2\omega-r\nabla_Sr,\quad dS=|N_r|\,d\omega.
\]
Consequently the pulled single layer contains the scalar area factor \(|N_r|\), while the pulled double layer contains \(N_r\cdot\nabla_yG\). The normal and area are not held at their spherical values.

Let \(h=|\theta-\omega|\). C1 control gives comparability of \(|X(\theta)-X(\omega)|\) with \(ah\). Orthogonality of \(N_r(\omega)\) to the tangent image of \(dX(\omega)\) removes the first-order term of its normal numerator. The remainder, and the difference of that remainder from the sphere, are respectively \(O(h^2)\) and \(O(\|r-a\|_{C^2}h^2)\). Combining this with the gradient of G gives the stated \(O(\|r-a\|_{C^2}/h)\) difference bound for the double-layer kernel; the single-layer estimate has the same integrable majorant. Both Schur integrals are finite on the two-dimensional sphere. This yields full L2 operator-norm convergence, not convergence on finitely many harmonics.

With outward material normals the exterior double-layer jump has sign \(+1/2\). Independently differentiating the spherical addition formula in the source radius gives the exterior double-layer multiplier \(ia^2H_\ell(a)j_\ell'(a)\); the \(-i\) single-layer term adds \(a^2H_\ell(a)j_\ell(a)\). Their sum is precisely
\[
 \tau_\ell=ia^2H_\ell(a)[j_\ell'(a)-ij_\ell(a)].
\]
Neither factor vanishes on the positive real radius: the Hankel factor is nonzero by the real Wronskian, and the second factor would require simultaneous zero real Cauchy data for \(j_\ell\).

I checked the large-degree estimate needed for a bounded inverse. In the regular series the absolute successive ratio is
\(r^2/[2m(2\ell+2m+1)]\); in the irregular Frobenius series it is
\(r^2/[2m|2m-2\ell-1|]\). For integer \(\ell\ge1,m\ge1\),
\(m|2m-2\ell-1|\ge\ell\), so the latter also has a geometric bound \(R^2/(2\ell)\) on fixed positive compact radius intervals. Differentiation only introduces polynomial factors in m and \(\ell\), preserving the stated relative asymptotics. They imply
\[
 \tau_\ell=\frac{\ell}{2\ell+1}+O(\ell^{-1})\longrightarrow\frac12.
\]
Together with nonvanishing of each finite multiplier, this gives a positive infimum of \(|\tau_\ell|\). Small operator-norm perturbation gives the inverse on the full nearby L2 space by the usual Neumann argument.

The density is thereby fixed by the entire incident trace; no arbitrary Cauchy load has been introduced. The smooth-boundary layer jumps and classical Dirichlet solution interpretation supply the complete trace. Smooth boundary/data are used for each individual problem; no uniform estimates on their derivatives above order two are needed.

For outgoing uniqueness, the imaginary Green flux on an enclosing sphere is zero. Expanding the scattered solution in all outgoing harmonics makes this flux a sum of nonnegative squared coefficients, since \(r^2\operatorname{Im}(\overline{H_\ell}H_\ell')=1\). All coefficients vanish. Analytic continuation then propagates this through the connected exterior. This also fixes the solution represented by the combined field as the physical one.

At separated observations, convergence of the pulled incident in C1 gives convergence of its boundary right side in L2. Uniformly bounded inverses give convergence of densities. Bounded separated potential kernels and their convergence then give uniform observation convergence, including a moving outer graph. This proof uses no shell inverse.

In particular, multiplying an incident by a possibly diverging scalar does not itself enter an estimate: the inputs to the forward operators are the already normalized incidents. If those converge locally, their relevant local norms are bounded. No term of the form \(\|\rho\|/L_n\) is required. This is the essential interface used in the escape argument.

## 5. Both complete walls, constant phases, and actual infinity paths

For Lemma 4, lines 204–236, axial uniqueness forces axial U. Equatorial invariance of both complete walls implies that both parity components vanish on both walls and are shell eigenfunctions.

A real operator with at most one complex dimension in a parity sector has that sector spanned, when nonzero, by a real function: the real and imaginary parts of any vector are real eigenfunctions and cannot be independent. Thus each component has a constant complex phase in the shell. For the corresponding rotated imaginary part, the Helmholtz-to-harmonic extension \(e^s v(y)\) is harmonic in four variables. Its analyticity proves propagation of its zero set through the connected exterior. There is no propagation through the material.

For each fixed finite z, the regular translated source is \(O(|y|^{-1})\) at infinity, as is the actual scattered field. The constants may depend on that particular source; the argument requires no uniformity in a sequence of centers. Reflection preserves these bounds. Hence the two phase lines have the nonzero limits t and it along the actual exterior paths \((R,0,0)\) and \((R,0,\pi/2)\), respectively. They must be the real and purely imaginary lines.

Both paths eventually lie outside every bounded material. The phase conclusion is made separately at each positive t. It remains an exact closed property when subsequently passing to a limit with t approaching zero. No step divides by t or asserts that the t=0 field has these phases independently.

## 6. Both source-center escape signs and the backward coefficient

I recomputed the leading source terms in Lemma 5, lines 238–295. With \(R=|z|\), \(\sigma=\operatorname{sign}z\), the local expansions of the displaced radius and angle are valid with any fixed number of spatial derivatives. Using \(j_0=\sin r/r\) and
\[
 j_3=\cos r/r-6\sin r/r^2-15\cos r/r^3+15\sin r/r^4
\]
gives
\[
 q_z=\frac{\sigma e^{i\chi}}R
       (A_+e^{iy_3}+A_-e^{-2iz}e^{-iy_3})+O_{C^m(K)}(R^{-2}),
 \quad
 A_+=-\frac{H_0+i\zeta H_3}{2},\quad
 A_-=\frac{H_0-i\zeta H_3}{2}.
\]
For negative z, \(r=R-y_3+O(R^{-1})\), \(P_3=-1+O(R^{-2})\), and the prefactor is \(e^{iR}\). The coefficients are then \((H_0+i\zeta H_3)/2\) on \(e^{iy_3}\) and \(-(H_0-i\zeta H_3)/2\) on \(e^{2iR-iy_3}\). They agree with the same formula including \(\sigma=-1\). Neither the backward coefficient nor its phase has silently changed sides.

The exact Hankel expressions are
\[
 H_0=-ie^{ia}/a,\qquad
 H_3=e^{ia}(a^3-15a-i(15-6a^2))/a^4.
\]
Since \(a<5/6\), \(C=15-6a^2>0\). With \(D=a^3-15a\), the only zero of \(A_-\) is
\[
 \zeta_{\rm bad}=-ia^3/(C+iD),\qquad
 \operatorname{Im}\zeta_{\rm bad}=-a^3C/(C^2+D^2)<0.
\]
In particular
\[
 |A_-|=\tfrac12|H_3|\,|\zeta-\zeta_{\rm bad}|
       \ge\tfrac12|H_3|\,v_{\min}>0.
\]
The compact positive-v hypothesis supplies the stated uniform lower bound, while its finite upper bound controls the local error constants and subsequences.

For a hypothetical sequence with \(R_n\to\infty\), set
\(L_n=\max(t_n,(1-t_n)/R_n)\). The ratios \(\tau_n=t_n/L_n\) and
\(\eta_n=(1-t_n)/(R_nL_n)\) belong to [0,1] and have maximum 1. Subsequential convergence of these ratios, the compact source parameters, the unit phases and the sign gives
\[
 g_n/L_n\longrightarrow
 (\tau_*+\sigma_*e^{i\chi_*}\eta_*A_{+,*})p_+
 +\sigma_*e^{i\chi_*}\eta_*A_{-,*}\omega_*p_-.
\]
Here \(\omega_*=\lim e^{-2iz_n}\) has modulus one. The residual is \(O(\eta_n/R_n)\), so this statement remains valid when \(L_n\to0\). If \(\eta_*>0\), its backward coefficient is nonzero. If \(\eta_*=0\), then \(\tau_*=1\). Either way the limiting incident is nonzero.

Full local forward continuity, just established, transfers exact outer zeros to \(M_0f=0\). On a regular degree-\(\ell\) incident the physical spherical mismatch is
\[
 \Delta_\ell=j_\ell(b)-j_\ell(a)H_\ell(b)/H_\ell(a)
             =i\phi_\ell(b)/H_\ell(a).
\]
In the complete trace of \(c_+p_++c_-p_-\), degrees 1 and 2 have coefficients
\(3i\Delta_1(c_+-c_-)\) and \(-5\Delta_2(c_++c_-)\). Both multipliers are nonzero by the complete spectral calculation. Their necessary vanishing forces both c's to zero, a contradiction. Taking two necessary coefficients of a complete zero trace is legitimate and is not a finite-mode substitute for the scattering solution.

No comparison between the rate of graph convergence and R or \(L_n\) has entered.

## 7. Every regular moment and the bounded-center classification

With centers bounded, ordinary compact subsequences give a limiting incident and actual round mismatch zero. The measure in lines 305–306 is correct, including its factors and signs:
\[
 d\nu=(1-t_*)e^{i\chi_*-iz_*}e^{iz_*\mu}
       [-iH_0+\zeta_*H_3P_3(\mu)]\,d\mu/2+t_*\delta_1.
\]
Azimuthal integration of the complete plane expansion shows that a density \(P_3(\mu)\,d\mu/2\) yields \(i^3j_3P_3=-ij_3P_3\), verifying the source normalization. The point mass at \(\mu=1\) yields the coefficient-one forward plane; it has not been assigned an L2 density.

Finite variation and the factorial bounds for \(j_\ell\) justify the entire regular expansion and its fixed derivatives on compacts. The spherical exterior response gives the full mismatch coefficient
\((2\ell+1)i^\ell\Delta_\ell m_\ell\). The seed enumeration therefore imposes \(m_\ell=0\) for every degree other than 0 and 3, without truncation.

Legendre orthogonality shows that the density
\((m_0/2)P_0+(7m_3/2)P_3\) has exactly these moments. Polynomial approximation as proved in the packet then identifies integration against every continuous test function for the two finite complex measures. The shrinking continuous hat functions at 1 have vanishing integrals against either bounded density, but give t_* against the plane atom. Thus \(t_*=0\), including exclusion of a limit \(t_*=1\).

Testing the remaining continuous density difference against its own conjugate gives equality of the densities pointwise. The resulting relation
\(e^{iz_*\mu}P(\mu)=Q(\mu)\) has nonzero P and degree at most three on each polynomial side. Four derivatives yield
\((D+iz_*)^4P=0\). On polynomials of degree at most three this operator has diagonal \((iz_*)^4\) in the monomial basis. It is invertible if \(z_*\ne0\), a contradiction. Therefore \(z_*=0\).

This proves the exact bounded-center classification required for the limiting argument. No limited collection of translation moments is being substituted for it.

## 8. Final phase contradiction and endpoints

The exact identity
\[
 \phi_\ell=-iH_\ell(a)j_\ell+i j_\ell(a)H_\ell
\]
has the asserted sign. Its second term is outgoing and gives precisely the correction to the incident \(-iH_\ell(a)j_\ell\) on the inner sphere. Thus at \(t_*=z_*=0\) the actual limiting field is
\[
 U_0=e^{i\chi_*}\{\phi_0+(u_*+iv_*)\phi_3P_3\}.
\]
The outer trace vanishes by the complete seed calculation.

A fixed closed subannulus lies inside all sufficiently close moving shells and away from the inner boundary. Forward continuity passes the real-even and imaginary-odd properties of each positive-t member to \(U_0\) there. Since the two real radial modes are not identically zero on any open subannulus, their coefficients must satisfy
\[
 \sin\chi_*=0,\qquad
 u_*\cos\chi_*-v_*\sin\chi_*=0.
\]
The first equation gives \(\cos\chi_*=\pm1\); the second would then give \(u_*=0\), contrary to the closed lower bound \(u_*\ge2/25\).

The endpoint t=1 is covered in both possible subsequence regimes: for escaping centers the normalized incident is the forward plane, and for bounded centers the nonzero atom precludes round zero mismatch. The endpoint t=0 is deliberately outside the theorem and is a genuine auxiliary zero seed when z=0 and both graphs are round. The proof does not incorrectly exclude that endpoint. Limits approaching it from positive t are excluded by the phase contradiction, without a quantitative stability assertion.

Failure of the stated uniform delta would produce graph norms tending to zero with all the other quantified parameters admissible. The preceding exhaustive bounded/unbounded-center alternatives contradict that sequence. This proves the asserted uniformity in all real z and all \(0<t\le1\), for each prescribed compact positive-v interval.

## 9. Geometry, fixed k and d, and limitations

With delta chosen small enough for the fixed norm constants, both radii are positive and the gap remains strictly positive. The two disjoint radial collar cutoffs in lines 402–417 give a smooth global ray-preserving diffeomorphism: its radial derivative is positive, and it is the identity near zero and infinity. It sends each seed ball to the corresponding material and maps their full complements as well. Each material is diffeomorphic to a ball; each open exterior is diffeomorphic to the exterior of a ball and has the homotopy type of S2. Both are connected and simply connected; the boundaries are connected spheres. Strict nesting rules out shared walls.

Axial rotational invariance annihilates the transverse barycenter coordinates; equatorial reflection annihilates the axial one. This is the material volume barycenter, not a surface centroid or an imposed translation convention.

For \(x=Oy/k\), the normalized solution becomes \(U(kO^Tx)\), solves \((\Delta_x+k^2)U=0\), and has incident plane \(t e^{ikd\cdot x}\). Rotation and positive dilation preserve topology, both zero traces, and outgoingness with the restored wavenumber. At t=1 that plane has exactly the original coefficient one.

Scope limitations, all material to interpretation:

1. The exclusion is for axisymmetric, equatorially symmetric small C2 graphs around this particular resonant pair and for the exact incident family with no additional controls.
2. It is not an exclusion for arbitrary axisymmetric walls, general nested SC or CB pairs, nonnested pairs, or extra incident controls. The listed geometric properties are independently verified here; no unstated definition or theorem for the broader class acronyms is imported.
3. Delta may depend on the finite bounds on v and is not computed. No quantitative lower bound on the outer mismatch, uniform control as \(v_{\min}\downarrow0\) or \(v_{\max}\uparrow\infty\), or continuation-cost assertion follows.
4. The convergence used at separated observations is uniform for the needed kernels and fields. The phrase “all kernels are uniformly smooth” in line 193 must not be read as a uniform bound on every derivative in pulled source coordinates: those would differentiate arbitrarily high wall derivatives. Only bounded separated kernels, their convergence, and observation regularity are used. The displayed estimates supply what the argument needs without that stronger reading.
5. This review is not a formal proof, proof-service acceptance, or authorization to promote a wider project claim.

## 10. Errors, first unsupported implication, and reproduction

**Substantive errors identified:** none.

**First unsupported carrying implication:** none identified in the frozen theorem's stated scope. The source-coordinate smoothness wording noted above does not supply or require an additional carrying premise. I have neither changed the frozen proof nor introduced a new carrying repair.

The complete exact script was copied byte-identically into the new R1/reproduction_01 directory and executed there once. It returned exit code 0 and empty stderr. The generated output is byte-identical to the bound output. The source copy, generated file, full stdout, full stderr, precise executable/argument/working-directory record, UTC start and return times, and hashes are preserved there. The script evaluates rational polynomial identities for degrees 0 through 6 only; it neither solves a scattering problem nor validates the analytic part of this report.

For a further replay, create another new directory, copy the bound .mjs bytes into it, verify the source hash above, and run node on that copy. Its wx output mode intentionally rejects reuse of an existing output path. Compare the resulting output hash above. Do not execute the source_binding copy or the original frozen source in place.

The continuum arguments in sections 2–9 were reconstructed directly, including the analytic tail and both compactness alternatives; they are not conclusions inferred from the successful script.

All owned requests have returned. No reviewer or author descendants, memory requests, searches, verifier calls, formalization, or background jobs were created. Hidden/global queues remain UNKNOWN. This is the first report, frozen before any peer or verifier exposure.
