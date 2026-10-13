# H2 — Fixed-wall actual-source control after C054

AUTHOR CANDIDATE / exploratory advice only. No native submission. Started 2026-10-13 03:16:53 UTC; absolute stop 03:33:50.871359 UTC.

## First concrete interface (saved early)
Fix the original unit plane p=exp(ik d·x), an original smooth obstacle D, U=p+s, outward material normal ν, and actual q=∂νU. Let G_D be its outgoing Dirichlet Green kernel, (Δ+k²)G_D=-δ, and P_D(x,y)=∂ν_yG_D(x,y). For a real smooth normal wall speed h, the physical shape derivative is

\[
 v_h(x)=-\int_{\Gamma_D}h(y)q(y)P_D(x,y)\,dS_y,\qquad
 v_h|_{\Gamma_D}=-hq.                                      \tag{H2.1}
\]

This fixes the original entire wall and its actual q; it adds no separated balls. A small ambient deformation preserves all CB connectivity, but does not preserve measured far field and is NOT a third same-data member.

C054's proved interior-source mechanism instead uses K_x(z)=U_D(z)G_D(x,z) and the real span identity span_R{K_x(z):z∈V}=C for every nonempty exterior open V separated from x. Its asymptotic contradiction is

\[
 K_x(R\omega)=\frac{e^{ikR(1+d\cdot\omega)}}{4\pi R}
 U_D(x;-\omega)+O(R^{-2}).                                \tag{H2.2}
\]

The corresponding fixed-wall rank assertion would require

\[
 \operatorname{span}_{\mathbb R}\{q(y)P_D(x,y):y\in\Gamma_D\}
 =\mathbb C.                                               \tag{H2.3?}
\]

It is NOT obtained from (H2.2): y lies on a two-dimensional boundary and q is the actual conormal; no open-source analytic continuation is available. Its exact annihilator is a complex c≠0 satisfying Im(c q(y)P_D(x,y))=0 on the whole wall.

First unpaid arrow: prove a useful rank or phase obstruction for this fixed-wall kernel at the zeros needed by the original pair, without replacing q by arbitrary density or moving to a third equal-data member. Full derivation and original-pair consumer follow below as completed.

## Scope correction after native overlap check

The accepted fact `ccec61f8b1a236b2`, statement part 4 and proof §5, already pays substantially more than the first interface: for every nonempty original-wall patch Σ, the backward shape response is −∫Σ hq², its real range is C, and two fixed controls give rank two on an open dense fluid set; rank is at least one everywhere. It does not prove that an exposed competing zero wall meets this set. H2.1–H2.3 are therefore only the interface, not claimed new progress. We use the original C054 §9 consumer and replace its everywhere-rank-two requirement by a concrete finite-jet source condition at rank-one zeros. This is a conditional fixed-pair exclusion, not a genericity/density proof.

## 1. Complete original-source jets

Let D be one fixed original obstacle. The material normal is ν. With Φ_k(z)=exp(ik|z|)/(4π|z|) and q=∂νU, the whole-wall representation is

\[
 U(x)=p(x)-\int_{\Gamma_D}\Phi_k(x-y)q(y)\,dS_y,\quad x\in G_D.       \tag{1}
\]

To check its sign, extend U by zero through D. Green's identity gives L(1_G U)=qδ_Γ, whereas LΦ_k=−δ; thus p−S_kq has that same source and differs from the extension by a globally homogeneous outgoing field, which vanishes. The field and all differentiated kernels in the following formulas are evaluated strictly in G_D; no material extension of U is used. For constant real vectors e_1,…,e_m,

\[
 M_m(x;e_1,\ldots,e_m)
 =(ik)^m\prod_{j=1}^m(d\cdot e_j)p(x)
 -\int_{\Gamma_D}q(y)\partial_{e_1}\cdots\partial_{e_m}
                      \Phi_k(x-y)\,dS_y
 =D^mU(x)[e_1,\ldots,e_m].                                    \tag{2}
\]

The integral includes the ENTIRE original q; no free density, omitted branch, resonance projection or auxiliary incident measurement occurs. Differentiation is legitimate on each compact set at positive distance from Γ. Write M_0=U and M_1=∇U.

## 2. A finite-jet test at a rank-one zero

Suppose U(x)=0 and the real linear map DU(x):R³→C has rank one. There are a real unit vector n and ρ≠0 with

\[
 \nabla U(x)=\rho n,\qquad T=n^\perp,\qquad
 \lambda=\overline\rho/|\rho|.                                  \tag{3}
\]

The sign of n and ρ may be changed together. Set a=Re(λU), b=Im(λU), with λ held CONSTANT while differentiating at x. Then ∇a(x)=|ρ|n and ∇b(x)=0. The analytic implicit function theorem writes the local zero surface a=0 as

\[
 X(t)=x+t_1\tau_1+t_2\tau_2+\psi(t)n,\quad
 \psi(0)=0,\quad D\psi(0)=0,\quad
 \psi_{ij}(0)=-a_{ij}/|\rho|,                                  \tag{4}
\]

for any orthonormal tangent basis τ_1,τ_2. Define β(t)=b(X(t)). Its two first orders vanish. Its next two tensors, calculated by the chain rule, are

\[
 \beta_{ij}(0)=b_{ij}
    =\frac{\operatorname{Im}(\overline\rho M_2[\tau_i,\tau_j])}
            {|\rho|},                                         \tag{5}
\]

