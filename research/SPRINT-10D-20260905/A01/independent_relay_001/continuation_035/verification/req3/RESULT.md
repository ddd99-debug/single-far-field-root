# Independent verification result

Run: 20260913T031935Z_8b0897e63549

Terminal verdict: `PROVED`, scoped only to the submitted conditional endpoint theorem. The required verifier JSON verdict is `correct`.

RH_MODE = AUDIT_RH. Allowed history: the supplied statement and full proof, verifier instructions, and this run's audit artifacts. Mathematical roles use the required inherited gpt-6-astra / ultra policy. This is an isolated verification result; it makes no canonical-state, branch, device-B, or original-goal change.

## Theorem and hypotheses

The exact submitted statement is saved in STATEMENT.md. SOURCE_INPUT.md preserves the complete current-run input from the runtime-managed prompt.md, including the full proof. No earlier proof or verdict was used. The theorem assumes actual nested whole-zero-wall pairs along t_n -> 1, the exact finite auxiliary incidence, and uniform extended-annulus holomorphy, derivative and physical bi-Lipschitz bounds. It does not assume bounded positions, separated moduli, or bounded field/source normalization.

## Dependency reconstruction

Finite spherical Bessel and Herglotz identities give translation-uniform auxiliary bounds. T3-T5 perform the actual translation and phase/amplitude normalization and restore the absolute geometric bound needed by G. G.2 upgrades meridian geometry to the actual three-dimensional shell. G.3 and G.4 exclude both modulus endpoints using the actual physical fields. G.5 gives analytic boundary compactness and actual outgoing field continuity. This proves the exact conditional conclusion. DEPENDENCY_GRAPH.mmd records these arrows.

## Proof-order checks

### Statement: hypotheses and scope

Status: checked; no critical errors or gaps.

- Fixed real k>0 and d in S2, coefficient-one p
- Exact specified finite l=0,3 incidence; u in [0.08,0.09], Im zeta=0.1, chi mod 2pi
- Actual nested distinct smooth bounded obstacles with connected exteriors and both whole zero traces, common outgoing scattering
- t_n in (0,1) tends to 1
- Common holomorphic real-symmetric meridian map on one relative-width extended annulus, bounded first/second derivatives
- Uniform physical meridian bi-Lipschitz constants m,M and positive upper-half orientation, shell exactly revolution image

### Exact angular-weight outgoing propagation, section 1: spaces and radial formulas

Status: checked; no critical errors or gaps.

- Weighted harmonic spaces and spherical Sobolev weights are consistent; angular analytic estimates are not subsequently needed by the endpoint theorem.
- The two Frobenius coefficient recursions give the stated j_l and y_l series, including l=0.
- The leading terms give j_l y_l'-j_l' y_l=z^-2 and hence nonvanishing H_l on the positive real axis.
- For m>=1, m|2l-2m+1|>=l; the complete y_l tail and differentiated tail are O(1/l) uniformly on fixed positive compact intervals.
- The factorial j_l/y_l ratio yields equation (1), including its logarithmic derivative.
- Reversing the finite outgoing Hankel polynomial yields coefficient bound z0^h/h!; at r>=R1 use its monotonic absolute polynomial bound at R1. Division by H_l(kR) supplies (R/R1)^l, including polynomial factors for derivatives and the outgoing remainder.

### Exact angular-weight outgoing propagation, section 1: trace, extension and compactness

Status: checked; no critical errors or gaps.

- Radial trace inequalities on collars of width min(delta,1/(l+1)) yield the H^(1/2) weight.
- Exponential collar extensions have H^1 energy bounded by C(l+1)|f_lm|^2.
- Angular truncation and finite-mode one-dimensional compactness prove H^1 to L2 compactness on the spherical annulus.

### Exact angular-weight outgoing propagation, section 2: actual variational DtN

Status: checked; no critical errors or gaps.

- Small C^1 radial-cutoff deformation gives actual real diffeomorphisms and holomorphic complex coefficient families.
- t_l=-(l+1)/R+O((l+1)^-1) and Im t_l=1/(k R^2 |H_l(kR)|^2) follow from the radial formulas.
- The comparison form is coercive; the volume and boundary differences are compact in the stated spaces.
- The imaginary flux forces zero outer value; the weak natural condition gives zero radial derivative, so the base kernel is zero mode by mode.
- The finite-rank factorization proves invertibility of identity plus compact when injective; perturbation uses a norm-convergent Neumann series.
- The lifting solves the true outgoing Dirichlet problem. The minus in (4) compensates the annulus inner normal, and the physical surface Jacobian is retained.
- The exact spherical DtN glues the exterior without an interface source; the operator estimate (5) holds in fixed trace spaces.

