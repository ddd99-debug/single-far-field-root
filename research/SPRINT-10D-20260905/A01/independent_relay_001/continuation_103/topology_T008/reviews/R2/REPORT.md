# R2 independent first report — C103 / c018_topology/T008 / submission02

Terminal verdict: PROVED

This verdict is confined to the nearby mirror-wall exclusion theorem in the exact statement and proof identified below. I independently reconstructed its argument and found no mathematical gap that prevents this theorem from following. It is not a claim of general CB/SC uniqueness, a proof-service verdict, a Lean certificate, an author repair, or a root adjudication.

## 1. Exact object, role, and independence

- STATEMENT.md SHA256: `2d172f44e5246e40fd13858af6837379fc17746941f7cc7d6b8c8cc739df6e25`.
- PROOF.md SHA256: `393cca65e83c6cb23b5f5fdaf1920232c855b553edfdcff01addcc69d7085d5f`.
- DEPENDENCY_SCOPE.md SHA256: `dd290cb7d63981c8f4bd4fda150891603d913be34beb9bce7ce7140ea7cee5bb`.
- REVIEW_TASK.md SHA256: `8bf67772eace71a5ede58ed7e755b92111dcba4966ec5a824f8ee8e891e9ecea`.
- BINDING.json SHA256: `80266a42c7bb3ab5dbc5045d94ba755627311994569fca8341fdc8c307379e4a`.
- Exact executable SHA256: `e88ebca8b4592e91908ca0ff2c0480c9ed7a95ade57dbb2dc1383be3d9fcd7ab`.
- Exact output SHA256: `e954e252881d84c619d8289171e1beaf9894944ac1b6c37ab04438a7d87770f0`.

Role: R2, independent NONAUTHOR; audit only. Requested configuration: gpt-6-astra, reasoning effort ultra, fork_context=false, backend UNKNOWN. No descendant or other model was called. The current interface does not expose an independently checkable launch/model attestation; the requested configuration is recorded as requested, not as a measured backend fact. Hidden/global queues remain UNKNOWN.

Before this first report I read only the seven files in submission02, plus my own newly created R2 artifacts. I did not read memory, submission01, a stage result, separate author files, root notes, peer reports, verifier results, or historical verdicts. The supplied prompt and packet necessarily expose historical labels; EXPOSURE.md separates those labels from premises. The frozen packet was not edited.

## 2. Precise mathematical target and physical interpretation

Fix any finite interval 0<v_min<=v_max. The theorem concerns all u in [2/25,9/100], v in that interval, chi modulo 2pi, finite real z without a bound, and 0<t<=1, with the exact entire incident
g=(1-t)e^(-iz)q0(y+ze3)+t exp(iy3).
The inner and outer walls are smooth, real, axial, reflection-even radial graphs near the specified two concentric spheres. Only their C2 sizes are uniformly controlled. The conclusion is that the actual total field for the inner material cannot have a complete zero Dirichlet trace on the outer wall.

The field U is defined on E_A=R3\closure(A) by g plus the unique outgoing Dirichlet scattered field. U itself is not required to be outgoing. The incident has no extra adjustable boundary loads. A putative outer zero gives U=0 on both actual walls, so its shell restriction is a genuine Dirichlet eigenfunction of the actual shell. Moreover, on E_B this same U supplies the total field for the alternative obstacle B: its scattered part is outgoing, its trace on B is zero, and exterior uniqueness applies. This observation uses only U_A in its own fluid region and never extends a solution through its own material. Strict nesting provides the shell and the common exterior E_B. There is no shared exposed wall.

The theorem is local in wall geometry but uniform in all real centers and the stated compact source parameters. At t<1 it concerns an auxiliary incident; only t=1 is the original coefficient-one plane. This distinction is respected in the proof.

## 3. Independent reconstruction of the complete seed spectrum

Write p=ab=T and s=a+b. From the given definitions,
b-a=2pi, p=T, s^2=4pi^2+4T, and
2T^2+15T+75=20pi^2.
Eliminating pi^2 gives s^2=(2T^2+35T+75)/5.

