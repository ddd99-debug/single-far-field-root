# C081 C2 — actual exclusive-domain spectral gap and radial departure barrier

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded C2 support. This is a complete scoped argument, not a solution of the original arbitrary-obstacle problem. No independent verifier has been called by C2. The sole terminal lane verdict is CHECKPOINT; the original problem remains UNRESOLVED.

The raywise Poincare mechanism is standard and has thin-domain historical antecedents; no novelty claim is made for that general inequality. The added carrying input is the exact current beta2 directed-width certificate, its complete-eigenspace/actual-phase interpretation, and the quantitative departure barrier. Preliminary projection and Fredholm attempts, including their precise failures, are preserved in ATTEMPTS_AND_FAILURES.md.

## Exact scope and notation

First work at \(k=1,d=e_3\). The incidence is exactly \(p(x)=e^{ix_3}\), with coefficient one. The two total fields \(U_\pm=p+u_\pm^s\) are the actual separate sound-soft exterior solutions for the two current obstacles. Only \(u_\pm^s\) is outgoing.

The current surfaces are
\[
x=\pm2e_3+r_\pm(\mu)\omega,\qquad
\mu=\omega_3,\quad
r_\pm(\mu)=6+\sum_{j=0}^8\beta_{\pm,j}B_j^8((1+\mu)/2).
\]
The exact decimal rationals are
\[
\begin{aligned}
\beta_+={}&[-0.03787222063511271,\;0.8769244502230195,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2],\\
\beta_-={}&[-0.2,\;0.6123484839476737,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;-0.2,\;1.6397690588037537,\;1.8].
\end{aligned}
\]
Here \(B_j^8(t)=\binom8j t^j(1-t)^{8-j}\). These are the exact current beta2 strings, not a sphere approximation or refit.

For origin-radial functions \(\rho_\pm(\omega)>0\), put
\[
\Omega_+=D_+\setminus\overline{D_-},\qquad
L_+=\sup_{\omega\in S^2}(\rho_+(\omega)-\rho_-(\omega))_+.
\]
The geometric region \(\Omega_+\) is the object called the positive exclusive domain \(E_+\) in the task. To avoid conflating region and eigenspace, write
\[
\mathcal E(\Omega_+)=
\{v\in H_0^1(\Omega_+;\mathbb R): -\Delta v=v\text{ weakly}\}.
\]
This is the COMPLETE real Dirichlet eigenspace, including every component and angular mode. On any relatively compact smooth opening patch
\(\Sigma\subset\partial D_+\setminus\overline{D_-}\), define
\[
N_\Sigma(\mathcal E)=\{\partial_{\nu_+}v|_\Sigma:v\in\mathcal E\}.
\]
The actual outside traces selected by the incident plane are
\(g_R=\partial_{\nu_+}\Re U_+|_\Sigma\) and
\(g_I=\partial_{\nu_+}\Im U_+|_\Sigma\). They are not adjustable cavity data.

## Lemma 1 — whole-ray geometry and a uniform radial Lipschitz constant

### Statement

For either current surface, and indeed for every coefficient vector in
\([-1/5,9/5]^9\), the body is strictly star-shaped about the origin. Its origin-radial function \(\rho(\eta)\), \(\eta=\omega_3\), satisfies
\[
19/5\le \rho(\eta)\le49/5,\qquad
|\rho'(\eta)|<220,\quad -1\le\eta\le1
\]
(with one-sided derivatives at the endpoints).

### Proof