### Explicit base constants and optional finite controls

Status: checked; no critical errors or gaps.

- pi>3 makes T0,a,b positive and b-a=2pi.
- Wronskian nonvanishing justifies every H_j(a) division.
- Equal sine/cosine values at a,b give the positive displayed phi_1,phi_2 and j_j(b)-E_j j_j(a)=i phi_j(b)/H_j(a).
- The fixed denominators and compact zeta parameter bound give uniform finite smooth Herglotz densities for the optional controls.

### Complete auxiliary-incidence premise for G.6

Status: checked; no critical errors or gaps.

- The degree 0,3 density has exactly the stated 4pi i^l factors.
- Rodrigues integration and harmonic addition yield the zonal Herglotz identity; entire continuation retains the given regular solid harmonics.
- The explicit L1 bound C0 is uniform in u,chi.
- Differentiating under the sphere integral gives k^|alpha| C0 exp(k|Im x|), unchanged under any real translation.
- The traveling plane remains a separate coefficient-one atom; no replacement of the target incidence occurs.

### G.1: exact geometric and physical hypotheses

Status: checked; no critical errors or gaps.

- G is an intermediate bounded-position theorem; T later supplies its absolute bound without adding a target hypothesis.
- Actual global incidences converge locally to p; therefore they are nonzero for all sufficiently large n.
- An entire outgoing Helmholtz solution is zero, by regular spherical modes and the outgoing condition. Thus U_n is not identically zero; analytic continuation also precludes vanishing identically on the open shell.
- The whole traces, nested shell and exterior scattering are explicit assumptions, not inferred from earlier construction.

### G.2: actual three-dimensional geometry

Status: checked; no critical errors or gaps.

- Differentiating G2 yields m<=|Phi_n'|<=M on the physical annulus.
- Applying G2 to conjugate points and using orientation gives m r sin(theta)<=Im Phi_n<=M r sin(theta).
- The cylindrical distance identity splits into a meridian term and 2RS(1-cos(alpha)); both bounds combine into the 3D bi-Lipschitz constants m,M.
- The singular values and positive absolute Jacobian consequently lie in [m,M] and [m^3,M^3].
- Real symmetry makes the axial term even and the radial term odd at poles. The divided difference of Phi(rz),Phi(r/z) is holomorphic in mu=(z+z^-1)/2; this supplies a regular Cartesian revolution including both poles.

### G.3: Q approaching 1

Status: checked; no critical errors or gaps.

- The nonzero shell total field has both zero Dirichlet traces and hence lies in H^1_0 after the bi-Lipschitz pullback.
- Green's identity gives exact shell Helmholtz energy; the pullback bounds give m^3/M^5 in G4.
- The one-dimensional Dirichlet eigenvalue pi^2/(1-Q)^2, combined with Q^2<=r^2<=1 and nonnegative angular energy, yields G5.
- For fixed k,m,M its right-hand side diverges as Q approaches 1. No field-size normalization is used.

### G.4: inner-wall geometry and G6

Status: checked; no critical errors or gaps.

- Real symmetry and orientation at the positive axis give real lambda_n>0, with m<=lambda_n<=M.
- Integrating Phi_n'' along paths of length O(Q) in the relative annulus gives Phi_n=c_n+lambda_n w+O(Q^2).
- Rescaling w=Qz leaves one fixed annulus. Symmetric Laurent combinations give analytic functions on a fixed smaller mu ellipse; Cauchy estimates control every fixed spherical derivative, including poles.
- Division by epsilon_n=Qlambda_n proves C^2 closeness O(Q) of the entire scaled inner wall to S2.
- In G the centers are uniformly bounded. T5 will supply this fact for the actual position-free sequence.

### G.4: G7-G8 scaled combined potential

Status: checked; no critical errors or gaps.