The elementary integral bounds in Lemma 1 have the asserted signs. The alternating partial polynomial for (1+x^2)^(-1) ends in -x^14, and the positive remainder is x^16/(1+x^2), giving pi>3. The division identity for x^4(1-x)^4/(1+x^2) has quotient x^6-4x^5+5x^4-4x^2+4 and remainder -4; its integral gives 22/7-pi>0. Thus pi^2<10 and 0<T<5. Consequently
a=T/(sqrt(pi^2+T)+pi)>0,
a<5/6,
and b<22/7+27/7=7.
All inequalities needed for the tail and backward coefficient are strict.

For any l, substitution of the polynomial sine/cosine representations into
phi_l(b)=j_l(b)y_l(a)-y_l(b)j_l(a)
uses b-a=2pi and yields
[A_l(b)B_l(a)-B_l(b)A_l(a)]/(ab)^(l+1).
If A_l=A_l,0+A_l,1 r and B_l=B_l,0+B_l,1 r modulo r^2-sr+p, the numerator is
(b-a)(A_l,1 B_l,0-B_l,1 A_l,0).
This independently fixes the determinant sign.

The stated exact recurrence, reduced through l=6, gives Q0=Q3=0, Q1=1, Q2=9+3p and the displayed negative Q4 and Q5. I replayed the supplied exact rational recurrence only after inspecting its arithmetic and copying it byte-identically into a new R2 reproduction directory. The output agrees byte for byte by SHA256. The script computes these polynomial identities; it does not assume the signs or establish a scattering conclusion.

For Q6, its positive terms obey, for 0<p<5,
163863p^3+(189126/5)p^4+(5901/5)p^5
<=1912470p^2<3206385p^2.
The remaining constant and linear terms are strictly negative. Hence Q6<0. For l>=7 the radial equation, multiplied by r^2 conjugate(f) and integrated with both zero endpoints, gives
integral [r^2|f'|^2+(l(l+1)-r^2)|f|^2]=0.
Here l(l+1)-r^2>56-49>0 throughout (a,b), so there is no nonzero radial solution. This treats every higher degree analytically, not computationally.

The Wronskian j_l y_l'-j_l' y_l=r^(-2) gives phi_l'(a)=-a^(-2). Therefore the l=0 and l=3 radial solutions are nonzero, and each radial zero-at-a solution space is one-dimensional. Completeness of spherical harmonics then leaves precisely those two angular degrees at shell eigenvalue 1.

Multiplicity matters. The full three-dimensional complex eigenspace has dimension 1+7=8. For equatorial reflection, Y_lm transforms by (-1)^(l+m); its full even and odd dimensions here are respectively 5 and 3. Only the axisymmetric m=0 subspace has one even basis vector phi0 and one odd basis vector phi3 P3. The proof uses exactly this restricted multiplicity, never simple full-space eigenvalues.

## 4. Moving-domain multiplicity bound

The two smooth radial graphs can be connected by a radial shell pullback that commutes with axial rotations and S. For a sequence of graphs tending to zero in C2, this pullback tends to the identity in C2. The pulled weak equation has
J_n=det D Psi_n and A_n=J_n D Psi_n^(-1)D Psi_n^(-T).
These coefficients have uniform ellipticity, J_n tends uniformly to 1, and A_n tends uniformly to I.

If one fixed axial parity space had two independent eigenfunctions at eigenvalue 1 on arbitrarily close shells, choose two L2-orthonormal ones on each shell. Their pulled L2 orthogonality uses J_n, and their energy identity gives a uniform H0^1 bound. Zero extension into a containing cube and the sine-series tail estimate yield L2 compactness; this does not truncate the governing equation. A subsequence of both functions therefore has weak H0^1 and strong L2 limits. The limits remain trace-zero, axial, and of that same parity. Passing to the weak equation gives two orthonormal seed eigenfunctions of the same axial parity, contradicting section 3.

This is an upper bound on the dimension at the fixed eigenvalue 1. It neither assumes that a resonance persists nor solves an inverse problem for the shell. C2 convergence supplies the needed coefficients; no uniform bound on higher wall derivatives is used.

## 5. Actual outgoing forward operator and continuity

The source-surface parameterization is X(omega)=r(omega)omega. Its outward normal times area element, referred to d omega, is
N_r=r^2 omega-r grad_S r,
and its area Jacobian is J_r=|N_r|. Thus the pulled single-layer kernel is G(X(theta),X(omega))J_r(omega), and the pulled double-layer kernel is N_r(omega) dot grad_y G(X(theta),X(omega)). These are the actual normals and areas.

For C2-small graphs, chord distances are uniformly comparable to spherical chord distances. Orthogonality of N_r to the differential of X and the second-order Taylor remainder make the double-layer normal numerator O(|theta-omega|^2). Comparing it with the sphere gives O(||r-a||C2 |theta-omega|^2). Combining this with the differentiated fundamental solution and the corresponding distance comparison gives a kernel difference bounded by C||r-a||C2/|theta-omega|. The single-layer difference has the same integrable majorant. Its row and column integrals are uniformly bounded on S2, so the Schur/Cauchy-Schwarz estimate gives L2 operator-norm convergence. No angular-degree restriction is involved.

For density Y_lm on the sphere, the exterior single layer is i a^2 j_l(a)H_l(r)Y_lm and the exterior double layer is i a^2 j_l'(a)H_l(r)Y_lm. Therefore the full exterior trace of D-iS has eigenvalue
tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].
This verifies both the sign of the coupling and the sphere scaling. H_l(a) cannot vanish because j_l and y_l have nonzero Wronskian; j_l'(a)-i j_l(a) cannot vanish because both real factors would have to vanish, contrary to radial ODE uniqueness.

