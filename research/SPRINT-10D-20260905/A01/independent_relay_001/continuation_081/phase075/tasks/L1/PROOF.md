# C081 L1: exact forward bounds and shape differentiation at actual walls

RH_MODE=RETHLAS_ONLY. Exposure=HISTORY_AWARE. Author support only; no independent verifier was invoked. This document does not prove original-class uniqueness or construct a same-data pair.

## 1. Imported continuum inverse estimate, with exact conventions

Source: S. N. Chandler-Wilde and P. Monk, *Wave-number-explicit bounds in time-harmonic scattering*, SIAM J. Math. Anal. 39(5) (2008), 1428–1455, DOI 10.1137/060662575; paper_id=CWMonk2008; theorem_id=Corollary 4.4, with Assumption 3 and Theorem 4.3/Lemma 4.5. No arXiv identifier used. Primary author manuscript downloaded from https://centaur.reading.ac.uk/1386/1/wavenumberexplicit.pdf; local downloads/ChandlerMonk2008.pdf and .txt. Printed manuscript pages 20–25, entire Assumption 3, Theorem 4.3, Corollary 4.4, and proof of Lemma 4.5 read.

The domain is a bounded star-shaped obstacle in dimension n=2 or 3. After choosing the star center as origin, its boundary is a positive Lipschitz radial graph f on S^(n−1), piecewise C² on finitely many open spherical patches whose complement has surface measure zero. This is Assumption 3. Let ν point out of the obstacle, R0=maxΓ |x|,
δ−=infΓ x·ν>0, δ+=supΓ x·ν, δ*=supΓ |x−(x·ν)ν|, ignoring the zero-measure singular set when necessary, and θ=R0/δ−.

For Φ_k(x,y)=exp(ik|x−y|)/(4π|x−y|) in 3D, set
Sψ(x)=2∫Γ Φ_k(x,y)ψ(y)ds_y,
Kψ(x)=2∫Γ ∂ν(y)Φ_k(x,y)ψ(y)ds_y,
A=I+K−iηS.
The source's A' is the transpose-type direct operator I+K'−iηS. In particular S and K here have a factor 2 compared with undoubled layer operators.

