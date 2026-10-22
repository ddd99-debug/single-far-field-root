# Fresh C001 — exact locking, opposite physical/source slopes, and a winding obstruction

Verdict: **CHECKPOINT**. RH_MODE=RETHLAS_ONLY. TERMINAL_DUAL_TRACK. Requested gpt-6-astra/ultra; actual backend weights UNKNOWN. This is an independent first C draft using only the supplied historical packet; no current P/main/R draft was read. All new arguments and arithmetic are AUTHOR_RESEARCH, pending coordinator-organized review. No whole-problem verifier or Lean acceptance is claimed. The original T0 is 2026-10-21 01:27:25 UTC and hard end is 07:27:25 UTC. This is a stage return, not round completion.

## 1. What actually changes the construction decision

On an exactly defined, real, double-resonance manifold through the J1 annulus, the asymmetric tangent

\[
g(\theta)=-\cos(3\theta)+\tfrac12\sin(4\theta)
\tag{1.1}
\]

has a strictly negative derivative of the COMPLETE original outer-source projection residual. The same tangent has a strictly POSITIVE derivative of the COMPLETE original far-field discrepancy. The author outward arithmetic enclosures are

\[
6.5080<\|e_{red}(0)\|_{L^2(\Sigma_0)}<6.5189,
\quad -3.5252<\frac d{dt}\|e_{red}(t)\|_{t=0}<-3.3938,
\tag{1.2}
\]
\[
24.1677<\|F_D-F_{\Omega_0}\|_{L^2(S^1)}<24.1904,
\quad 4.0355<\frac d{dt}\|F_D-F_{\Omega_t}\|_{t=0}<4.1444.
\tag{1.3}
\]

The exact implications are local finite-amplitude inequalities for some positive, unquantified interval of t, by differentiability. They are not a certified numerical endpoint or a near-root. Numerical nonlinear solves, explicitly retaining their unproved locking and forward errors, reproduce this opposed movement out to t=.05. Their source diagnostic decreases from 6.51343 to 6.34680 while their full finite far-field difference INCREASES from 24.17899 to 24.40759.

The materially different attack is topological. The actual circular q is nowhere zero, with winding zero. The complete real kernel's outer normal pair has winding one. Every exactly locked continuation preserving these two nonvanishing conditions is excluded from source matching, even when it breaks reflection symmetry and decreases the source norm. A root along this branch must first pass through an actual source zero, a simultaneous zero of both kernel normal traces, or a change of the full resonant cluster. These are actual geometric/source events, not coefficient adjustments.

**Disposition:** do not certify further small descent in this component as a terminal lead. The next meaningful gate is a controlled crossing of one of these events while preserving all geometry and full response accounting. This is a specific source obstruction, not the old statement that joint feasibility is open. It does not exclude such crossings, larger kernels, other nested mechanisms, or nonnested pairs.

## 2. Fixed physical setting and reconstructed dependencies

Normalize y=k O^T x with Oe1=d, using no translation and no amplitude change. Then p(y)=exp(iy1), and physical lengths are normalized lengths divided by k. The far-field norm is unchanged in the specified two-dimensional convention. Physical normal sources are k times normalized sources, so their L2 arclength norms are sqrt(k) times the displayed values. The fixed pulled-back normalized norm below specifies the source comparison completely.

Let D=B_a, a=j_(1,1), and Omega0=B_b, b=j_(1,2), with a,b EXACT zeros of J1. These are not the displayed decimal approximations. Put A0=Omega0 minus cl(D). All materials considered here are bounded smooth Jordan interiors, positively separated and strictly nested. This is a construction subclass; no restriction is imposed on U or general N2/X2. There are no hidden common-fluid components in this particular nested family. No assertion identifies hidden fluid in general pairs.

R015 C003, MAIN003, MAIN004, R001, radial-barrier and R003 proofs were read in full. Their review statuses are preserved. C003's new numerical chain remains author-only; MAIN004 remains author-only. The carrying identities used here are reconstructed next, not inherited as accepted premises.

Write L=Delta+1 and let u vanish on both annular walls, Lu=f, j=partial_nuOmega u. Glue u inside Omega to the actual U_Omega outside. The glued W has continuous zero value on Sigma and

\[
LW=1_Af+(q_\Omega-j)\delta_\Sigma.
\]