The large-order power series give
j_l(a)~a^l/(2l+1)!! and
y_l(a)~-(2l-1)!!a^(-l-1),
with derivative versions. In particular the leading real contribution to tau_l is l/(2l+1), and the remaining single-layer contribution tends to zero; hence tau_l tends to 1/2. The ratio estimate in the proof for the irregular series is valid: for positive integer m and l>=1, m|2l-2m+1|>=l. The regular series has the stated small successive ratios. Differentiating the convergent series retains the requisite large-order bounds. Nonzero finitely many initial eigenvalues and the nonzero limit make the spherical inverse bounded on the complete L2 space. Operator-norm perturbation gives a uniform nearby inverse.

The exterior jump is +1/2 with the outward material normal, consistent both with the flat kernel integral in the proof and the preceding exterior harmonic calculation. The solution constructed with density -T_r^(-1)(g composed with X) therefore has full trace -g and is outgoing. Its identification with P_A follows from exterior uniqueness: Green's imaginary flux vanishes for zero Dirichlet data; on a containing sphere the complete outgoing expansion and Im(conjugate(H_l)H_l')=r^(-2) make every outgoing coefficient zero. Analytic continuation on the connected exterior then gives zero everywhere. Smoothness in the open exterior and the usual trace interpretation of these smooth-surface layer potentials suffice here.

Most importantly, continuity is linear in the actual local incident. If f_n converges in C1 near the inner and observation surfaces, then its pulled boundary traces converge in L2, the uniformly bounded density inverses converge, and the separated layer potentials converge uniformly, including on moving outer graphs. One needs no bound on f_n at infinity. Thus the same argument applies to f_n=g_n/L_n even if L_n tends to zero, provided its local convergence has first been established. No small mismatch stability estimate and no shell inverse is asserted.

## 6. Physical parity phases and the two infinity paths

Axial invariance of g and A, together with exterior uniqueness, makes U axial. Reflection invariance of both walls makes U_e and U_o genuine solutions on the same connected exterior; each has zero trace on both complete walls. In the shell each belongs to the appropriate axial parity eigenspace from section 4.