Bernstein positivity and its partition of unity give
\(29/5\le r\le39/5\). The Bernstein derivative identity gives
\[
r'(\mu)=4\sum_{j=0}^7(\beta_{j+1}-\beta_j)B_j^7((1+\mu)/2),
\]
so \(|r'|\le8\). Both estimates are exact.

Let the center be \(ce_3\), \(c=\pm2\). At the local radial surface
\(x=ce_3+r\theta\), \(\mu=\theta_3\), an outward nonunit normal is
\[
n=\theta-\frac{r'}r(e_3-\mu\theta).
\]
Consequently
\[
x\cdot n=r+c\mu-\frac{cr'}r(1-\mu^2)
\ge r-2-\frac{16}r
\ge\frac{151}{145}>0. \tag{1}
\]
The body contains \(B_{19/5}(0)\) and lies in \(B_{49/5}(0)\).
Every ray therefore starts inside and finishes outside. Every intersection with the surface is transverse and crosses outward by (1), so it cannot have two intersections: two outward crossings would require an intervening inward crossing. This proves the global origin-radial graph and the radius bounds, without a local-to-global assumption.

For a fixed origin direction of cosine \(\eta\), write
\[
q(s,\eta)=\sqrt{s^2+c^2-2cs\eta},\quad
\mu(s,\eta)=\frac{s\eta-c}{q(s,\eta)},\quad
F(s,\eta)=q(s,\eta)-r(\mu(s,\eta)).
\]
The unique root \(s=\rho(\eta)\) is the required surface point. At this root, \(q=r\ge29/5\) and \(s<10\). By (1),
\[
F_s=n\cdot(x/s)=\frac{x\cdot n}{s}
\ge \frac{151}{1450}>\frac1{10}.
\]
Furthermore
\[
q_\eta=-\frac{cs}{q},\qquad
\mu_\eta=\frac{s}{q}+\frac{cs\mu}{q^2}.
\]
Thus, at the root,
\[
|F_\eta|
\le\frac{100}{29}
+8\left(\frac{50}{29}+\frac{500}{841}\right)
=\frac{18500}{841}.
\]
Implicit differentiation now yields
\[
|\rho'|=\left|\frac{F_\eta}{F_s}\right|
<\frac{185000}{841}<220.
\]
The analytic axisymmetric formulas extend to the pole values, so the same bound holds one-sided there. This proves the lemma. In particular the difference \(\rho_+-\rho_-\) is Lipschitz with constant \(440\).

## Lemma 2 — exact current positive width certificate

### Statement

For the exact beta2 pair,
\[
L_+\le B:=\frac{7627861917771}{3435973836800}<\frac94. \tag{2}
\]
The region \(\Omega_+\) is nonempty.

### Complete computation and proof

The producer source is **certify_radial_width.py**. It uses only integer outward intervals with common denominator \(S=2^{100}\), plus exact Python Fraction arithmetic when converting rational constants and dividing intervals. There is no floating-point input to a certificate assertion.

At each of the 2001 exact points
\(\eta_j=(j-1000)/1000\), \(0\le j\le2000\), it brackets the unique positive and negative surface roots of \(F(s,\eta_j)=0\). Each bracket starts at \(3,10\). At \(s=3\) the point lies inside the body because its distance to the shifted center is at most \(5<29/5\); at \(s=10\) it lies outside because that distance is at least \(8>39/5\). The code also verifies the two signs by interval arithmetic. It performs 38 dyadic bisections, accepting a side ONLY when the entire interval evaluation of \(F\) has the required strict sign. An indeterminate sign raises an exception rather than being guessed.

The interval square root is enclosed by integer isqrt. The radius polynomial is evaluated through all eight de Casteljau stages. The local cosine is intersected with its independently valid geometric range \([-1,1]\); this is justified by the definition of that cosine, not by a numerical assumption.

For every grid point the saved roots satisfy
\[
\rho_+(\eta_j)\in[p_j^-,p_j^+],\qquad
\rho_-(\eta_j)\in[m_j^-,m_j^+].
\]
All 2001 inequalities
\(p_j^+-m_j^-<201/100\) were verified. More precisely, the maximum saved upper bound is
\[
\frac{2535301200484128919103970738176}
{1267650600228229401496703205376},
\]
at \(j=2000\). Every \(\eta\in[-1,1]\) is within \(1/2000\) of a grid point. Lemma 1 therefore proves
\[
\rho_+(\eta)-\rho_-(\eta)
\le \max_j(p_j^+-m_j^-)+\frac{440}{2000}
=\frac{7627861917771}{3435973836800}<\frac94.
\]
This covers every direction, including both poles, without assuming where the true maximum occurs.

**radial_width_certificate.json** contains all 2001 root brackets and the exact integer output. **radial_width_certificate_raw.log** is the real execution log. A second implementation, **replay_radial_certificate.py**, uses independent Fraction interval formulas and a \(2^{-140}\) rational square-root enclosure to recheck all 8004 endpoint signs from the saved brackets. It does not import or call the producer's interval routines. Its actual result is in **radial_width_replay.json** and the accompanying raw log.

Finally on the positive axis,
\[
\rho_+(e_3)=2+6-1/5=39/5,\qquad
\rho_-(e_3)=-2+6+9/5=29/5.
\]
Thus \((29/5,39/5)e_3\subset\Omega_+\), proving nonemptiness. The finite-volume/Lanczos diagnostics are not premises of (2).

## Lemma 3 — all-mode radial Poincaré inequality, including rough seams

### Statement

Let \(D_1,D_2\) be bounded origin-radial bodies with positive continuous radial functions \(a(\omega),b(\omega)\). Suppose
\(\Omega=D_1\setminus\overline{D_2}\ne\varnothing\) and
\[
L=\sup_\omega(a(\omega)-b(\omega))_+<\infty.
\]
Then for every complex \(v\in H_0^1(\Omega)\),
\[
\int_\Omega|\nabla v|^2\ge
\frac{\pi^2}{L^2}\int_\Omega|v|^2. \tag{3}
\]
The same bound holds on each connected component of \(\Omega\). No regularity of an intersection seam is needed.

### Proof

First take \(v\in C_c^\infty(\Omega)\). Along any ray with \(a(\omega)>b(\omega)\), set \(w(r)=rv(r,\omega)\) for \(b(\omega)<r<a(\omega)\). Both endpoint values vanish. Integration by parts gives the exact three-dimensional identity
\[
\int_b^a r^2|\partial_rv|^2\,dr
=\int_b^a|w'|^2\,dr.
\]
Indeed \(rv'=w'-w/r\); the cross term cancels the integral of \(|w|^2/r^2\), and its endpoint term vanishes. The one-dimensional Dirichlet inequality gives
\[
\int_b^a|w'|^2\ge\frac{\pi^2}{(a-b)^2}\int_b^a|w|^2
\ge\frac{\pi^2}{L^2}\int_b^a r^2|v|^2.
\]
For completeness the first inequality follows by the Fourier sine expansion on an interval: the energy of the \(n\)-th coefficient is \((n\pi/(a-b))^2\) times its squared L2 norm; all terms are nonnegative. The smooth compactly supported case follows first and the H01 case by density.

Integrate over \(\omega\in S^2\). The omitted angular energy is nonnegative, proving (3). Approximation by \(C_c^\infty(\Omega)\) extends it to \(H_0^1(\Omega)\), even if the two original surfaces meet tangentially or create nonsmooth seams. Extending a component test function by zero proves the component version.

The Dirichlet variational operator has compact resolvent on any bounded open \(\Omega\): zero extension embeds \(H_0^1(\Omega)\) into \(H_0^1\) of a containing box, whose compact L2 embedding follows from the sine basis and its high-frequency tail bound. Thus (3) applies to the COMPLETE spectrum, not a retained angular sector or a finite spectral matrix.

## Lemma 4 — actual physical phases cannot be dependent in an open exterior set

### Statement

Let \(D\) be any original admissible obstacle, with connected exterior \(G_D\), at fixed \(k>0,d\), and let \(U=e^{ikx\cdot d}+u^s\) be its actual coefficient-one plane-wave total field. On every nonempty open subset of \(G_D\), \(\Re U\) and \(\Im U\) are linearly independent over the real constants.

### Proof

If \(A\Re U+B\Im U=0\), for real \((A,B)\ne(0,0)\), on a nonempty open set, unique continuation makes the same identity hold in \(G_D\). Here no boundary analyticity is needed: if \(f\) solves \((\Delta+k^2)f=0\), then \(e^{kt}f(x)\) is harmonic in one extra real variable. Harmonic mean-value derivative estimates imply interior real analyticity, and the identity principle on overlapping balls gives continuation through any connected open domain.

There is therefore a constant \(\theta\) such that \(e^{-i\theta}U\) is real throughout \(G_D\). Choose points \(x_n=t_nd\) with \(t_n\to+\infty\) and \(kt_n-\theta=\pi/2+2\pi n\). Outgoing scattered fields obey \(u^s(x_n)=O(t_n^{-1})\). Hence
\(\Im(e^{-i\theta}U(x_n))=1+O(t_n^{-1})\), a contradiction. This uses the actual plane wave and cannot be replaced by an arbitrary cavity eigenfield.

## Lemma 5 — strict critical-width exclusion for actual same-data pairs

### Statement

Let \(D_1,D_2\) be two original admissible obstacles that, as an additional hypothesis for this lemma only, are positive radial bodies about a common origin. Use the SAME coefficient-one plane wave at \(k>0,d\). If their full complex far fields agree and
\(\Omega=D_1\setminus\overline{D_2}\ne\varnothing\), then
\[
\sup_\omega(\rho_1(\omega)-\rho_2(\omega))_+>\frac{\pi}{k}. \tag{4}
\]
The assertion is strict: equality is also excluded. The same reasoning applies component by component. If both directed differences are nonempty, (4) holds for both directed widths.

### Proof

The common exterior is connected: the union is a radial body with radius \(\max(\rho_1,\rho_2)\), and any outside point can move outward along its ray and then on a sufficiently large sphere. Equality of far fields implies \(U_1=U_2\) there. To recall the exact implication, their difference is outgoing with zero far field; outside a containing sphere its expansion in spherical harmonics has outgoing spherical Hankel radial coefficients. Each coefficient has a nonzero leading far-field factor, so all coefficients vanish. Interior analyticity then extends zero to the connected common exterior. This is an equality on a physical common exterior, not through a solid.

Consider the actual field \(U_2\) on \(\Omega\), which lies entirely in its physical exterior. It solves Helmholtz there and vanishes on the whole boundary of \(\Omega\): on the part of \(\partial D_2\) this is its own sound-soft condition; on the part of \(\partial D_1\) outside \(D_2\), take exterior traces of \(U_2=U_1\); at an intersection point use continuity and its own boundary value.

We justify \(U_2|_\Omega\in H_0^1(\Omega)\) without silently assuming a regular seam. Smoothness up to the original smooth wall gives bounded first derivatives on the relevant compact set. Extend \(U_2\) by zero across \(D_2\), with a cutoff outside a larger ball. Since its original boundary value is zero, this extension lies in \(W^{1,\infty}\), hence is Lipschitz. It vanishes on \(\partial\Omega\), so
\(|U_2(x)|\le C\,\operatorname{dist}(x,\partial\Omega)\).
Cutting it off in an \(\epsilon\)-layer of that boundary changes its H1 norm by a quantity tending to zero: the derivative of the cutoff is \(O(\epsilon^{-1})\), canceled by the displayed bound, and the measure of the interior layer tends to zero. Each cutoff can be approximated by smooth compactly supported functions in \(\Omega\). This proves membership in H01 and its componentwise version.

Suppose the width is at most \(\pi/k\). Lemma 3 yields
\(\lambda_1(C)\ge k^2\) on every connected component \(C\) of \(\Omega\). The actual \(\Re U_2,\Im U_2\) are Dirichlet eigenfunctions at \(k^2\) on \(C\). Lemma 4 says they are linearly independent on \(C\), so neither can both vanish or be constant-phase there.

If \(\lambda_1(C)>k^2\), this already contradicts the energy identity. At the critical value \(\lambda_1(C)=k^2\), the first eigenspace on connected \(C\) is simple. Here is a proof valid for this possibly nonsmooth bounded domain. A real first eigenfunction is a minimizer of the Dirichlet Rayleigh quotient. Its absolute value is also a minimizer and hence, by first variation, is a weak eigenfunction. Interior elliptic regularity makes this nonnegative function smooth. Since \(-\Delta |v|=k^2|v|\ge0\), the strong minimum principle implies it is strictly positive in connected \(C\). Thus every nonzero real first eigenfunction has no interior zero. If two such eigenfunctions were independent, a real linear combination could be chosen to vanish at an interior point while remaining nonzero, a contradiction. The first eigenspace is therefore one-dimensional. This contradicts the two independent actual phases. Hence width \(\le\pi/k\), including equality, is impossible, proving (4).

No claim is made for arbitrary obstacles lacking a common radial description. In particular this lemma is not a hidden nested reduction of the original target.

## Lemma 6 — exact current Cauchy obstruction and projection

### Statement

For the exact current beta2 pair at \(k=1\),
\[
\lambda_1(\Omega_+)\ge\frac{\pi^2}{B^2}
>\frac{16\pi^2}{81}>1,\qquad
\mathcal E(\Omega_+)=\{0\},\qquad N_\Sigma(\mathcal E)=\{0\}. \tag{5}
\]
These claims apply to the complete eigenspace and every connected component. The orthogonal projection onto \(N_\Sigma(\mathcal E)\) is exactly zero. Neither actual real phase normal trace \(g_R,g_I\) belongs to this zero trace space on any nonempty smooth opening patch \(\Sigma\).

### Proof

Combine Lemmas 2 and 3. The elementary estimate \(\pi>3\) already gives
\(16\pi^2/81>16/9>1\). Thus a Dirichlet eigenfunction at 1 has zero energy norm by testing its equation and (3), and vanishes. This excludes all modes and all components simultaneously. There is no truncated eigenspace to complete.

For either actual real phase \(v=\Re U_+\) or \(v=\Im U_+\), its trace on \(\Sigma\) is zero. If also \(\partial_{\nu_+}v\) vanished throughout a nonempty open patch, extension by zero across that patch would solve Helmholtz distributionally: both possible interface distributions vanish because the Dirichlet and Neumann traces vanish. Elliptic regularity and the harmonic-lift analyticity argument in Lemma 4 imply it is zero on a neighborhood, then on \(G_{D_+}\). This contradicts the plane-wave asymptotic, or Lemma 4. Hence each \(g_R,g_I\) is nonzero as a boundary function on every such patch.

The correct full Cauchy projection residual is therefore
\[
(I-P_{N_\Sigma(\mathcal E)})g_R=g_R\ne0,\qquad
(I-P_{N_\Sigma(\mathcal E)})g_I=g_I\ne0.
\]
The signs of normals agree: on the outer boundary of \(\Omega_+\) lying in \(\partial D_+\), the outward normal of \(\Omega_+\) is \(\nu_+\). This is the same physical field for both phases; no extra incidence or independent complex control is introduced.

The conclusion persists throughout any radial C0 neighborhood for which the positive width stays strictly below \(\pi\). There the COMPLETE kernel and its trace projection remain zero. Thus an eigenspace-based matching correction cannot start at beta2 by tuning coefficients inside a nonexistent resonant eigenspace.

## Hostile tests and rejected implications

1. **Critical equality really needs the physical incidence.** The full annulus \(a<|x|<a+\pi\) has the nonzero Dirichlet solution \(\sin(|x|-a)/|x|\) at \(k=1\), attaining the radial inequality. Therefore the false line “width at most pi implies no Helmholtz eigenfunction” is rejected. At equality, the phase-independence argument in Lemma 5 is essential. For the entirely different standing-wave incidence \(j_0(|x|)=\sin |x|/|x|\), balls of radii \(\pi\) and \(2\pi\) have zero scattered field and equal data; this is an auxiliary countertest of the incidence-blind implication, NOT a pair for the original plane wave.

2. **Large width is not sufficient.** The implication “width greater than pi produces a resonant eigenspace or full Cauchy matching” is not proved and is not used. The new barrier is necessary only. Beyond it, eigenvalue location, complete \(N(\mathcal E)\), both actual phases, and the whole physical exterior response still need to match.

3. **The diagnostic did not become a proof.** The first computational attempt failed with ModuleNotFoundError for numpy. Its source and real error log are preserved. An installed-standard-library finite-volume/Lanczos repair produced approximate lowest axisymmetric values 2.7373, 2.8523, 2.9073 at mesh widths 0.2, 0.125, 0.1. These are neither spectral enclosures nor physical response computations. They only motivated the different, exact all-mode radial argument.

4. **No local injectivity novelty claim.** The initially considered construction of nonzero wall velocities annihilating finitely many complete Hadamard moments is a direct finite-codimension consequence of a known Cauchy-injectivity mechanism. It is not the carrying new result. The actual current region, exact geometry, empty complete eigenspace, and finite radial departure below are the added inputs.

## Dependencies, source exposure, and reproducibility

The exact original input and phase_075/COMMON_INPUT.md were read first; INITIAL_JUDGMENT.md was saved before older mathematical material was consulted. No other current worker draft was read. Subsequently the exact beta strings in phase_074/SUBMITTED_STATEMENT_REQ2.md and portions of SUBMITTED_PROOF_REQ2.md (geometry, physical normalization, and outgoing/shape-derivative discussion) were read. No old phase059–067 proof was used. The prior phase061 novelty warning was received from the lead and obeyed; its historical narrative is not a premise.

All carrying geometric, spectral, phase, and critical-case arguments appear above. The native theorem-search tool was actually called for full Cauchy matching, complete Hadamard conditions, axisymmetric selection, and radial Poincaré. It returned adjacent results, not an applicable theorem used here. Raw results for the Hadamard and radial queries are retained; earlier search outcomes are summarized in native memory. A primary-source PDF, arXiv:2410.19960, *Shape Derivatives of the Eigenvalues of the De Rham Complex for Lipschitz Deformations and Variable Coefficients: Part I*, was downloaded and extracted inside this C2 directory. Its introduction and deformation discussion were read. Its simple/differentiable-branch shape formula is not applicable as a fixed-frequency full-kernel differentiability theorem; none of its results is imported into the proof above. There is no hidden paper theorem or external eigenvalue certificate.

Run, using only the permitted installed interpreter:
~~~powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/C2/certify_radial_width.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/C2/replay_radial_certificate.py'
~~~
The first command regenerates the exact geometry certificate; the second independently checks all saved root endpoint signs. The Lanczos source need not be run to reproduce any theorem claim. No package installation, new runtime, model session, service action, verifier call, Git action, or Goal action occurred.

## Scoped theorem — finite departure required from the actual beta2 pair

### Statement

Fix the original \(k>0,d\in S^2\) and coefficient-one incident plane wave. Let the current pair be the physical image \(k^{-1}R D_\pm^2\) of the exact beta2 domains stated above, where \(R\) is orientation-preserving orthogonal and \(Re_3=d\). Its positive exclusive domain has complete Dirichlet spectral bound
\[
\lambda_1(\Omega_{+,\mathrm{phys}})
\ge \frac{k^2\pi^2}{B^2}>\frac{16\pi^2k^2}{81}>k^2,
\quad B=\frac{7627861917771}{3435973836800}<\frac94.
\]
Consequently its complete eigenspace at \(k^2\), and the full normal-trace space of that eigenspace, are zero. They cannot match either of the two actual real-phase normal traces of its coefficient-one plane exterior field.

Let \(\widetilde D_\pm\) be any admissible common-origin radial endpoint pair in the same physical coordinates. Assume its positive exclusive domain is nonempty; retaining the assigned exclusive ball \(P_+\) is one sufficient way to ensure this. If the two endpoint full complex far fields for the SAME original plane wave agree, then, for their origin-radial functions,
\[
\|\widetilde\rho_+-\rho_+^2\|_\infty+
\|\widetilde\rho_--\rho_-^2\|_\infty
>\frac{\pi-B}{k}>\frac{\pi-9/4}{k}. \tag{6}
\]
In particular at least one obstacle has origin-radial C0 departure greater than
\((\pi-B)/(2k)\), hence greater than \((\pi-9/4)/(2k)\).
For any piecewise C1 path of such radial functions joining the current pair to that endpoint, the sum of the integrated L-infinity radial speeds is greater than the right side of (6). The same conclusion holds for an absolutely continuous path when speed means its L-infinity metric speed. This is a radial-coordinate cost, not an unproved conversion to a normal-speed cost.

### Proof

The normalized spectral conclusion is Lemma 6. Under \(x=k^{-1}Ry\), lengths divide by \(k\), Dirichlet eigenvalues multiply by \(k^2\), and the incident \(e^{iy_3}\) becomes exactly \(e^{ikx\cdot d}\). The outgoing asymptotic \(u^s(y)=e^{i|y|}f(\widehat y)/|y|+O(|y|^{-2})\) becomes
\(u_{\mathrm{phys}}^s(x)=e^{ik|x|}k^{-1}f(R^T\widehat x)/|x|+O(|x|^{-2})\).
Thus the unit incident amplitude is unchanged, and full far-field equality is preserved exactly.

For a proposed same-data radial endpoint, Lemma 5 requires its positive directed width to exceed \(\pi/k\), including exclusion of the critical equality case on every nonempty component. The elementary triangle inequality yields
\[
\widetilde L_+\le L_+^2+
\|\widetilde\rho_+-\rho_+^2\|_\infty+
\|\widetilde\rho_--\rho_-^2\|_\infty,
\qquad L_+^2\le B/k.
\]
Combining these gives (6). The maximum-departure conclusion follows because the maximum of two nonnegative numbers is at least half their sum. For an absolutely continuous path, each endpoint norm difference is bounded above by the integral of its radial L-infinity speed, proving the final assertion.

This theorem excludes current matching and a definite radial neighborhood of it. It neither constructs an endpoint beyond that neighborhood nor excludes arbitrary original obstacles that do not share a radial description. The first open physical arrow is: produce a legal same-unit-plane endpoint beyond the necessary width barrier with complete full Cauchy matching, or prove a further obstruction there. The original arbitrary-topology alternative remains unresolved.