- The source-normal double layer with exterior trace +1/2+K has spherical Laplace eigenvalues l/(2l+1); the constant eigenvalue is zero.
- The single layer has eigenvalues 1/(2l+1); hence the stated combined eigenvalues (l-i)/(2l+1) and uniform inverse bound <=3 include all modes.
- For a C^2 perturbation, normal-area tangential cancellation makes the double-layer numerator O(|theta-omega|^2) and its change O(delta|theta-omega|^2).
- Both kernel differences are bounded by C(delta+|kappa|)/|theta-omega|; the uniform integrable Schur bound yields operator-norm convergence on L2.
- The uniform Neumann inverse applies with delta=O(Q), kappa=k epsilon. Bounded incident trace gives bounded scaled density.
- The layer jump is the real exterior Dirichlet jump; smooth boundary and smooth data give the usual regular exterior solution, which outgoing uniqueness identifies with the actual s_n.

### G.4: G9 physical scaling and exclusion of Q approaching 0

Status: checked; no critical errors or gaps.

- G_(k epsilon)(xi,y)=epsilon G_k(x,c+epsilon y). Differentiation in scaled source y adds a second factor epsilon for the double layer.
- The physical observation distance delta>0 bounds every fixed kernel derivative; bounded scaled density and scaled area give O(epsilon)=O(Q) for the single layer and O(epsilon^2) for the double layer.
- This uses coupling 1 in scaled variables, equivalent to 1/epsilon in physical variables.
- The actual outer positive-axis point is separated from c_n by at least m(1-Q)-MQ>=m/2 and stays in one compact set.
- The actual whole zero trace then says 0=p(x_n)+o(1), contradicting |p(x_n)|=1.

### G.5: compact moduli and analytic limiting geometry

Status: checked; no critical errors or gaps.

- Failure of uniform separation from either modulus endpoint would give an excluded endpoint subsequence.
- After Q_n->Q_* in (0,1), compact subannuli lie in every sufficiently late holomorphy domain.
- Uniform absolute map bounds and Cauchy estimates give a locally uniform holomorphic subsequence with all derivatives.
- Parameterization at the moving radius Q_n also converges with every boundary derivative because Q_n->Q_*.
- Physical bi-Lipschitz bounds pass to the limit by approximating boundary points from the varying annuli; the positive imaginary bound remains strict off the axis.
- The 3D annular map and embedded revolutions retain nested analytic sphere boundaries, connected exteriors, and separation >=m(1-Q_*).

### G.5: actual outgoing field continuity and whole limiting traces

Status: checked; no critical errors or gaps.

- A fixed enclosing sphere and smooth limiting inner obstacle give a fixed variational domain.
- Coercive positive comparison plus compact volume and spherical DtN remainders makes the homogeneous operator Fredholm of index zero.
- Imaginary outgoing flux forces zero outer coefficients; the exact DtN and Helmholtz analyticity imply a zero kernel in the connected exterior.
- A tubular-collar extension of the converging embeddings gives diffeomorphisms converging to identity in C^2 and supported away from the outer limiting wall.
- Pulled-back operators converge in H^1 operator norm; bounded inverse perturbation and convergence of inner data yield actual scattered H^1 convergence.
- Local constant-coefficient elliptic estimates in the fixed outer-wall neighborhood promote convergence to every C^j norm.
- All points of the converging outer boundary are in that neighborhood, so the entire outer zero trace passes to the limit.
- The exact spherical DtN retains outgoingness. A common exterior solution has identical full complex far fields; s_*=0 would contradict the inner zero trace and |p|=1.

### G.6: executed affine-incidence application

Status: checked; no critical errors or gaps.

- Dividing actual total and scattered fields by t_n preserves both zero walls and gives coefficient-one p plus ((1-t_n)/t_n)q0.
- Uniform finite-density derivative bounds make the auxiliary term tend to zero on every fixed compact.
- A controlled variant requires separately vanishing normalized coefficients; the local O(t^2) control statement is not asserted to imply this at t=1.
- The proof explicitly leaves the approaching physical sequence and uniform geometric bounds unproved.

### T.1: uniform entire bounds

Status: checked; no critical errors or gaps.

- T1-T2 repeat the exact same degree 0,3 Herglotz density and estimates verified earlier.
- The parameter compactness is supplemented by explicit bounded coefficients and integral estimates; real translation cannot change the exponential bound.

### T.2: exact translation and normalization, T3-T4

Status: checked; no critical errors or gaps.