The coefficients of the eigenproblem are real. A complex eigenspace of dimension at most one therefore makes every nonzero component a constant complex multiple of a real eigenfunction. This is valid even if the full shell eigenvalue is multiple. Multiplying by the inverse phase and taking an imaginary part gives a real Helmholtz solution vanishing on the shell. The function exp(s)v(y) is harmonic in four real variables whenever (Delta+1)v=0; harmonic analyticity and connectedness propagate the vanishing across E_A. This propagation stays within the actual fluid domain.

For each fixed finite z, the finite-order Bessel formulas centered at -ze3 give q_z=O(1/|y|). The physical scattered solution has the same decay by its outgoing Green representation on an enclosing sphere. Consequently
U_e=t cos(y3)+O(1/|y|) and U_o=i t sin(y3)+O(1/|y|).
The path (R,0,0) is eventually in E_A and gives the nonzero limit t for U_e. The distinct path (R,0,pi/2), also eventually in E_A, gives the nonzero limit it for U_o. Therefore neither component vanishes and their phase lines must be respectively the real and imaginary axes.

The order of limits is essential and is correct: t is positive and z finite for each individual member before R tends to infinity. Nothing here divides by a sequence t_n or supposes its error bound is uniform in n.

## 7. Both signs of source-center escape and normalization

For R=|z| and sigma=sign(z), on each fixed spatial compact,
r=R+sigma y3+O(R^(-1)),
r^(-1)=R^(-1)+O(R^(-2)),
and P3((y3+z)/r)=sigma+O(R^(-2)).
Taylor differentiation gives these statements in every fixed C^m compact norm. The formula
j3(r)=cos(r)/r-6sin(r)/r^2-15cos(r)/r^3+15sin(r)/r^4
has the asserted signs.

Combining j0 and j3 with the actual exp(-iz) translation phase yields
q_z=(sigma exp(i chi)/R)[A_+ exp(iy3)+A_- exp(-2iz)exp(-iy3)]+O(R^(-2)),
where A_+=-(H0+i zeta H3)/2 and A_-=(H0-i zeta H3)/2.
For z>0 these are the direct exponential coefficients of -iH0 sin r-i zeta H3 cos r. For z<0 the sign of P3 changes and exp(-iz)=exp(iR); the forward coefficient becomes -A_+, and the backward coefficient becomes -A_- exp(2iR). This is exactly the common sigma formula, with no lost sign.

Set C=15-6a^2>0 and D=a^3-15a. Then
H0=-i exp(ia)/a and H3=(D-iC)exp(ia)/a^4.
The sole backward cancellation value is
zeta_bad=-iH0/H3=-a^3(D+iC)/(C^2+D^2).
Its imaginary part is strictly negative. Since Im zeta>=v_min>0,
|A_-|=(|H3|/2)|zeta-zeta_bad|>=|H3|v_min/2>0.
This is a forced coefficient of the fixed physical source family, not an additional control.

For an escaping zero sequence put epsilon_n=1-t_n and
L_n=max(t_n,epsilon_n/R_n)>0.
Then tau_n=t_n/L_n and eta_n=epsilon_n/(R_n L_n) lie in [0,1] with maximum one. After passing to compact subsequences,
g_n/L_n tends locally in C^m to f=c_+p_++c_-p_-.
The remainder bound is C epsilon_n/(L_n R_n^2)=C eta_n/R_n, which tends to zero even if L_n tends to zero. If eta_*>0, the backward lower bound makes c_- nonzero. If eta_*=0, tau_*=1 and c_+=1. Hence f is nonzero, including possible cancellation in the forward coefficient.