\[
 \beta_{ijk}(0)=b_{ijk}
   -\frac{b_{in}a_{jk}+b_{jn}a_{ik}+b_{kn}a_{ij}}{|\rho|}.       \tag{6}
\]

Consequently define the full-source tensors

\[
 Q_2(\tau,\sigma)=\operatorname{Im}
       (\overline\rho M_2[\tau,\sigma]),                        \tag{7}
\]

\[
\begin{split}
 Q_3(\tau,\sigma,\eta)
 &=|\rho|^2\operatorname{Im}(\overline\rho M_3[\tau,\sigma,\eta])\\
 &\quad-\operatorname{Im}(\overline\rho M_2[\tau,n])
          \operatorname{Re}(\overline\rho M_2[\sigma,\eta])\\
 &\quad-\operatorname{Im}(\overline\rho M_2[\sigma,n])
          \operatorname{Re}(\overline\rho M_2[\tau,\eta])\\
 &\quad-\operatorname{Im}(\overline\rho M_2[\eta,n])
          \operatorname{Re}(\overline\rho M_2[\tau,\sigma]).      \tag{8}
\end{split}
\]

They satisfy Q_2=|ρ|D²β and Q_3=|ρ|³D³β. In particular Q_2≠0 OR Q_3≠0 rules out a smooth two-dimensional zero sheet of U through x. The correction terms in (8) are essential: an uncorrected third tangential derivative would omit the curvature of the level surface a=0.

Proof of the sheet assertion: every smooth two-dimensional sheet S through x with U|S=0 lies in the regular analytic surface a=0. Its tangent space at x is T, and the tangent projection is a local diffeomorphism on S. Thus S locally equals an open piece of the graph (4), forcing β≡0 there. Every derivative in (5)–(6) would be zero. This contradicts either tensor test. This reasoning does not assume S analytic or change its geometry.

More generally, the coefficients of ψ are recursively determined by a(t,ψ(t))=0: at degree m the new coefficient is multiplied by the nonzero a_n=|ρ| and all other terms involve lower ψ-coefficients and source jets M_j with j≤m. Hence the degree-m coefficient of β is a finite, explicit rational expression in complete-source jets through order m. Let condition J(D) be: at EVERY rank-one zero x of the original U in G_D, some finite derivative of β is nonzero. No condition is imposed on rank-zero zeros. An immediately checkable sufficient version is Q_2≠0 or Q_3≠0 at every rank-one zero.

This is a literal weakening of C054's requirement that EVERY interior complex zero have rank two: it permits rank-one zeros satisfying these tests and arbitrary rank-zero zeros. No physical scattering example is claimed here to establish strictness of the classes of realizable obstacles. As a local Helmholtz consistency check only, U_loc=sin(kx_1)+i(cos(kx_2)−cos(kx_3)) has a rank-one zero at 0 and nonzero Q_2; it is not a physical counterpair or donor.

## 3. Original-pair consumer, no third obstacle

**Conditional exclusion candidate.** Fix arbitrary k>0,d and the coefficient-one plane. Let D_1,D_2 be the original admissible CB obstacles with equal full FF4 fields. If J(D_1) and J(D_2) hold, then D_1=D_2. Alternatively, a single reference D satisfying J(D) and having no relatively open analytic boundary patch is unique among all original admissible competitors, just as in C054(A), with its rank-two hypothesis weakened as above.

To prove the two-reference statement, suppose D_1≠D_2. Regular openness implies that, after swapping indices if needed, D_2 contains a point strictly outside closure(D_1). Join it to infinity within the connected G_1. At its last exit from closure(D_2), a smooth open patch Σ⊂Γ_2 lies strictly in G_1; a sufficiently small exterior half-chart lies in the unbounded common exterior. Rellich and unique continuation give U_1=U_2 there, so U_1=0 on Σ by continuity. The conormal of U_1 on Σ is not identically zero on any open subpatch, since zero Cauchy data would imply U_1≡0 in the connected G_1, contradicting p+s at infinity. Choose x∈Σ with ∇U_1(x)≠0. Since its two tangential derivatives vanish, DU_1(x) has exactly rank one, with n=±ν_2 and ρ=±q_2(x) by matching from the common exterior. A zero sheet has therefore forced ALL finite-jet tests β to vanish at x, contradicting J(D_1).

For the one-reference version, C054 §9's first last-exit argument says that nowhere-analytic Γ_D forces D⊂E, since otherwise an exposed analytic zero patch of U_E would coincide with Γ_D. A distinct E then has an exposed patch strictly in G_D. The preceding rank-one argument excludes it under J(D). This uses only the two given fields. No continuation through either solid and no path of equal-data obstacles is introduced.

In a strictly nested original pair D_-⊂⊂D_+, the consumer is sharper: J(D_-) alone suffices. The complete Γ_+ is a zero wall in G_- and r=∂ν+U is nonzero on an open dense subset. At EVERY such point the original same-data hypothesis forces Q_2=Q_3=0, and in fact all β-jets zero, with ρ=r and n=ν_+. Thus a single nonzero tensor at one such actual point excludes THAT fixed pair.

## 4. First remaining arrow

The new finite-jet algebra and conditional consumer are derived above, not native-verified. They do NOT prove J(D) for arbitrary original fields. C054's open-source rank argument and ccec's dense-fluid rank statement do not supply J(D), or show that a candidate original wall meets a nonzero finite-jet tensor. The precise unpaid source assertion is: for the given original hypothetical pair, find at least one exposed regular point where the actual full-q tensors (7), (8), or a higher recursively specified β-jet are nonzero. Without that, N/X/CB/SC remain open.
