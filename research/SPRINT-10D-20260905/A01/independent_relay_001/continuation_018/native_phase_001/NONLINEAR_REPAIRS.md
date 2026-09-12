# Executed nonlinear repairs of the spherical continuation obstruction

RH_MODE=RETHLAS_ONLY. Author-side derivations; no terminal claim about the original problem. These repairs were developed after the full first-order obstruction was submitted for independent verification. They are not included in that submitted proof.

## 1. A quantitative neighborhood blocks nondifferentiable escape from adjacent radial walls

### Scoped claim and hypotheses

Put a=pi/k, b=2pi/k, Omega_0=B_b\closure(B_a). Let T be a smooth diffeomorphism of R³ for which all singular values of DT on Omega_0 lie in [m,M], where
\[
\frac{m^3}{M^5}\left(1+\frac1{2\pi^2}\right)>1.
\tag{R1}
\]
Set D_-=T(B_a), D_+=T(B_b). They are actual nested admissible obstacles. For any real t≠0 the two physical far fields for the auxiliary incidence
\[
q_t=(1-t)j_0(k|x|)+t e^{ikx\cdot d}
\]
cannot agree. In particular, this applies to original coefficient-one plane incidence at t=1, but only to these specified pairs, not all obstacles.

### Derivation

In Omega_0 separate angular harmonics and set v(r)=r f_lm(r). The Dirichlet quadratic form becomes
\[
\int_a^b [|v'|^2+l(l+1)r^{-2}|v|^2]\,dr,\qquad
\|fY\|^2=\int_a^b|v|^2\,dr.
\]
The l=0 radial eigenvalues are n²k². The first eigenfunction is sin(k(r-a))/r, is positive in the shell, and is simple. Every l≥1 mode has Rayleigh quotient at least k²+2/b², by the one-dimensional interval Poincare inequality plus r^{-2}≥b^{-2}. The l=0 complement of the first radial mode has quotient at least 4k². Thus the second Dirichlet eigenvalue satisfies
\[
\lambda_2(\Omega_0)\ge k^2+\frac2{b^2}
=k^2\left(1+\frac1{2\pi^2}\right).
\]
This can be obtained directly by the min-max characterization on the orthogonal complement of the first radial eigenfunction, without any generic simplicity assertion.

For any v in H_0^1(T Omega_0), put u=v o T. The bounds on DT give det DT in [m³,M³] and |DT^{-T}grad u|≥M^{-1}|grad u| (use absolute determinant if orientation is reversed). Hence
\[
R_{T\Omega_0}(v)\ge \frac{m^3}{M^5}R_{\Omega_0}(u),\quad
\lambda_2(T\Omega_0)\ge\frac{m^3}{M^5}\lambda_2(\Omega_0)>k^2.
\]
The bound is just change of variables and min-max; it does not import a spectral-stability theorem with unexamined constants.

If the physical far fields agreed, Rellich and continuation in the exterior of D_+ would transfer the complete outer zero trace to U_{D_-}. Its restriction to Omega=T Omega_0 is a complex Dirichlet eigenfunction at k². Its real and imaginary parts are linearly independent over R. Otherwise some phase rotation e^{-i phi}U would be real in Omega, hence throughout the connected exterior of D_- by analyticity. But
\[
U=t e^{ikx\cdot d}+O(1/r)
\]
there, because j0 and the scattered field are O(1/r). No phase rotation of a nonzero traveling plane wave has identically zero imaginary part at infinity. Rays along d with kr-phi at pi/2 modulo 2pi give the contradiction. Two independent real eigenfunctions at k² imply lambda_2(Omega)≤k², contradicting (R1).

For a concrete exact neighborhood take m=999/1000 and M=1001/1000. Since pi²<10, the left factor (1+1/(2pi²)) exceeds 21/20. Exact rational arithmetic verifies
\[
\frac{21}{20}\frac{(999/1000)^3}{(1001/1000)^5}>1.
\]
The separate executable rational check is saved in nonlinear_checks.json. This defeats the attempted repair of using a merely continuous or flat-in-parameter plane-insertion path staying near the adjacent radial pair. It does not cover arbitrary nonradial or multiply resonant bases.

### Source context and exact scope

Native theorem search returned A. Dabrowski, "A localized boundary deformation which splits the spectrum of the Laplacian", paper_id=Dabrowski2017-localized-splitting, arXiv:1706.03555, Lemma 4. Its full statement is: for a diffeomorphism phi of R^N, if lambda_n and tilde-lambda_n are the nth eigenvalues of a bounded connected Lipschitz domain Omega and phi(Omega), then
|tilde-lambda_n-lambda_n|≤C max{tilde-lambda_n,lambda_n} ||phi-id||_{C¹(closure Omega)},
where C depends on the stated Lipschitz constants. The paper includes Dirichlet, Neumann and Robin forms; only the Dirichlet form is relevant here. We downloaded the primary PDF and read its definitions, Lemma 4 and proof note, plus the surrounding variational setup. The paper gives a proof pointer to its reference [2], not a full proof of Lemma 4. We therefore do not use Lemma 4 as a proved imported step: the explicit change-of-variables/min-max derivation above is the actual argument. Generic splitting elsewhere in the paper is not a permissible restriction on original obstacles.

## 2. Delaying plane insertion to second order at a dipole pair with critical equators

### Setup and exact resonance analysis

Let alpha and beta be the first two positive roots of j1(z)=sin z/z²-cos z/z, with alpha<beta. They are the roots tan z=z in (pi,3pi/2) and (2pi,5pi/2). Write alpha=pi+delta_1, beta=2pi+delta_2. The function tan delta-delta is strictly increasing on (0,pi/2), so delta_2>delta_1 and
\[
\pi<\beta-\alpha<3\pi/2<2\pi.
\]
Set a=alpha/k, b=beta/k and q0(x)=j1(k|x|)Y(theta), where Y(theta)=d dot theta. This is a real entire Helmholtz solution (its apparent singularity at the origin is removable), zero on both complete spheres. Its radial derivative is zero along the entire equator Y=0 of each sphere.

The shell's k² eigenspace consists exactly of j1(kr) times the three real degree-one spherical harmonics. To see this, set v=r f as above. In degree one, r j1(kr) has no interior zeros between its consecutive roots, so it is the simple lowest Dirichlet mode of -d²/dr²+2/r² at eigenvalue k². The ground-state factorization proves this assertion: if phi=r j1(kr) is made positive, then for compactly supported test v,
\[
\int[|v'|^2+(2/r²-k²)|v|²]=\int\phi²|(v/\phi)'|²\ge0;
\]
density extends the inequality, and ODE initial-value uniqueness makes the Dirichlet eigenspace at k² one-dimensional in this radial sector. In degrees l≥2 the potential is larger by at least [l(l+1)-2]/b², hence all eigenvalues exceed k². In degree zero, the eigenvalues are n²pi²/(b-a)² and the displayed gap interval shows none equals k². This proves the asserted multiplicity THREE. It is not assumed simple.

### Attempted quadratic repair

Try incidence q_t=q0+t²(p-q0), with smooth real normal-graph walls and a common twice differentiable family of physical fields. Explicitly require the usual Eulerian derivatives W=partial_t U|0 and Z=partial_t²U|0 to be Helmholtz up to the inner base sphere, with W outgoing and Z=2(p-q0)+S_2 where S_2=O(1/r); require the two differentiated whole zero-wall identities from JOINT_WALL_DERIVATIONS.md. This is a scoped differentiability class, not all conceivable paths.

The first identity says W=-v_j k j1'(k r_j)Y, so Im W vanishes on both spheres. By the just-proved shell description and radial continuation, Im W=j1(kr)B(theta) with B a real degree-one harmonic. Outgoingness then forces
\[
W=i h_1^{(1)}(kr)B(\theta).
\]
Indeed, in each degree an outgoing solution has radial coefficient c h_l^(1); its imaginary part is (Im c)j_l+(Re c)y_l. Comparing the independent j_l,y_l coefficients gives c=i times the corresponding real coefficient of B, and every other mode is zero.

At r=a and Y=0 the whole trace identity requires W=0. Since y1(alpha)≠0 by the Wronskian, B vanishes on the whole great circle Y=0. A degree-one harmonic is a real linear form on theta; vanishing on that great circle forces B=cY for a real constant c. Therefore
\[
W=i c h_1^{(1)}(kr)Y,\qquad
v_j=\frac{c\,y_1(k r_j)}{k j_1'(k r_j)}
\]
is constant on each sphere, first where Y≠0 and then everywhere by continuity. Critical curves have supplied a divisibility constraint rather than being discarded.

Let b_j(theta) be arbitrary real normal accelerations. The second boundary identity, using U_{rr}=-H U_r at a zero sphere, yields
\[
\Im Z|_{r=r_j}=-2v_j c k j1'(k r_j)Y.
\]
All other terms are real. Thus the boundary data for Im Z have only degree one. Every sufficiently high harmonic coefficient has zero values on both spheres, so the shell-energy argument kills all high degrees and ODE continuation makes Im Z a finite harmonic sum. Consequently Im Z=O(1/r). But the required incidence derivative says Im Z=2 sin(k x dot d)+O(1/r), contradiction.

This is a complete author-side obstruction to the quadratic repair at a base with an exactly threefold eigenvalue and critical equators. It is not a complete original proof and is not part of the already submitted scoped verification request.

### What remains of delayed/degenerate continuation

Higher-order or non-smooth paths at nonradial multiply resonant bases require their own coupled equations. The argument just given uses the exact degree-one eigenspace and the great-circle divisibility, neither of which exists automatically on arbitrary physical boundaries. Merely invoking multiplicity three to assert that the phase can rotate freely is false in this dipole example; smooth velocities force a scalar direction at first order. Conversely these computations do not rule out all degenerate configurations in the original admissible class.

## 3. Phase-mismatch repair and its real remaining obligation

The same-phase condition is essential. The lead solved the mode equations for a full plane field W=p+S that is real on r=1/(2k) and purely imaginary on r=1/k. For each l let A_l=(2l+1)i^l, j_a=j_l(1/2), n_a=y_l(1/2), j_b=j_l(1), n_b=y_l(1). With
\[
D_l=n_an_b+j_aj_b,\quad
c_l=\frac{-\Im A_l j_an_b-\Re A_l j_aj_b}{D_l}
+i\frac{\Re A_l n_aj_b-\Im A_l j_aj_b}{D_l},
\]
the two real equations are exactly satisfied modewise. The DLMF power series show j_l(z)>0 and y_l(z)<0 for 0<z≤1, hence D_l>0; the full convergence and outgoingness are audited separately in support_fixed_plane/PHASE_REPAIR_AUDIT.md. The actual finite-mode diagnostics are in exact_tests_output.json and are NOT that proof.

This repair has changed only phase-alignment conditions, not produced zero walls. A physical base field would still have to realize the prescribed varying normal-derivative phases on two complete zero boundaries, with both interior source cancellations and the original incidence/outgoingness. That realization has not been constructed. The phase example prevents extending the real-trace no-go theorem to arbitrary complex wall phases without a new argument.

