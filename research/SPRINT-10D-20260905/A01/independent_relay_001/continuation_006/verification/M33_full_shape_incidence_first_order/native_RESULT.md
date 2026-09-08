# Independent verification of the complete complementary R/C/S packet

Terminal scoped verdict: **PROVED**.

Run: `20260908T184641Z_06546b8c20ae`. RH_MODE = `AUDIT_RH`.
Allowed history: submitted full packet, its current input artifact, installed arithmetic semantics, and independently retrieved primary sources. Mathematical roles inherit the required `gpt-6-astra` / `ultra` policy.

## Statement, hypotheses and scope

The exact target and supplied proof are preserved in [prompt.md](prompt.md). This report accepts all three submitted scoped conclusions: the constant-phase full-spectrum obstruction R (including R'), the genuinely complex first-order construction C, and the exact local real standing-wave control S, with their stated scaling and geometry.

R retains a>0, positive integer n and b=a+n*pi for the radial base, and the stipulated physical constant-phase real-angular two-sphere assumptions for R'. The unit phase, real harmonic, finite-degree entire incident part and complete boundary traces are kept. C uses the exact roots in the two submitted rational intervals, the complex dipole base and the full coefficient-one plane-minus-base incidence derivative. S uses the real cosine interpolation near pi and 2*pi. All shape parameters are real, and all local-domain conclusions are restricted to sufficiently small parameters.

No critical errors or gaps were detected. First unsupported or false line within this scope: **none**. No new assumption or proof repair was needed. Outside this scope, the first open implication is from C's common first derivative to an exact nonlinear equal-data family; that implication and any continuation to epsilon=1 remain unproved. The original single-plane problem is unresolved.

## Dependencies and evidence

The mathematical audit uses the actual written deductions, the replayed finite ball-arithmetic certificate, the applicable primary shape-derivative theorem, the exact spherical-function formulas, exterior uniqueness and the standard analytic implicit-function theorem. Independent review agreement is not a proof premise. The complete dependency graph is [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd).

The finite replay exited zero with Python 3.12.14, python-flint 0.7.1 and FLINT 3.2.0, at 768-bit precision. The entire output equals the submitted JSON, including all 128 row-bound strings. Each root bracket has exact width 1/(1000*2^320); the finite tail constant is approximately 4.4102898739e-273, strictly below 10^-200 by exact rational arithmetic. Approximate values here describe the certificate; the rigorous inequalities use its exact rational/ball data.

[Finite audit](certificate_audit/RESULT.md), [replayed certificate](certificate_audit/replayed_certificate.json), [exact artifact comparison](certificate_audit/artifact_comparison.json), [raw stdout](certificate_audit/replay_stdout.log), [raw stderr](certificate_audit/replay_stderr.log), and [execution metadata](certificate_audit/replay_metadata.json) are retained. The finite result is only one premise of the infinite C proof.

[Independent R/S/topology audit](radial_topology_audit/RESULT.md) and its 24 [ordered checks](radial_topology_audit/ordered_checks.json) reconstruct those dependencies separately. The root's complete checks appear below and all machine records are preserved in [memory_snapshot](memory_snapshot).

## Sequential deductions

### Statement: hypotheses and verification boundary

- **R**: a>0, n positive integer, b=a+n*pi, real smooth shape velocities, incident derivative full coefficient-one plane minus j0. General base gamma F_L Y with |gamma|=1, nonzero real harmonic Y and real radial F_L vanishing at both spheres with nonzero radial derivatives; entire incident degree L only and common physical total field.
- **C**: a,b are exact isolated positive roots of sin r-r cos r in the specified rational intervals; complex degree-one Psi; real small epsilon; entire incident (1-epsilon)U0+epsilon exp(ix_z); finite rigorous certificate plus infinite proof.
- **S**: Real incident interpolation (1-epsilon)j0+epsilon cos(x dot d); local graphs near pi,2pi.
- **scaling**: Every fixed k>0 and direction d, with spatial rescaling; no endpoint continuation, no nonlinear equality in C, no original global claim.

### C Section 1: entire base, radii and physical statement

- The identity integral_S2 omega exp(ix·omega) dω = 4π i j1(r) theta gives the exact stated Herglotz density and its entire extension.
- At a positive root of g(r)=sin r-r cos r, j1=g/r² and j1'=g'/r²=sin r/r. The certificate brackets lie away from zeros of sin; simplicity follows from the fixed derivative signs.
- Zero scattered fields solve the full boundary problem for both spheres; physical exterior uniqueness applies even at interior Dirichlet eigenvalues.
- Rotation of the whole complex base and shape functions, followed by x↦kx, gives any direction and divides radii/physical velocities by k. Endpoint coefficient is exactly one, with no claim of reaching it.

### C Section 2: physical linearized boundary equation

- At the base sphere the outward obstacle normal is radial, so differentiating the full Dirichlet trace gives W=-κ_R f_R Ψ.
- The incident derivative is exp(ix_z)-U0, so W=exp(ix_z)+V-U0; V alone must be outgoing.
- Since U0 vanishes at both full spheres, constructing W_p=exp(ix_z)+V with the target trace is sufficient.
- Uniqueness identifies the constructed common outgoing V with each derivative. Source applicability and all-Cm topology are deferred to the explicit cited-source/addendum check.

### C Section 3: angular ansatz and exact infinite commutator

- Q_l e^(2iφ)=(theta_x+i theta_y)^2 P_l''(t) is a smooth degree-l harmonic; the associated Legendre convention has positive order-two sign.
- Legendre telescoping gives the stated lower triangular expansion; l=2 gives 2P0-2P2 and the general top coefficient is -l(l-1).
- For absolutely convergent coefficients (established later), the coefficient map is exactly (BY)_j=-j(j-1)Y_j+2(2j+1)Σ_(l>j, parity)Y_l.
- At a, X=conj(BY)-p(a). At b, conjugating p(b)+τX=conj(BτY) gives BτY-conj(τ)BY=d(b)-conj(τ)d(a). No conjugation or incident normalization is lost.
- W0=conj(W2) is only a sufficient phase equation here; polar divisibility is checked separately in Section 8.

### C Section 4: tail-sum reduction and low-degree equations

- Writing e_j=τ_j-conj(τ_(j-2)), the coefficient of S_j in L_(j-2)-L_j is e_j+d_j*δ_j+d_(j-2)*δ_(j-2).
- The coefficient of S_(j-2) is -d_(j-2)*δ_(j-2), and that of S_(j+2) is -(1+d_j*)δ_j. Thus (4.5) is the exact residual identity.
- For j=2,3 the absent S0,S1 terms have identically zero coefficients; residual rows L0,L1 remain included.
- Nonzero e_j and L_j→0 are genuine deferred obligations, respectively supplied by certificate/tail bounds and Section 7 decay. The reduction alone is not treated as invertibility or boundary solvability.

### C Section 5: all-order Hankel and infinite-tail inequalities

- Writing m=l-p+1, the ratio inequality in (5.2) reduces to (2m-1)(l+m)-m(l+1)=(m-1)(l+2m)≥0, valid for every 1≤p≤l. The positive leading coefficient is D_l², and summing the resulting exponential majorant gives (5.1), including l=0 under (-1)!!=1.
- The integral in (5.3) gives 2^(2l+1)(l!)²/(2l+1)! for the weight integral; the resulting coefficient is exactly 1/(2l+1)!!. No large-order restriction is needed.
- The ratio |τ_j|/|τ_(j-2)| is at most q² exp(b²/(j+1)+a²/(j-1)); q<3/5, a<5, b<8 give the stated uniform j≥128 bound once the finite exponential check is certified.
- Using |τ_(j-2)|≥q^(j-1)exp(-a²/(j-1)) and the ratio <3/4 gives |e_j|>q^(j-1)/5.
- From Im(h_b conj(h_a))/|h_a|² and real j,y, the two terms in (5.6) are bounded respectively by q^(l+1)H_l* and q^(3l+2)H_l* exp(64/(l+1)). The loose coefficient 8 is valid for l≥126.
- Dividing by e_j gives 40q²H_j*<15H_j* and 40H_(j-2)*. The row sum is (1+2d_j*)|δ_j/e_j|+2d_(j-2)*|δ_(j-2)/e_j|.
- Since d_j*≤j/4 and H_j*≤H_(j-2)* in this range, (5.8) is bounded by (27.5j-25)H_(j-2)*≤30jH_(j-2)*. The ratio (5.9) also proves monotone decay of jH_(j-2)* for j≥130.

### C Section 6: finite certificate to infinite Neumann inverse

- Two parity blocks have 64 indices each. On l∞, H0 is their finite direct sum with identity, so the inverse norm is the maximum of the two finite inverse norms and 1.
- For j≥130 the tail row bound decreases and is ≤30·130·H128*. The only finite-to-tail entries are in rows 128,129, bounded by 495H128* and 498.75H129*, each <3900H128*.
- Thus the stated operator difference bound includes every cross-boundary matrix entry. H and H0 are bounded on l∞; the finite-row denominators are nonzero and the tail is uniformly close to I.
- The certified inverse bound <1000 gives perturbation norm <10^-197 and a convergent Banach-space Neumann inverse with norm <2000. The certificate is not used to infer an unproved infinite inverse.

### C Section 7: forcing decay, solution decay and coefficient sums

- For j≥128, (5.1),(5.3) imply |R_j|≤(3/2)8^j/(2j+1)!!, and the same estimate at j-2. Since a/b>1/2 and |e_j|>q^(j-1)/5, their difference divided by e_j is bounded by C16^j/(2j-3)!! with fixed C. This verifies the displayed forcing bound directly from the provided estimates.
- The ratio of consecutive terms of 16^j/(2j-3)!! tends to zero. The same holds for jH_(j-2)*. Each row of HS=q yields S_j=q_j-((H-I)S)_j and (7.2), so boundedness plus tail smallness implies supergeometric decay.
- Y_j=S_j-S_(j+2) decays supergeometrically and telescopes absolutely to S_j. Polynomial factors and same-parity tail sums preserve this decay, hence BY and X=conj(BY)-p(a) do too.
- Each fixed derivative of P_l on a compact complex t-set is at most geometric in l, as its finite coefficient formula shows. Both K_a and K_b are entire; the extra τ_l factor is geometrically decreasing.

### C Section 7: spatial convergence, outgoing identification, restoration of all rows

- On each a≤r≤M, (5.1) bounds h_l(r)/h_l(a) by (a/r)^(l+1)exp(M²/(l+1)); recurrence gives fixed radial derivatives with at most polynomial factors and finitely many harmless low-order exceptions.
- Writing the order-two modes as (theta_x+i theta_y)^2 P_l''(theta_z) removes azimuth-coordinate singularities before applying angular derivatives. Supergeometric coefficient decay therefore gives convergence of all spatial derivatives up to r=a and termwise Helmholtz.
- The unique outgoing exterior Dirichlet solution for the resulting smooth trace on r=a has spherical modal coefficients X_l/h_l(a),Y_l/h_l(a), because each radial mode is the outgoing h_l and h_l(a)≠0. Coefficient equality identifies it with (3.1) on compact spheres. This does not assume the constructed infinite sum is already radiating.
- All terms in L_j tend to zero: τ is bounded and decreases, Y tails and jY_j decay, and R_j decays. Formula (4.5) then makes each parity residual a constant with limit zero, proving rows 0 and 1 as well as every higher row.

### C Section 8: global analytic real velocities and polar divisibility

- Let z=theta_x+i theta_y. The trace is |z|²conj(K_i)+z²K_i = z(conj(zK_i)+zK_i)=2z Re(zK_i), exactly (8.1).
- f_i=-2Re(zK_i(theta_z))/κ_i is real analytic on the sphere, since κ_i is nonzero real and K_i entire. At both poles z=0 it vanishes; no division by z is used.
- The m=0 trace equals (theta_x²+theta_y²)conj(K_i), so its second-order polar vanishing and the full boundary equation hold in smooth coordinates.

### C Sections 9–11: physical conclusion, scope and reproducibility

- For small |epsilon|, R+epsilon f_R stays positive and (b-a)+epsilon(f_b-f_a)>0 uniformly. The analytic radial embeddings give smooth bounded star-shaped balls and connected exteriors.
- W=exp(ix_z)+V-U0 has the exact incident derivative for the interpolating path and satisfies both complete boundary equations. Exterior uniqueness plus the checked shape theorem identifies the common scattered derivative V.
- For the additive incident path, W_p differs from W by U0 and the normal derivative differs by κ_iΨ; the text correctly prevents conflation in second-order work.
- All-Cm first-order equality is delegated to the submitted topology addendum check, not inferred directly from pointwise or finite-mode convergence. The author expressly leaves all nonlinear equality and endpoint continuation unproved.
- Reproduction uses only the installed interpreter and exact rational/ball arithmetic; no NumPy premise enters the infinite proof.

### RADIAL_FIRST_ORDER_OBSTRUCTION_V2 Sections 1–2: complete shape problem and common radial base

- Real smooth normal deformation gives the negative normal speed times the full base total normal derivative. Tangential terms vanish because the base trace is identically zero.
- Far-field derivative equality and Rellich identify V_a,V_b on r>b; V=V_a extends the same outgoing solution down to a. Conversely, complete boundary data identify each physical derivative by exterior uniqueness.
- j0-j0(R)h0/h0(R)=exp(-iR)sin(r-R)/r. At b=a+nπ both sign changes cancel, so the physical total fields coincide. The derivatives are gamma/a and (-1)^n gamma/b.
- Dividing the complete real-velocity trace by gamma implies vanishing imaginary trace. No radiation assertion is made about an imaginary part.

### RADIAL_FIRST_ORDER_OBSTRUCTION_V2 Section 3: modal reality constraint and finite resonance set

- In a real harmonic basis, Im[(β+η)j+iηy]=(Im β+Im η)j+(Re η)y. This gives precisely the two by two system (3.2).
- At determinant D_l≠0, Re η=0 and Im η=-Im β, so c=-i gamma Im(b/gamma)=-(b-gamma² conj(b))/2 using |gamma|=1.
- When D_l=0, a nonzero radial Helmholtz solution vanishes at both endpoints. Integration by parts yields the displayed energy identity. The derivative integral is strictly positive, forcing l(l+1)<b².
- Therefore only finitely many degrees may evade the coefficient constraint; angular multiplicities are also finite. Annular resonances are permitted rather than assumed absent.

### RADIAL_FIRST_ORDER_OBSTRUCTION_V2 Section 4: full plane coefficients and distribution contradiction

- The real orthonormal harmonic plane coefficients are b_lm=4π i^l Y_lm(d), outside finitely many base degrees.
- Multiplication of the forced c_lm by (-i)^(l+1) gives 2πi[1-gamma²(-1)^l]Y_lm(d), the coefficients of 2πi(delta_d-gamma² delta_-d).
- The exceptional finite degrees form a smooth finite harmonic sum. Since d and -d are distinct and both Dirac coefficients are nonzero, no smooth physical far field can have these coefficients.
- The alternative pole-axis L² check has magnitudes sqrt(4π(2l+1)) times the two parity weights |sin a|,|cos a| for gamma=exp(-ia); at least one produces divergent squared coefficients.
- At physical k, h_l(kr) contributes (-i)^(l+1)/k to the far-field coefficient, giving exactly 2πi/k.

### RADIAL_FIRST_ORDER_OBSTRUCTION_V2 Section 5: general constant-phase real-angular bases

- The normal derivatives are gamma times real numbers times real Y, so real velocities imply the necessary reality condition on the entire sphere, including zeros of Y, without division.
- The degree-L restriction on the entire incident field makes subtraction from the plane affect only finitely many coefficients. The remaining modal and Dirac arguments apply to every unit gamma.
- Nonzero Y and the physical-base assumptions preserve the theorem's intended class. Nonzero radial derivatives are stronger than needed for the necessary reality contradiction, not evidence of a missing sufficiency argument.
- For the optional L² proof gamma=exp(-i alpha) gives |sin alpha|,|cos alpha|, exactly as clarified in radial V2. No step extends this result to the genuinely complex Psi of C.

### RADIAL_FIRST_ORDER_OBSTRUCTION_V2 Section 6: exact local standing-wave control S

- At R=π,2π, j0(R)=0 and j0'(R)=(-1)^(R/π)/R≠0. The incident field is real analytic and real-valued for real epsilon and theta.
- The parameter-dependent analytic implicit-function theorem gives unique analytic r_R(epsilon,theta) near each base radius. Compactness and uniqueness provide a uniform parameter interval and global patching on S².
- Uniform closeness preserves positivity, strict nesting, smooth radial embeddings, bounded balls and connected exteriors.
- The entire Helmholtz field itself vanishes on each constructed full boundary. The identically zero outgoing scattered solution is the unique physical scattered field, so far fields agree exactly for the local real family.
- Differentiation gives f_R=-(cos(R theta·d)-j0(R))/j0'(R). This is the standing-wave direction and does not establish the complex plane endpoint.

### FAR_FIELD_TOPOLOGY_ADDENDUM: fixed-domain derivative and moving incident data

- A real analytic normal speed has a compactly supported ambient C² extension. A fixed enclosing sphere and collar can lie outside the extension support and inside the variational truncation sphere.
- Kirsch's fixed-domain H¹ convergence therefore equals ordinary Eulerian convergence on that collar, where the pullback and deformation correction are both identity/zero.
- The variational right-hand side depends linearly on the incident field; for v0+epsilon w the fixed-incident derivative is supplemented by the scattering response to w, which varies continuously with the deformed operator. Hence the scattered quotient remainder E_epsilon tends to zero in H¹ on the fixed collar.
- The smooth Herglotz density in C and radial density in R satisfy the incident regularity needed by the same linear variational proof. No theorem for a plane density is misidentified as a theorem directly quoted for arbitrary data.

### FAR_FIELD_TOPOLOGY_ADDENDUM: trace, exterior DtN, Green kernel and all Cm norms

- The fixed trace φ_epsilon tends to zero in H^(1/2)(Σ). E_epsilon is genuinely outgoing outside Σ, so its Neumann trace equals the bounded exterior DtN map applied to φ_epsilon.
- The exterior Dirichlet problem has no interior-eigenvalue exception. On a sphere the exact multipliers k h_l'(kR)/h_l(kR) grow only O(l), yielding the stated Sobolev mapping.
- The outward obstacle normal convention gives E∞=(1/4π)∫[φ ∂ν exp(-ik xhat·y)-(Tφ)exp(-ik xhat·y)]. The sign and normalization match the outgoing Green representation.
- For any fixed m, all direction derivatives of these kernels have uniformly bounded relevant Sobolev norms on the compact direction sphere. Duality bounds every chart derivative by C_m||φ||_(H1/2).
- Subtracting the two convergent quotients with the same V∞ and zero base scattered fields gives o(|epsilon|) in every fixed C^m. Constants need not be uniform in m for C∞ convergence.

### SOURCE_AUDIT.md and SOURCE_ACCESS_SUPPLEMENT.md: source scope and operational claims

- Actual primary DLMF formulas and Kirsch's theorem/proof were independently read, rather than accepting the author's source notes or any old verdict.
- Fresh Kirsch retrieval returned HTTP 200, 596291 bytes, and SHA256 626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34, agreeing with the submitted supplement. Relevant printed pages and theorem formula images were independently inspected.
- Author-specific historical failed/successful access chronology is not imported as a mathematical premise. A fresh renderer import failure in this audit was preserved and overcome with installed Poppler; no missing evidence remains for the cited theorem.
- Source claims are limited correctly: no cited source proves the new coupled inverse, a nonlinear equal-data family, or continuation to epsilon=1.

### Full-packet final dependency reconciliation

- All forward obligations in C Sections 1–6 are discharged: exact simple roots and finite e_j/inverse by replay; tail e_j and full H inverse by Sections 5–6; telescoping and low rows by Section 7; physical shape differentiability and all Cm norms by the primary source and addendum.
- The reconstructed certificate code matches the submitted artifact after line-ending/terminal-newline normalization, and the entire replayed JSON equals the submitted JSON, as recorded in certificate_audit/artifact_comparison.json.
- All R, R', C and S dependencies were reconstructed, including arbitrary unit gamma, finite annular resonances, the outgoing Poisson identification, full polar compatibility and the incident coefficient-one plane-minus-base normalization.
- There is no first unsupported implication within the declared scope. The later passage from C's first-order equality to exact nonlinear equality and any continuation to epsilon=1 remains outside this theorem and unproved.
- No source or target was repaired or enlarged; no global/canonical mathematical claim or Goal status was changed.

## Reference checks

### C Sections 5,7,11; radial Sections 2–4,7; SOURCE_AUDIT: DLMF identities

j_l(z)^2+y_l(z)^2=Σ_(m=0)^l (2m)!(l+m)!/[2^(2m)(m!)²(l-m)!] z^(-2m-2); exact j0,j1,y0,y1, outgoing h_l=j_l+i y_l and recurrences; h_l(z)~i^(-l-1)e^(iz)/z.

Search returned unrelated or only asymptotic results (1309.2209, 2012.08376, 1611.00304, 1104.4326, 1704.01791); none is the cited exact finite identity or a substitute for it.

DLMF symbols are spherical unmodified Bessel functions, integer nonnegative order and nonzero argument. On positive real z they are real j_l,y_l, so their sum of squares equals |j_l+i y_l|². DLMF 10.49.17 supplies exactly the coefficient and 10.49.18 supplies the finite sum. 10.51.2 has the used derivative identity for l≥1; l=0 is an explicit finite exception. Large-radius convention matches (-i)^(l+1).

All uniform estimates and the finite-to-infinite inverse were independently derived in statement checks; they are not asserted as DLMF theorems.

- [Primary source 1](https://dlmf.nist.gov/10.49.E17)
- [Primary source 2](https://dlmf.nist.gov/10.49.E18)
- [Primary source 3](https://dlmf.nist.gov/10.49.E3)
- [Primary source 4](https://dlmf.nist.gov/10.49.E5)
- [Primary source 5](https://dlmf.nist.gov/10.49.E6)
- [Primary source 6](https://dlmf.nist.gov/10.51)
- [Primary source 7](https://dlmf.nist.gov/10.52.E4)
- [Primary source 8](https://dlmf.nist.gov/10.47)

### Theorem C §6: Acb verified inverse semantics

Inspected installed inv docstring, then the exact python-flint 0.7.1 source: inv defaults nonstop=False and calls acb_mat_inv; a zero return raises ZeroDivisionError. Exact FLINT 3.2.0 primary docs state that success guarantees invertibility and encloses the exact inverse. The routine does not discard input radii. Root-box arithmetic conservatively contains every corresponding exact matrix, so success and row bounds validate the claimed finite premise for the true roots, including correlations. Early incorrect URL tag v0.7.1 failed; correct tag 0.7.1 succeeded.

- [Primary source 1](https://github.com/flintlib/python-flint/blob/0.7.1/src/flint/types/acb_mat.pyx)
- [Primary source 2](https://github.com/flintlib/flint/blob/v3.2.0/doc/source/acb_mat.rst)

### RADIAL V2 §1; complex manuscript §2; FAR_FIELD_TOPOLOGY_ADDENDUM

Kirsch (1993), Theorem 2.1, The domain derivative and two applications in inverse scattering theory: For a bounded sound-soft obstacle in R^2 or R^3 with C^2 boundary, real C^2 deformation A, and fixed plane-wave incident field, the far-field map is Frechet differentiable with domain derivative given by the far field of the unique outgoing solution u' of the homogeneous exterior Helmholtz equation satisfying the complete boundary trace u'=-(A dot nu) partial_nu u_0. The fixed-domain material difference quotient converges in H^1 and its Eulerian correction gives u'.

The returned papers include 2D phaseless two-layer Dirichlet and rough-surface Neumann results, not the stated Kirsch 1993 theorem. These were not treated as matches or used as premises.

Theorem 2.1 assumes C2 obstacle boundary and a real C2 vector deformation, fixes k and a plane incident wave, and identifies the far-field derivative with the outgoing solution u'=-(A·nu)partial_nu u0. The proof treats N=3, uses the exterior DtN operator on a fixed sphere, derives H1 material-quotient convergence, and corrects by A·grad u0. Its statement gives uniform far-field convergence. The packet derives varying incidence and all Cm norms from the same linear variational problem and smooth fixed-sphere kernel; those extensions have been checked separately. Lemma 2.2's later injectivity assumptions are not used.

Direct HTTP 200 retrieval, 596291 bytes. Read printed pp. 82-88 and visually inspected pp. 83,84,86,87 using installed Poppler.

- [Primary source 1](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)

## Reproducibility and completion

From the verification workspace, replay the unchanged submitted certificate with a fresh output destination:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 'results/20260908T184641Z_06546b8c20ae/certificate_audit/certify_complex_dipole.py' --output 'results/20260908T184641Z_06546b8c20ae/certificate_audit/reproduction_fresh.json'
```

The proof of all tail indices is written analysis in C Sections 5-7 and audited above; no finite replay alone certifies it. Primary Kirsch source access, exact hash, extraction and rendered formulas are retained in radial_topology_audit. Source-access failures and successful installed-tool fallbacks are recorded there as operational events, not mathematical errors.

The native JSON was validated and written using the prescribed verification tools. All 45 statement records and 3 reference records contain no critical errors or gaps. The supplied proof is accepted under the strict zero-error, zero-gap rule. No formal proof-assistant claim is made.

No frozen source, other workspace, Git branch, canonical control state, publication or Goal status was modified. No runtime or package was installed. [STATE_DELTA.json](STATE_DELTA.json) records only this scoped audit outcome. [CHECKSUMS.sha256](CHECKSUMS.sha256) covers the immutable output set; the host-managed live log is excluded.