The shell normal on the inner wall is minus the material normal, whereas on the outer wall it is the material normal. Consequently, with e_aug=j-q_Omega, the outgoing difference U_D-W solves

\[
L(U_D-W)=-1_Af+e_{aug}\delta_\Sigma,
\quad (U_D-W)|_\Gamma=0,
\]
and hence

\[
R:=F_D-F_\Omega=-\mathcal R_D^{vol,\infty}f
 +\mathcal R_D^{surf,\infty}e_{aug}.
\tag{2.1}
\]

These forced outgoing solution operators follow by volume/single layers plus the exterior Dirichlet correction, with L Phi=-delta. Setting the exterior field to zero instead gives the compactly supported zero extension of u; its far field vanishes. This proves the cancellation K_V A_V=0 for changes of representation coefficients at fixed geometry. On the EXACT locked spectrum, taking j=P_N q gives f=0 and e_aug=-e_red. Across geometry changes the exact identity is

\[
R(V')-R(V)=K_{V'}[E_{V'}-E_V]+(K_{V'}-K_V)E_V.
\tag{2.2}
\]

Thus a decrease of a source norm need not decrease radiation. Section 5 computes an actual instance of opposite derivatives. No body term is discarded for an approximately locked geometry.

The exact zero criterion also has a direct proof. If e_red=0, a complete annular kernel function has both zero outer value and outer normal q_Omega. Gluing it to U_Omega has no interface source, retains the original incoming plane, and vanishes on Gamma. Exterior uniqueness identifies it with U_D. Conversely equal far fields identify the actual fields outside Omega; U_D restricted to A is in the complete kernel and its outer normal is q_Omega. Therefore

\[
e_{red}=0\quad\Longleftrightarrow\quad F_D=F_\Omega.
\tag{2.3}
\]

No normal zero is divided out. The original forward exterior uniqueness can be obtained from positive outgoing Hankel flux, Rellich and interior unique continuation, as reconstructed in the supplied R001. The total field itself is never required to be outgoing.

## 3. Complete spectral screen and the actual real locking chart

### Statement and all complementary modes

The complete real Dirichlet kernel of -Delta_A0 at 1 is exactly

\[
\operatorname{span}_{\mathbb R}\{J_1(r)\cos\theta,J_1(r)\sin\theta\}.
\tag{3.1}
\]