Corollary 4.4, complete displayed estimate: under Assumption 3, η=k>0 and kR0≥1,
\[
 \|A^{-1}\|_{L^2\to L^2}=\|(A')^{-1}\|_{L^2\to L^2}
 \le \frac12+
 \left[
 \left(\frac{\delta_+}{\delta_-}+\frac{4(\delta^*)^2}{\delta_-^2}\right)
 \left(\frac{2\delta_+}{\delta_-}
       +\frac{(n-2)R_0}{\delta_-}
       +\frac{(\delta^*)^2}{\delta_-^2}\right)
 +\frac{9R_0^2}{2\delta_-^2}
 \right]^{1/2}
 \le \frac{1+\theta(4\theta+4n+1)}2.
\]

Proof mechanism actually read: for a dense class of densities define the single-layer potential u and g=A'φ/2. Jump relations give φ=∂νu−−∂νu+, while the interior impedance relation is ∂νu−−iηu=g. Green's identity bounds ||u||≤||g||/|η| and ||∂νu−||≤||g||. Interior and exterior Rellich identities, star-shaped positivity x·ν≥δ−, and the outgoing flux estimate bound the tangential gradient and ∂νu+. Adding the two normal derivative bounds gives Theorem 4.3. Corollary 4.4 substitutes η=k and kR0≥1. This proof concerns the forward boundary integral operator; it does not invert the map from real boundary shapes to far fields.

## 2. Uniform inverse bound below 31 throughout the implemented coefficient box

### Statement and hypotheses

Let c be either fixed center ±2e3, and let
\[
 D=\{c+\rho\omega:0\le \rho<r(\omega)\},\qquad
 r(\omega)=6+\sum_{j=0}^8\beta_j B_j^8((1+\omega\cdot e_3)/2),
\]
where every β_j lies in [-1/5,9/5]. At normalized k=η=1 the source-normalized full continuum operator A on this actual Γ=∂D satisfies
\[
 \|A^{-1}\|_{L^2(\Gamma)\to L^2(\Gamma)}<773/25<31.
\]
More generally the same result holds for any positive C∞ radial graph, without axial symmetry, satisfying 29/5≤r≤39/5 and ||∇_S r||∞≤8.

### Proof

Bernstein polynomials are nonnegative and sum to one, hence 29/5≤r≤39/5. Differentiation in μ=ω·e3 gives
\[
 r_\mu=4\sum_{j=0}^7(\beta_{j+1}-\beta_j)B_j^7((1+\mu)/2).
\]
Since |β_(j+1)−β_j|≤2, |r_μ|≤8; because |∇_S μ|≤1, |∇_S r|≤8. For the general nonsymmetric envelope this is a hypothesis.

The outward unit normal is
\[
 \nu=\frac{r\omega-\nabla_Sr}{\sqrt{r^2+|\nabla_Sr|^2}}.
\]
Use coordinates centered at c for the imported theorem. Then
\[
 \delta_-\ge\frac{(29/5)^2}{\sqrt{(39/5)^2+8^2}}
 =\frac{841}{5\sqrt{3121}},\quad R_0\le39/5.
\]
Consequently θ≤39√3121/841<2184/841<13/5, using 3121<56² and 10920<10933. Also R0≥29/5>1, so kR0≥1. The graph is smooth and positive and hence satisfies Assumption 3. At n=3, the increasing bound of Corollary 4.4 gives
\[
 \|A^{-1}\|\le \frac{1+\theta(4\theta+13)}2
 <\frac{1+(13/5)(52/5+13)}2=\frac{773}{25}<31.
\]
This proof uses neither the actual current field nor any spherical approximation. Translation of the star center is legitimate because the kernel and surface norms depend only on relative positions. It does not change the incident coefficient. No inverse-scattering uniqueness inference is made.

### Scope and first open arrow

The bound covers each actual current Bernstein endpoint if its supplied coefficients satisfy the box, every coefficient-box segment, and the stated nonsymmetric radial envelope. It does not cover the entire permitted endpoint family, which imposes no gradient bound, or arbitrary original obstacles. No derivative coercivity or surjectivity follows.

## 3. Derivative existence and unambiguous actual-wall Hessian

Primary differentiability sources read:

* Roland Potthast, *Fréchet differentiability of boundary integral operators in inverse acoustic scattering*, Inverse Problems 10 (1994), 431–447; DOI 10.1088/0266-5611/10/2/016; paper_id=Potthast1994, theorem_id=Theorem 7 and Corollary 2; no arXiv identifier used. Original C² obstacle boundary, fixed entire incident Helmholtz field, sufficiently small C² boundary displacement. The derivative is the outgoing exterior Helmholtz solution with trace −(h·ν)∂νU on the actual boundary. Definitions and proof of Theorem 7 read; its layer-limit calculation is printed explicitly for k=0 and says the k≠0 calculation is analogous. This is disclosed rather than silently strengthened.
* Martin Costabel and Frédérique Le Louër, *Shape derivatives of boundary integral operators in electromagnetic scattering. Part I: Shape differentiability of pseudo-homogeneous boundary integral operators*, IEOT 72 (2012), 509–535; DOI 10.1007/s00020-012-1954-z; paper_id=CostabelLeLouer2012, arXiv:1105.2474; theorem_id=Theorem 4.5, Corollary 4.6, Theorem 4.8, Examples 4.10–4.11. Despite the title, the acoustic kernels are treated explicitly. Definitions 2.1–2.3 and 3.1–3.4, shape pullbacks in §4.1, proofs of Theorem 4.5/Corollary 4.6/Theorem 4.8 and the acoustic examples were read.

Theorem 4.5's exact assumptions: with Γ a smooth closed hypersurface, r a small C∞ deformation, and f(r;x,y)=k_r(y+r(y),x+r(x)−y−r(y))J_r(y), assume (i) pointwise C^(p+1) Gateaux differentiability away from x=y and (ii) f and all deformation derivatives of orders 1 through p+1 remain pseudo-homogeneous kernels of class −m. Then r↦τ_r K_(Γ_r)τ_r^(−1) is C^p Gateaux differentiable from the deformation neighborhood into L(H^s(Γ),H^(s+m)(Γ)) for every real s; its p-th derivative is the integral with kernel d^p f. Here pseudo-homogeneous class −m is a kernel singularity/order condition in Definitions 2.1–2.3, not geometric homogeneity of the obstacle. The acoustic fundamental solution and smooth-boundary double-layer kernels have class −1. Proof uses kernel Taylor expansion with integral remainder and a uniform operator bound on the remainder. Corollary 4.6 treats G(x−y) kernels to all orders; Example 4.11 treats the changing normal in the acoustic double layer.

Theorem 4.8 gives all-order differentiability of potentials on fixed compact subdomains away from Γ; each differentiation can lose one Sobolev order near Γ. For smooth data and smooth Γ, this loss does not prevent a fixed finite number of derivatives. Restricting to a finite-dimensional smooth chart, composing these operators with the smooth inverse A_r^(−1), and applying the smooth far-field kernel gives the ordinary C² parameter derivatives used below. This application is a direct composition argument, not a claim that Gateaux differentiability alone gives an arbitrary Banach inverse theorem.

### Normal-graph identity, derived here

Fix any actual admissible smooth obstacle D and its actual total field U=p+u^s. Let h,g be real smooth scalar functions on Γ; fix the affine normal graph x↦x+(th+sg)ν(x), where ν is the base normal. Let v_h=∂_t u^s_(t,0)|0 and w_hg=∂_t∂_s u^s_(t,s)|0, with Eulerian derivatives interpreted on common exterior compact subsets and extended to the smooth boundary by the differentiated BVP.

Differentiate U_(t,s)(x+(th+sg)ν)=0:
\[
 v_h|_\Gamma=-h\,q,\qquad q=\partial_\nu U.
\]
The mixed derivative gives
\[
 w_{hg}|_\Gamma=-h\partial_\nu v_g-g\partial_\nu v_h-hg\partial_{\nu\nu}U.
\]
Since U|Γ=0, its surface Laplacian vanishes. In signed normal coordinates the Helmholtz equation at Γ reads ∂ννU+H∂νU=0, where H=div_Γν (the sum of principal curvatures). Therefore
\[
 w_{hg}|_\Gamma=-h\partial_\nu v_g-g\partial_\nu v_h+Hhgq.
\]
Both v and w solve (Δ+k²)v=0 in the actual exterior and are outgoing; their far fields are the first and second derivatives of the far-field map. This contains both feedback terms. Omitting them changes the Hessian.

For an affine vector displacement chart x↦x+tV(x)+sW(x), including the radial coefficient chart at a nonspherical base, the correct trace is instead
\[
 v_V=-V\cdot\nabla U,\qquad
 w_{VW}=-V\cdot\nabla v_W-W\cdot\nabla v_V-V^T(\nabla^2U)W.
\]
A radial direction at a nonspherical base need not be normal. One cannot silently replace this chart by the fixed normal chart at second order.

For F=F_+−F_− and J=||F||²/2 in any fixed far-field Hilbert norm, the real-parameter Hessian is
\[
 D^2J[V,W]=\Re\langle DF[V],DF[W]\rangle+
           \Re\langle F,D^2F[V,W]\rangle.
\]
The second term can have either sign. Positivity of the first term is not a nonlinear continuation theorem.

## 4. Exact remainder identity on the actual boundary operators

Let Γ_t be a smooth legal path and T_t:Γ_0→Γ_t its parametrization, with surface Jacobian J_t>0. Use the unitary map
\[
 \mathcal U_t\psi=J_t^{1/2}(\psi\circ T_t):
 L^2(\Gamma_t)\to L^2(\Gamma_0).
\]
Set A_t=U_t A_(Γ_t) U_t^(-1), b_t=−2U_t(p|Γ_t), and let C_t be the physical combined-potential far-field operator composed with U_t^(-1). Then A_tφ_t=b_t and F_t=C_tφ_t hold exactly; all modes and all boundary feedback remain. Unitary conjugacy gives ||A_t^(-1)||=||A_(Γ_t)^(-1)||. Thus §2 provides a uniform bound <31 along every path staying inside its geometric envelope.

Write φ0=A0^(-1)b0, φ1=A0^(-1)(b1−A1φ0), where subscript 1 on A,b,C denotes derivative at zero. Put ΔA=A_t−A0, ΔC=C_t−C0, R_A=A_t−A0−tA1, R_b=b_t−b0−tb1, R_C=C_t−C0−tC1. Direct substitution gives the exact identity
\[
 F_t-F_0-tF'_0=
 R_C\phi_0+t\Delta C\,\phi_1+
 C_tA_t^{-1}(R_b-R_A\phi_0-t\Delta A\,\phi_1).
\]
Indeed A_t(φ0+tφ1)=b_t−(R_b−R_Aφ0−tΔAφ1); subtract this from the exact density equation and then multiply by C_t. No Taylor convergence assertion is needed for this algebraic identity.

On the envelope, it follows that
\[
 \|F_t-F_0-tF'_0\|\le
 \|R_C\|\|\phi_0\|+|t|\|\Delta C\|\|\phi_1\|
 +31\|C_t\|\big(\|R_b\|+\|R_A\|\|\phi_0\|
                    +|t|\|\Delta A\|\|\phi_1\|\big).
\]
This is a concrete certification route, with a known forward inverse bound. It still requires rigorous continuum bounds on actual fields/densities, differentiated kernels and quadrature/whole-wall errors. A finite matrix singular value or truncated angular residual supplies none of these by itself.

## 5. Stronger exclusion of the positive-supersolution route

Source: Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, paper_id=Ikehata2012, arXiv:1912.05139v1; theorem_id=Theorem 1.2 and Proposition 1.1. Entire seven-page text read, including both proofs. Theorem 1.2 assumes an open connected containing set Ω with closure(D)⊂Ω, a real C² positive v on Ω satisfying (Δ+k0²)v≤0, and k≤k0; it gives uniqueness among obstacles in that containing class. Proposition 1.1 says that for a bounded connected open Ω such a positive supersolution at k exists exactly when k²≤λ1(Ω). Its proof restricts to interior exhaustion domains and applies the quotient identity div(v²∇(u/v))=vΔu−uΔv and the maximum principle.

If a proposed common containing set Ω, bounded OR unbounded, contains B_(7/2)(0), then it cannot possess a positive C² supersolution with (Δ+1)v≤0. Its restriction to that bounded ball would imply 1≤λ1(B_(7/2))=4π²/49, whereas π<7/2 gives 4π²/49<1. This rules out every containing-domain positive-supersolution implementation for the entire permitted family defined in phase_074/PERMITTED_FAMILY_AND_SCREEN.md, not only balls, slabs and cylinders. It does not rule out physical equality or all uniqueness mechanisms.

Ikehata §1.1 also reconstructs the second-eigenvalue argument: a same-data discrepancy component supports U and its conjugate as linearly independent Dirichlet eigenfunctions, hence k²≥λ2(component)≥λ2(container). The original Gintides2005 PDF was not obtained: the publisher response was CAPTCHA HTML, preserved. No claim about an unseen original theorem's full hypotheses is made.

The permitted family's additional condition B5⊂D1∪D2 excludes every bounded common-container implementation of this second-eigenvalue test at k=1. Indeed any common container Ω contains B5. Let z∈(π,3π/2) be a zero of sin z−z cos z; existence follows from its positive value at π and negative value at 3π/2. The ball B5 has the three independent smooth Dirichlet eigenfunctions j1(z|x|/5)x_i/|x|, i=1,2,3, with eigenvalue z²/25, where j1(s)=(sin s−s cos s)/s² and the origin is removable. Their two-dimensional subspace in the Rayleigh min–max principle gives λ2(B5)≤z²/25<9π²/100<1. Domain monotonicity therefore yields λ2(Ω)<1. This exclusion covers the entire stated permitted family, whereas the forward inverse bound of §2 covers only its stated radial envelope. Neither exclusion reaches a discrepancy domain whose own width or volume is small; the radial-width note addresses precisely that separate possibility.

## 6. Hostile test of a tempting imported definition

Bao–Ma–Lai–Li, arXiv:2501.03719v2, Definition 2.4 equation (2.9), visually checked on PDF page 4, prints
2 lim_(t1,t2→0) [ω(D_(t1,t2))−ω(D)−t1δv1ω−t2δv2ω]/(t1t2).
This is not the standard mixed derivative: the pure second-order terms remain. For the elementary smooth function f(t1,t2)=t1² it gives 2t1/t2 and hence no joint limit.

There is an actual scattering version of the same check. Translate any nonempty sound-soft obstacle by (t1+t2)a. The exact physical translation formula is
F_(t1,t2)(hat x)=exp(iα(t1+t2))F_0(hat x), α=k(d−hat x)·a.
It follows by setting U_a(x)=exp(ik a·d)U_0(x−a); its incident part is still exactly p_d(x), and its far-field phase is as displayed. For an observation with αF0≠0, the printed quotient along t2=ct1 tends to −α²(1+c)²F0/c. The answers for c=1 and c=2 differ. Such an observation exists for nonzero a after choosing a direction off its phase hyperplane, since a nonempty sound-soft obstacle cannot have identically zero far field and the far field is analytic.

This is a defect of the literal printed definition, not a blanket rejection of every recurrence formula in that work. Its §5.1 sound-soft boundary formula motivates the calculation in §3, but is not used as the rigorous foundation. No explicit computable global Taylor remainder is supplied by the portion read.

## 7. Remaining physical implication and reproducibility

Exactly one first open arrow for this support lane:
**At the actual second Bernstein pair, certify a real full-boundary direction and its whole-field response, with enough continuum operator remainder control to execute a legal descent step.**

The results above control direct solves and identify derivative data; they do not establish that direction, sufficient accumulated descent, distinct limiting smooth walls, or arbitrary-topology uniqueness.

Reproduce the scalar exact algebra/countertest using the installed interpreter and exact_checks.py; raw output is exact_checks.json. This is an algebra check, not a numerical PDE certificate. Sources can be re-read from downloads/*.txt; formulas (2.9) are visible in downloads/BMLL_page4.png. No package installation, Git, verifier, service, external workspace, or source-history operation was used.