- The normalized total field is exp(-ik z_n) U_n(x+z_n d)/t_n, so both moved whole traces remain zero.
- Since z_n is real, the translated plane coefficient is exactly one and the auxiliary density changes by a unit-modulus multiplier.
- The auxiliary density norm is <=((1-t_n)/t_n) C0, giving convergence with all derivatives on each complex compact independently of z_n.
- Translations preserve the outgoing condition; expanding |x+z_n d| at infinity gives the same stated factor t_n^-1 exp(ik z_n(hat x dot d-1)) in both far fields.

### T.3: recentering T5 and application of G

Status: checked; no critical errors or gaps.

- Real conjugation makes z_n=Phi_n(1) real. Subtracting it preserves all derivative, orientation and bi-Lipschitz bounds.
- The radial-then-short-arc path lies in the same annulus and has length <=(2+pi)exp(eta), independent of Q_n.
- Integrating the derivative bound yields T5 on the full extended annulus. Enlarging the common upper constant M preserves all previous inequalities.
- The actual translated normalized incidences now satisfy G's convergence assumption; the translated maps satisfy every G hypothesis.
- Applying G proves the claimed conditional geometric and actual-field conclusion for the original fixed k,d and coefficient-one p.

### T.4 and Main scoped theorem: quantifiers, dependencies and scope

Status: checked; no critical errors or gaps.

- The argument never asserts the hypothesized t_n->1 sequence or its uniform m,M,eta estimates exist.
- No earlier local winding, numerical certificate, author verdict, hidden source normalization, or formal theorem is a premise of the endpoint implication.
- The explicit auxiliary constants specify the incidence; the proof uses only their finite Herglotz norm, so their stronger algebraic origin is redundant rather than a missing hypothesis.
- The angular analytic space definition and local DtN deformation discussion are supporting material, not new assumptions on the endpoint sequence.
- The final reduction T1-T5 -> G applies without widening hypotheses or changing the target object.

## Independent review and adjudication

The geometry reviewer independently reconstructed G.1-G.5, including m^3/M^5 in G4, the polar divided differences, the l=0 combined-layer mode, both physical kernel scaling factors, and the fixed-domain limit argument. The radial/translation reviewer independently reconstructed the supporting radial and variational formulas, the actual density, and T1-T5. Neither reviewer found a critical error or gap. The root reconstructed the arguments separately; agreement itself is not evidence of a theorem.

## External references and standard facts

The submitted proof has no external-paper citation used as a premise. Its B/N/G/T references are to supplied internal material. An optional standard-theory check queried search_arxiv_theorems first, rejected its three mismatched results, and then used built-in web search. No absence of a retrieval match was classified as mathematical falsity.

The source-normal exterior combined trace and its Sobolev formulation match the conventions stated in [Chandler-Wilde et al., section 6.1, equations (6.2), (6.4), (6.8)-(6.9)](https://arxiv.org/html/1708.08415#S6.SS1). Only that general formulation is corroborating material; no high-frequency or trapping-specific bound is imported. The uniform small-kappa estimate is proved in G7-G9. The radial normalization also agrees with [NIST DLMF 10.50](https://dlmf.nist.gov/10.50) and [10.53](https://dlmf.nist.gov/10.53). Exact context comparisons and retrieval rejections are in reference_checks.jsonl.

## First unsupported line and scope limitation

No unsupported implication was identified inside the submitted conditional proof. Its explicit hypotheses must not be promoted to constructions. Exactly one first open arrow outside the scoped theorem remains: establish an actual t_n -> 1 sequence in the specified affine-incidence family satisfying the uniform analytic-width, first/second derivative, and physical lower difference-quotient bounds. The audit neither establishes that arrow nor replaces the final nonauthor original-goal audit.

## Reproducibility

Read SOURCE_INPUT.md in textual order; compare each item with statement_checks.jsonl and the dependency graph. Reference checks record the exact query and source conventions. verification.json is the required final object, validated by validate_verification_output and written by write_verification_output. audit_package.ps1 rechecks its schema/verdict logic, refreshes copies of this run's memory channels, and checksums the package. Run it with the existing PowerShell environment. Runtime-managed prompt.md and the active log.md remain untouched and outside the manifest; the input is preserved as SOURCE_INPUT.md. The initial packaging script is retained as audit_package.initial.ps1 after its broad enumeration encountered the runtime's locked log file; the revised script hashes the explicitly named audit artifacts. This is an infrastructure repair, not a mathematical finding. No package installation, numerical computation, Lean formalization, or model-generated computation certificate is part of this result. No computational claim requires an executable mathematical source or raw numerical log.