Section 5 applies to precisely these normalized local inputs. Exact outer zeros then imply M0 f=0. For a regular spherical mode the complete round mismatch multiplier is
Delta_l=j_l(b)-j_l(a)H_l(b)/H_l(a)=i phi_l(b)/H_l(a).
The l=1 coefficient of M0 f is 3i Delta_1(c_+-c_-), and the l=2 coefficient is -5 Delta_2(c_++c_-). Both multipliers are nonzero by the full spectral calculation. Their vanishing would force c_+=c_-=0, a contradiction. Extracting two necessary coefficients of a known two-plane limiting input is legitimate; it does not replace the full physical field or its zero trace by a finite-mode model.

This disposes of every unbounded-center subsequence regardless of the relative rates of graph convergence, t_n, and R_n.

## 8. Bounded centers: all moments and the plane atom

For bounded centers, compactness of t in [0,1], u, v, and exp(i chi) gives a limiting incident with exact complete round mismatch zero. With azimuth integrated out, its finite complex Herglotz measure on [-1,1] is
(1-t_*)exp(i chi_*-iz_*)exp(iz_*mu)
[-iH0+zeta_*H3 P3(mu)]dmu/2+t_*delta_1.
The P3 sign is correct: i^3=-i in the full regular plane expansion. Translation multiplies the density by exp(iz_*mu), whereas the original fixed forward plane is the atom at mu=1.

Integrating the complete plane expansion gives regular coefficients
(2l+1)i^l m_l, with m_l=integral P_l dnu.
Finite total variation and factorial Bessel decay justify compact spatial convergence with fixed derivatives. Since Delta_l vanishes only for l=0,3, exact outer zero implies m_l=0 at every other degree.

The absolutely continuous measure with density m0/2+(7m3/2)P3 has exactly those moments. Their difference annihilates every polynomial. The Bernstein approximation estimate given in the proof indeed gives uniform density of polynomials in continuous functions; finite total variation passes this approximation inside the integrals. Thus the measures agree on all continuous tests.

Testing with h_j(mu)=max(0,1-j(1-mu)) isolates the atom: its bounded-density integrals tend to zero, while its delta_1 integral is one. Hence t_*=0. This does not assign an L2 density to the plane wave. Equality of the remaining continuous densities follows by testing against the complex conjugate of their difference.

After division by the nonzero constant exp(i chi_*-iz_*), this gives exp(iz_*mu)P(mu)=Q(mu), where P=-iH0+zeta_*H3 P3 is nonzero and both polynomial degrees are at most three. Differentiating four times gives (D+i z_*)^4P=0. On polynomials of degree at most three this operator is triangular with diagonal (i z_*)^4, so it is invertible for z_*!=0. Therefore z_*=0.

The classification concerns the limiting round zero, not arbitrary small-wall zero states. It proves exactly t_*=z_*=0; no previous seed classification or wall inverse is used.

## 9. Final contradiction, endpoints, and uniform quantifiers

If no uniform graph neighborhood existed for the fixed compact positive-v interval, there would be exact positive-t zeros with graph norms tending to zero. Section 7 makes their centers bounded after exclusion of every escaping subsequence. Section 8 then forces a limiting t_*=z_*=0.

The identity
phi_l=-iH_l(a)j_l+i j_l(a)H_l
has the correct sign. Its second term is the outgoing correction cancelling the first term at the inner sphere. Continuity on any fixed subannulus a+epsilon<r<b-epsilon gives the actual limiting field
exp(i chi_*)[phi0+(u_*+i v_*)phi3 P3].
For sufficiently large n this subannulus is inside every actual shell, so section 6 passes to the limit there. The nonzero real even function phi0 forces sin chi_*=0; the nonzero real odd function phi3 P3 forces u_* cos chi_*-v_* sin chi_*=0. These equations contradict u_*>=2/25>0.

All relevant endpoints are handled:

- t=1 is included: the source is exactly p, escape normalization has eta=0 and tau=1, and a bounded-center limit with t_*=1 is excluded by its atom.
- t=0 is deliberately excluded from the theorem. At t=z=0 the round auxiliary source really does produce the displayed two-wall seed field. The proof uses this as a possible limit and the positive-t phase obstruction to rule out approach; it does not claim the t=0 endpoint is impossible.
- The closed endpoints of the u and v intervals cause no issue. The strict positive lower bound for u supplies the final contradiction. Compactness and the prescribed positive-v bound give the uniform source estimates used above.
- chi lives on the compact unit circle, so no branch of its argument is needed.
- No quantitative radius delta is extracted. No assertion is made uniformly over all positive-v intervals at once.
- Only small C2 graph norm is uniform. Higher derivatives of individual smooth walls may be arbitrarily large, and |z| may be arbitrarily large.

## 10. Geometry, original coordinates, and limitations

Choose the final graph neighborhood small enough that its C2 norm controls the needed sup norms and that both radii remain positive. The stated margins delta<a/4 and delta<(b-a)/4 ensure a strict radial gap (using a harmless norm-equivalence constant if the fixed C2 norm is not normalized to dominate the sup norm with constant one). The available freedom to shrink delta also makes the collar map
Psi(r theta)=[r+eta_a(r)rho_A(theta)+eta_b(r)rho_B(theta)]theta
strictly increasing in r. It is smooth, is the identity near the origin and outside a large ball, and preserves each radial direction. Its global inverse is therefore smooth. It maps each round ball, its complete boundary, and its complete exterior to the corresponding actual material, boundary, and exterior.

Both materials are connected and simply connected; each exterior is connected and simply connected since the exterior of a ball retracts onto S2. Both boundaries are spheres. The strict gap gives distinct strictly nested materials with no common wall. Axial invariance annihilates the first two barycenter coordinates, and reflection symmetry annihilates the third. This is the volume barycenter, not an imposed parameter center.

For y=k O^T x, Delta_x U(k O^T x)=k^2 Delta_y U and exp(iy3)=exp(ik d dot x). The linear similarity preserves topology, both complete zero traces, and barycenter zero. Outgoing radial asymptotics at unit frequency become outgoing asymptotics at k. Thus the original fixed k>0,d in S2 are restored correctly.

The packet states its geometric membership labels SC and CB but does not supply independent historical definitions of those acronyms. I certify the explicit geometric properties just reconstructed and the standalone exclusion theorem. I did not infer additional global class restrictions from unseen project files. There is no conclusion of general uniqueness, a complete classification of nonsymmetric obstacles, a positive-t state construction, or a quantitative continuation cost.

## 11. Errors, gaps, dependencies, and execution boundary

Literal mathematical errors found that affect the theorem: none.
First unsupported implication in the carrying argument: none found.
Missing external mathematical premise requiring a literature query: none found.
Carrying repair authored by R2: none.
Frozen source edits: none.

The proof uses the elementary complete spherical-wave expansion, Bessel recurrence and Wronskian, smooth-surface layer traces, energy identities, Hilbert compactness, harmonic analyticity, and elementary finite-measure approximation. Their relevant signs, normalizations, domains, uniform bounds, and applications have been checked above. No previous verdict, hidden shell inverse, freely chosen two-phase field, numerical residual, or finite scattering computation is a premise.

There are two nonmathematical limits to this report: the actual model launch parameters are not independently attested by the available interface, and historical SC/CB nomenclature was not checked against forbidden external project state. Neither is being represented as a mathematical proof-service failure or as a counterexample.

The exact script was run once under Node v24.21.0, from R2/reproduction_001, with exit code 0. It reproduced the source and output hashes above. EXACT_COMMAND.ps1 and EXECUTION_RECORDS_01.json retain the command and full return. Its mathematical scope is only the finite symbolic recurrence through l=6; the tail and PDE proof were audited analytically.

This is the first report and is to be frozen as written. No verifier, Lean, external search, model descendant, Goal/Git/GitHub/archive/config/service/account/database operation, installation, numerical scattering scan, MFS, collocation, or optimization was performed. No request owned by this reviewer remains running or pending. Other contexts and hidden/global queues are UNKNOWN. Return this report to the lead for its separate workflow; do not infer acceptance for later changed bytes.