Separation in angular Fourier modes reduces the form to
int_a^b (r|f'|²+m²|f|²/r), with mass int_a^b r|f|². J1 has no zero between its consecutive zeros a,b, so it is the m=1 radial ground state with eigenvalue 1. By variational comparison,

\[
\lambda_{m,1}\ge1+(m^2-1)/b^2\quad(m\ge2),
\quad 1-a^{-2}\le\lambda_{0,1}\le1-b^{-2}<1.
\]

For m=0, v=sqrt(r)f transforms the radial operator to -v''-v/(4r²). Min-max against the one-dimensional Dirichlet Laplacian yields

\[
\lambda_{0,2}\ge 4\pi^2/(b-a)^2-1/(4a^2)>3.8.
\tag{3.2}
\]

The same comparison raises all higher radial and angular modes. Thus every omitted mode is separated from 1. For the energy Hilbert space H=H0^1(A0), norm²=int(|grad u|²+|u|²), the operator T0 representing int(|grad u|²-|u|²) has eigenvalues (lambda-1)/(lambda+1). Its full complementary gap obeys

\[
\mu\ge(2b^2-1)^{-1}>0.0102.
\tag{3.3}
\]

The coarse root brackets 3.83170596<a<3.83170598 and 7.01558666<b<7.01558668 are established by the enclosed J1 series signs in the computation. These are the first and second zeros: v=sqrt(r)J1 solves -v''+3v/(4r²)=v; the first-zero interval has length greater than pi by Dirichlet Poincare, and successive zero spacings exceed pi by the same argument. Two sign-changing brackets at the displayed locations therefore cannot skip a positive zero. Simplicity also follows from ODE uniqueness. This gives a self-contained justification for the used indexing, in addition to the DLMF notation.

The old radial-band bound is only about .53176 here, not greater than 1. Its failure is not positive construction evidence. The initial complete source test already excludes the circular pair.

### Full Schur operator, signs and nonlinear existence

Extend a small real outer radial displacement into a smooth compactly supported diffeomorphism Theta, fixing the inner wall and the core. On the fixed annulus put J=det DTheta and A=J DTheta^-1 DTheta^-T. Let T(V) represent int(A grad u.grad v-Juv) in H, let P project on the full two-dimensional kernel (3.1), Q=I-P, and write E=T(V)-T0. If ||E||<mu, all of Q is retained in

\[
C_V=(QT(V)Q)^{-1},\quad
M(V)=PEP-PEQ C_V QEP,\quad
w_c=c-C_VQEc.
\tag{3.4}
\]

Block elimination proves T(V)w_c=M(V)c. Thus M(V)=0 is the exact double-resonance equation and reconstructs its entire kernel. Its inverse is the norm-convergent Neumann series on Q, not a finite angular inverse. For delta=||DV||<=1/2 the direct 2 by 2 adjugate calculation gives

\[
\|E\|\le2\delta+7\delta^2/(1-\delta)^2,
\]

so there is a concrete sufficient complementary-invertibility test. In particular delta<=1/250 gives ||E||<.008114<.0102, hence full complementary invertibility. This is a paid sufficient strain budget, not a numerical radius for the implicit solution alpha(t).

For an outer displacement h(theta), the annular radial interpolation V=((r-a)/(b-a))h(theta)e_r gives

\[
\|DV\|\le\|h\|_\infty/(b-a)
+(\|h'\|_\infty+\|h\|_\infty)/a.
\]

It extends smoothly beyond the annulus while fixing a smaller common core; only its annular strain is needed in (3.4). For h=tg+alpha0+alphac cos2theta+alphas sin2theta the t coefficient in this bound is less than 2.168. The bound includes every compensator; their exact finite-t values are not supplied by the qualitative IFT. No assertion that a specified numerical t lies on the exact chart is made from this inequality.

For any two zero-Dirichlet real kernel functions, the divergence identity of R001 section 8 gives the derivative form

\[
DM[h,g]_{ij}=\int_\Gamma h\,\partial_{\nu_D}\phi_i\partial_{\nu_D}\phi_j
 -\int_\Sigma g\,\partial_{\nu_\Omega}\phi_i\partial_{\nu_\Omega}\phi_j.
\tag{3.5}
\]

Here phi_i are H-orthonormal for this definition of M; an L2-normalized eigenvalue matrix has a different common positive normalization. The inner sign is plus because the annular normal is -nu_D. With outer normals c_H cos(theta),c_H sin(theta), the controls 1,cos2theta,sin2theta give respectively -pi b c_H² times I, diag(1,-1)/2, and [[0,1],[1,0]]/2. They span Sym(2,R).

Take (1.1). Its derivative matrix is zero. The exact finite-dimensional real analytic implicit function theorem applied to (3.4) gives unique small real alpha(t) such that

\[
\rho_t=b+tg+\alpha_0(t)+\alpha_c(t)\cos2\theta+\alpha_s(t)\sin2\theta,
\quad M=0,\quad \alpha(0)=\alpha'(0)=0.
\tag{3.6}
\]

The hypotheses are explicit: the domain map is analytic in these finitely many real parameters, its Jacobian remains positive, the full Q inverse exists by (3.3), and the displayed three-control derivative is invertible. The usual contraction proof of finite-dimensional IFT applies to alpha minus the inverse derivative times M. This is only a qualitative local exact chart. It does not make any rounded finite spectral solve exact, and is not the main outcome.

## 4. Complete original-source derivative, with the moving Gram and weight

The actual circular source coefficients, with m=|n|, are

\[
q_n=-\frac{2i\,i^m}{\pi bH_m^{(1)}(b)}\ne0,\qquad n\in\mathbb Z.
\tag{4.1}
\]

They follow by differentiating the exact disk field
sum i^m[J_m(r)-J_m(b)H_m(r)/H_m(b)]exp(in theta), and using J_mH_m'-J_m'H_m=2i/(pi b). There is no free source coefficient. The m=1 kernel normal span is exactly cos(theta),sin(theta); the full Gram projection z=P_Nq consists of q_1 exp(i theta)+q_-1 exp(-i theta). Put e=q-z. In particular every other incoming/source angular mode remains in e.

Use the fixed Hilbert space L2(b dtheta) and the exact unitary pullback

\[
\widetilde f_t(\theta)=\sqrt{j_t(\theta)/b}\,f_t(\rho_t(\theta)e_\theta),
\quad j_t=\sqrt{\rho_t^2+(\rho'_t)^2}.
\tag{4.2}
\]

This gives the same norm as physical L2(ds) on the whole moving wall. It does not replace a density pullback j_t f by an unweighted function. Normal traces themselves transform as nu0.A grad w / J_Sigma; the additional square root in (4.2) is solely the unitary norm identification.

The actual Euler derivative of U_Omega has boundary value -gq and is outgoing. Since U=0 on the circle, U_rr=-q/b and its tangential derivative vanishes there. Thus

\[
\dot{\widetilde q}=-\Lambda_{out}(gq)-gq/(2b).
\tag{4.3}
\]

The derivative of a kernel field has inner zero data and outer data -g psi. For g without modes 0,2 this datum has no resonant m=1 component. Define the COMPLETE annular Poisson multiplier for m!=1 by

\[
v_m(r)=J_m(r)Y_m(a)-Y_m(r)J_m(a),\quad
\lambda^A_m=v_m'(b)/v_m(b),\quad
\lambda^O_m=H_m'(b)/H_m(b).
\tag{4.4}
\]

There is no m!=1 zero denominator by section 3. The kernel normal derivative under the same pullback is -Lambda_A(g psi)-g psi/(2b), modulo a change of basis within N. That basis change and the derivative of Gram coefficients disappear when paired with e, because the coefficients at every geometry solve the FULL Gram normal equations. Therefore the exact derivative is

\[
\frac d{dt}\frac12\|e_{red}(t)\|^2\Big|_0
=2\pi b\operatorname{Re}\sum_{n\ne\pm1}\overline{q_n}
\left[-\lambda^O_{|n|}(g*q)_n
 +\lambda^A_{|n|}(g*z)_n-\frac{(g*e)_n}{2b}\right].
\tag{4.5}
\]

All series are absolutely convergent, with the factorial tail bounds in section 8. Both real phases are present. The summation never divides by q(theta). The second term is the actual changing normal-trace subspace; freezing it would give a different derivative. Formula (4.5) is not an optimization over free physical loads.

For a pure sine control the derivative vanishes exactly by reflection: e and the unperturbed source are even; the differentiated term is odd. For cos3 the enclosed derivative of the norm is [3.3938209328,3.5251887341]. Consequently (1.1) has the negative derivative in (1.2). This is genuine source improvement on the exact manifold (3.6), not on the rounded C003 chart.

### The actual nonlinear spectral compensation

Use kernel basis R1(r)cos(theta), R1(r)sin(theta), where R1=J1/J1'(b), so their outer normals are cos,sin. Write alpha=t² beta+O(t³). If w_i is the first Euler derivative, then w_i|Sigma=-g psi_i and partial_r w_i=-Lambda_A(g psi_i), modulo kernel gauge. The second-order boundary datum is

\[
v_i|_\Sigma=g\Lambda_A(g\psi_i)-\beta\psi_i+g^2\psi_i/(2b).
\]

Solvability against both complete kernel modes gives the three real equations

\[
\int\beta\psi_i\psi_j\,d\theta
=\int[g\psi_j\Lambda_A(g\psi_i)+g^2\psi_i\psi_j/(2b)]\,d\theta.
\tag{4.6}
\]

Only finitely many nonresonant modes enter (4.6) because g is a polynomial; each multiplier nevertheless solves the full radial boundary problem. Orthogonality for (1.1) gives beta_c=beta_s=0 and

\[
\beta_0=\tfrac14(\lambda^A_2+\lambda^A_4)
 +\tfrac1{16}(\lambda^A_3+\lambda^A_5)+\frac5{16b}.
\tag{4.7}
\]

The discovery evaluation is beta0=-1.657040712183. These are REAL wall corrections. The second-order formula does not assert that its quadratic truncation is exactly locked.

## 5. Recompute the complete physical output: its slope has the opposite sign

With the original normalization the disk-pair residual coefficients are

\[
R_n=4i\left[\frac{J_m(a)}{H_m(a)}-\frac{J_m(b)}{H_m(b)}\right].
\]

The inner obstacle is fixed. The outer derivative has outgoing datum -gq, so the derivative of R is the outgoing response to +gq:

\[
\dot R_n=-4i(-i)^m(g*q)_n/H_m(b),
\quad \frac d{dt}\frac12\|R\|^2=2\pi\operatorname{Re}\sum_n\overline{R_n}\dot R_n.
\tag{5.1}
\]

The compensators have alpha'(0)=0, so they add no first-order term. The sine4 contribution is again orthogonal by exact parity. The outward calculation for cos3 gives derivative of ||R|| in [-4.144310740,-4.035563006]. Changing its sign as in (1.1) proves (1.3). This is a complete angular output calculation; no observation-angle collocation defines its norm.

Thus for sufficiently small positive t on the EXACT real manifold, the source residual strictly decreases but the actual full physical discrepancy strictly increases. This reconstructs the practical content of the nonzero transport term in (2.2) in a particular legal family. It is not a contradiction to the bounded forward implication from a source zero, and it does not claim the source norm is useless. It does prevent treating this source descent as a physical contraction.

For comparison, the favorable source slope extrapolated linearly would need a parameter of order 6.51/3.46=1.88 to reach zero. Such an extrapolation is not valid mathematics beyond its local chart. The only paid Schur neighborhood is a small-strain sufficient neighborhood, while the nonlinear trace and geometry costs grow. No executable continuation budget of that order has been proved.

## 6. Executed nonlinear experiment and all unpaid errors

`nonlinear_probe_001.js` makes actual real radial changes and solves three finite spectral equations for alpha on each new geometry. It reconstructs two real Helmholtz trial fields using m<=16, and independently recomputes the original coefficient-one exterior field with |n|<=26 outgoing Hankel terms. Full complex least squares is used; both phases and all fitted modes are retained. The whole finite far-field norm is obtained by Parseval. The source projection uses a fresh full-circle sampled Gram on the same changed wall, with exact normal and arclength formulas for that wall.

| t | alpha0 | source projection diagnostic | finite complete far-field norm | sampled kernel wall defect |
|---:|---:|---:|---:|---:|
| 0 | 0 | 6.51343445 | 24.17898515 | 1.34e-14 |
| .005 | -0.00004141858 | 6.49614680 | 24.19970283 | 1.90e-13 |
| .01 | -0.00016558519 | 6.47890097 | 24.22094437 | 5.63e-12 |
| .02 | -0.00066092399 | 6.44468986 | 24.26492565 | 1.79e-10 |
| .05 | -0.00407124683 | 6.34679625 | 24.40758788 | 1.71e-8 |

Every row is DISCOVERY, not an interval endpoint or an exact double resonance. Negative t=-.005 is also preserved and reverses the source movement. At .05 the separately fitted exterior trace errors are about 1.36e-7 in sampled L2 and 5.28e-7 in sampled tangential H1 seminorm. Sampling does not enclose them. A tiny reduced matrix is not the full spectral condition: the omitted modes and the entire residual wall trace have NOT been certified. The computed Gram is not asserted to be the exact full-kernel Gram at those rounded geometries.

A single complementary-mode sensitivity check raises the spectral degree from 16 to 24. At t=.05 the sampled kernel wall defect drops to 1.24e-11, while the source diagnostic changes by about 2.3e-12 and the far-field value by less than 1e-12. This addresses the observed finite-complement defect; it is not independent review, an enclosure of all remaining modes, or exact spectral locking. Both runs and all rows are preserved separately.

In particular a homogeneous trial shell w with nonzero outer trace r cannot simply be treated as a zero-Dirichlet eigenfunction. Subtract a smooth collar lift ell of its complete r. Then u=w-ell has zero boundary but retains

\[
f=Lu=-L\ell,\qquad
e_{aug}=\partial_\nu w-\partial_\nu\ell-q_\Omega.
\tag{6.1}
\]

All lift derivatives, the original forward error, and unretained tails must be paid before applying (2.1). They are unpaid for the nonlinear rows. This is why no exact-locking or full physical endpoint certificate is inferred from this table. No further large certificate of these far-from-root rows is proposed.

The explicit decimal geometries in the JSON remain legal regardless of their spectral accuracy. With |t|<=.05 and the displayed alpha values, all outer radii stay within approximately [6.936,7.096], the wall gap is greater than 3.10, the common core B3 is strictly inside D, and the support is within B7.10. The elementary bounds |rho'|<=5|t|+2(|alpha_c|+|alpha_s|), |rho''|<=17|t|+4(|alpha_c|+|alpha_s|) give a positive reach by

\[
\operatorname{reach}\ge4m^2/[\pi^2(R+2L+K)].
\tag{6.2}
\]

Indeed a shortest angular separation s<=pi gives chord²>=4m²s²/pi², while the normal Taylor remainder bounds twice the normal chord component by (R+2L+K)s²; this implies uniqueness of nearest points within (6.2). Thus both local curvature and nonlocal wall approaches are controlled.

For the positive-t waypoint sequence in the table, the summed coefficient variations give cumulative radial displacement at most .07960, cumulative first-angular-derivative cost below .25105, and cumulative second-angular-derivative cost below .85209. Piecewise linear interpolation between these coefficient waypoints has the same legal geometry protection: wall gap >3.10, common core margin >.8317, support <7.10, and outer reach >2.30, all divided by k in physical units. This interpolated path is NOT asserted to be spectrally locked. Every finite Fourier endpoint is C-infinity. No infinite iteration or C-infinity limiting endpoint is claimed. All outgoing trial singularities are at the origin, strictly inside the fixed core.

## 7. A different obstruction: phase winding of the whole normal source

### Reflection exclusion, before optimizing a symmetric family

Suppose both walls are invariant under reflection in the line parallel to d and their complete locked real kernel has exactly one even and one odd mode. The plane p and its actual fields are even by exterior uniqueness. A hypothetical same-data annular field would therefore have both real phases in the one-dimensional real even eigenspace. This is impossible: if a Re U+b Im U vanishes on an open annular set, real Helmholtz unique continuation makes it vanish throughout G_D. Along x=td at infinity it equals a cos(kt)+b sin(kt)+O(t^-1/2), which cannot vanish identically for (a,b)!=0. Hence the entire stated reflection-preserving locked class is excluded. This is why a negative cosine derivative is not a terminal opportunity by itself.

### Winding theorem for a complete two-dimensional kernel

**Statement.** Let a legal strictly nested pair have complete real kernel K of dimension exactly two, and choose any real basis phi1,phi2. On its outer wall define Psi=(partial_nu phi1,partial_nu phi2). Suppose Psi never vanishes and has nonzero winding around zero, whereas the actual original complex q never vanishes and has winding zero. Then e_red!=0 and the pair cannot have equal original far fields. In fact

\[
\inf_{c\in\mathbb C^2}\|q-c_1\Psi_1-c_2\Psi_2\|_{L^\infty(\Sigma)}
\ge\min_\Sigma|q|>0.
\tag{7.1}
\]

**Proof.** Identify a complex combination with the real linear map L:R²->R² whose columns are (Re c_i,Im c_i). If L is invertible, L Psi has winding sign(det L) times the nonzero winding of Psi. If L is singular, L Psi has a zero: a nonzero-degree circle map meets every ray, in particular the directions in ker L; the zero map is immediate. If the sup difference from q were smaller than min|q|, the straight interpolation from q to L Psi would remain nonzero, so L Psi would be nonzero and would have the same winding zero as q. Both alternatives contradict this. The full source criterion (2.3) completes the exclusion. A real basis change changes the winding only by orientation, so the condition is basis-independent. QED.

This is a whole-wall, both-phase obstruction. It permits normal zeros in the original problem; their absence is explicitly a hypothesis on this scoped component, never silently imposed on the target.

It also gives a fixed full-wall L2 floor once derivative/Gram bounds are supplied. For the actual Gram minimizer c, ||c||<=||q||_2/sqrt(lambda_min G). If L_e bounds the arclength derivative of q-c.Psi and eta=min|q|, put r=min(length(Sigma)/2,eta/(2L_e)). Formula (7.1) and the Lipschitz bound give ||e_red||_2²>=eta²r/2. For L_e=0 use the constant-function bound. A sufficient L_e is ||partial_s q||_infinity+||partial_s Psi||_infinity ||q||_2/sqrt(lambda_min G). This lower bound does not rely on a small interior probe.

### Application to the exact annulus and continuation gate

At the exact annulus, Psi can be normalized to (cos theta,sin theta), so it is nonzero of winding one. The computation in section 8 gives the author interval lower bound

\[
\min_\theta|q_b(\theta)|>0.0008014.
\tag{7.2}
\]

The actual minimum is numerically about .0079554; the wider strict bound is the carrying one. Exact reflection q_b(theta)=q_b(-theta) makes its winding zero: the second half of the parameter circle retraces the first in reverse. The scalar arclength weight in (4.2) is positive and changes neither winding.

Along any continuous exactly locked family with isolated complete kernel of rank two, choose a continuous real basis. As long as both q and Psi stay nonzero, their integer windings cannot change. Therefore the whole such component through the annulus is excluded. Smooth forward and kernel regularity ensure a genuine neighborhood with these properties. This includes asymmetric deformations, so it goes beyond the reflection test and beyond the old thin radial band.

The nonlinear discovery rows retain sampled source winding zero and normal-pair winding one. At t=.05 their sampled minima are about .0076828 and .83097. These samples do not independently certify winding or an exact spectral manifold there; they are consistent with, but not premises of, the theorem.

**First escape event required by this mechanism:** any path from this annular component to an exact same-data endpoint must encounter q(theta)=0 somewhere, Psi(theta)=0 somewhere, or loss/change of the isolated two-dimensional full cluster. A source zero or simultaneous conormal zero at an isolated wall point is NOT forbidden by unique continuation, which would require zero Cauchy data on an open patch. Nothing here excludes such events or claims a global uniqueness theorem. Their possibility is precisely the boundary of the new diagnosis.

## 8. Arithmetic proof boundary, full tails, sources and reproduction

`source_probe_001.js` uses ordinary binary64 series and is discovery only. Its first execution failed on a ternary-operator typo before producing a result; the original failure log is preserved. The typo was repaired and the successful run is separately logged. `nonlinear_probe_001.js` is also discovery only, as section 6 specifies.

`interval_screen_001.js` uses next-up/down interval arithmetic for the carrying circular screen and derivative signs. Pi is enclosed by Machin's formula 16 atan(1/5)-4 atan(1/239), with alternating-series remainder. Logs use 2 sum t^(2j+1)/(2j+1), t=(x-1)/(x+1), plus its geometric tail; powers of two reduce log(100000). Euler's constant is enclosed by H_N-log N-1/N<gamma<H_N-log N, N=100000, a direct integral comparison of the harmonic tail. The broad gamma interval is intentional and accounts for much of the enclosure width.

The complete formulas used for positive real x and integer n>=0 are

\[
J_n(x)=\sum_{j=0}^\infty\frac{(-1)^j(x/2)^{n+2j}}{j!(n+j)!},
\]
\[
Y_n(x)=\frac2\pi\log(x/2)J_n(x)
-\frac1\pi\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}(x/2)^{2j-n}
-\frac1\pi\sum_{j=0}^\infty
\frac{(-1)^j(H_j+H_{n+j}-2\gamma)(x/2)^{n+2j}}{j!(n+j)!}.
\tag{8.1}
\]

The finite sum is empty for n=0. Their ODE follows by termwise substitution, and the Wronskian constant follows from the leading terms at zero. Thus the identities used are reconstructed from the displayed convergent series, rather than an unread imported shape theorem. Source identifiers: paper_id=NIST-DLMF, formula_ids=10.2.1,10.2.2,10.8.1,10.5.3; arXiv_id=not applicable. The primary pages [10.2](https://dlmf.nist.gov/10.2), [10.8](https://dlmf.nist.gov/10.8), [10.5](https://dlmf.nist.gov/10.5), and positive-zero notation in [10.21(i)](https://dlmf.nist.gov/10.21#i) were actually read. No theorem from arXiv:2309.00273 is imported; its abstract-only historical status is preserved.

The intervals enclose (8.1) through index 64. With x<7.02 and n<=32, the next-term ratio is less than 12.321/(65²)<.003. Twice the next absolute J term bounds its entire remainder. Bounding the harmonic multiplier by 2j+n+2 and summing a linear factor against this ratio makes the implemented 400-times J remainder bound valid for the Y regular series. All finite negative-power terms are retained.

For large orders put z_max=3.51. The negative-power part of Y_n has one sign and leading magnitude (n-1)! z^-n/pi. The absolute regular part divided by that leading magnitude is bounded, for n>=23, by

\[
2(n+7)\frac{3.51^{2n}}{n!(n-1)!}<\tfrac12,
\]

with the inequality decreasing thereafter. This follows by bounding the J/regular-series absolute sum with exp(z_max²/(n+1))<2, H_n<=n and log(z_max)<2. Consequently

\[
|q_n|\le\frac4{7.01}\frac{3.51^n}{(n-1)!}\quad(n\ge23).
\tag{8.2}
\]

The ratio beyond n=31 is at most 3.51/31. It bounds both the full source tail beyond |n|=30 and its angular derivative. The output bounds are about 3.90e-16 and 1.22e-14 respectively; safely rounded upper statements are 4e-16 and 1.3e-14. The final program uses the slightly looser prefactor 4/7 and interval operations throughout this tail computation.

For the finite negative-power sum, the ratio of successive absolute terms is z²/[(n-j-1)(j+1)]<=z_max²/(n-1). Hence its upper factor relative to its leading term is at most 1/[1-z_max²/(n-1)], which is less than 1.901 for n>=27. The preceding regular-series bound is already less than .01 times the leading term, as is |J_n|, so .99 times the leading term <= |H_n| <= 2 times that term. The adjacent leading-term ratio is 2n/b. From H_n'=nH_n/b-H_(n+1) we obtain |lambda_n^O|<6n/b<n for n>=27. (A tempting exponential upper bound for the finite negative-power sum was discarded; its denominators decrease with j.)

The omitted rows in the finite derivative sums are therefore bounded by sums of n times products of (8.2); the code uses the very loose enclosing allowance 1e-10 before the 2pi b multiplier. In the worst case, n=27 couples only to orders at least 23; (8.2) bounds those two source factors by 8e-13 and 2e-9, and the remaining terms decrease geometrically. The finite g*z term has no such tail. The far-field sums use |J_n/H_n|<=4pi z_max^(2n)/(n!(n-1)!), with the same 1e-10 allowance more than sufficient. Thus the physical incoming plane and output are not truncated objects.

For (7.2), all Fourier coefficients through |n|=30 are interval-enclosed. The complete q is evaluated on 32768 equally spaced angles with enclosed cosines; each between-node value is paid by the complete derivative bound times pi/32768 and by (8.2). The minimum grid modulus lower bound is .0026671147, the angular derivative upper bound is 19.460079, and subtraction gives (7.2). This is a continuous full-circle enclosure, not a sampled nonvanishing claim. The circle winding then follows from exact parity, not numerical winding accumulation.

These are author executable arithmetic claims. They have not received independent interval-code/PDE review. The full nonlinear rows have no such enclosure. A verifier or Lean build was neither invoked nor simulated.

Reproduce with Node, from this workspace:

```
node results/cb2d/CB2D-R001-20261016/source_probe_001.js
node results/cb2d/CB2D-R001-20261016/interval_screen_001.js
node results/cb2d/CB2D-R001-20261016/nonlinear_probe_001.js 16
```

## 9. Scope, first unsupported step and next decision

U: not established. B: no exact original-plane counterpair. Certified near-root: none. Finite advance: an author analytic local source decrease on an exactly defined locked family, accompanied by a physical far-field increase; no certified numerical geometry endpoint. Diagnostics: complete spectral isolation, exact source/physical derivative comparison, executed nonlinear discovery, reflection exclusion and the new conormal/source winding obstruction. General N2/X2/X0/M: unresolved, with no promotion.

The FIRST UNPAID STEP is a **protected nonlinear crossing out of the winding-mismatched component**, through an actual q zero, a simultaneous kernel-normal zero, or a fully reconstructed cluster change, with complete source/output and geometry costs controlled. Even such a crossing would not itself supply a root. A further small descent that stays inside this component does not address that step.

The original fixed k,d, coefficient-one p, two real phases, all walls, source zeros, kernels, tails and actual domains remain unchanged. All outputs are within the requested results directory. No Git, Goal, memory/search service, direct store, shared service, permission change, role creation or nested model call was used. There is no mature whole U/B/general-branch candidate to submit for whole-problem verification. Stage completion is not round completion.
