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

## 5. More concrete source-control upgrade: transverse second shape response

This section is the stronger ongoing candidate. Its differential identities and algebra are explicit; its local DtN-kernel input is isolated below and is NOT claimed verifier-paid. It preserves the entire original connected wall, introduces no balls, and concerns derivatives at the fixed original obstacle only.

Let Λ be the outgoing exterior Dirichlet-to-material-normal map on Γ, H=div_Γν. Use the actual normal graph y↦y+t h(y)ν(y), with h real smooth. Its first Eulerian derivative is v_h from H2.1. Differentiating the exact zero trace twice gives

\[
 w_{hh}|_\Gamma=-2h\partial_\nu v_h-h^2\partial_\nu^2U
                =2h\Lambda(hq)+Hh^2q,                       \tag{9}
\]

because ∂ν²U=−Hq and ∂νv_h=−Λ(hq). Thus the mixed second response is

\[
 w_{h\ell}(x)=\int_\Gamma P(x,y)
 \{h\Lambda(\ell q)+\ell\Lambda(hq)+Hh\ell q\}(y)\,dS_y.      \tag{10}
\]

The fields are actual derivatives: C054 §7's fixed pulled-back inverse differentiates twice for any finite collection of smooth normal speeds. Differentiating the boundary identity supplies (9), and uniqueness identifies the outgoing derivative. No interior nonresonance is required.

Fix a source patch Σ and target x∈G. Suppose its complete first response has real rank one, with line Rα, α≠0. On a smaller connected patch Σ₀⊂Σ where q≠0 define

\[
 a(y)=\frac{P(x,y)}{\alpha\overline{q(y)}}\in\mathbb R,
 \qquad q=Ae^{i\theta},\ A>0.                                \tag{11}
\]

Reality follows precisely from Pq/α real. The transverse second response is the REAL symmetric form

\[
 T_x(h,\ell):=\operatorname{Im}\frac{w_{h\ell}(x)}\alpha
 =\operatorname{Im}\int_{\Sigma_0}a\overline q
       \{h\Lambda(\ell q)+\ell\Lambda(hq)\}\,dS.              \tag{12}
\]

The curvature term is real and disappears from this transverse projection, not from the full field. An acceleration adds a first derivative v_η; its value lies in Rα, so (12) is unchanged by normal acceleration.

### 5.1 Exact missing local analytic input and its consequence

The required standard local DtN input is, for its off-diagonal kernel K(y,z), symmetry K(y,z)=K(z,y), smoothness of Im K through the diagonal, and in orthonormal boundary coordinates

\[
 \operatorname{Re}K(y,y+te)=\frac1{2\pi|t|^3}+O(|t|^{-2})
 \quad(|e|=1).                                               \tag{13}
\]

The positive coefficient agrees with the half-space Dirichlet reflection kernel and the convention Λ≈−|D_Γ|. Symmetry follows from the bilinear outgoing Green identity. Smoothness of Im K follows by taking two boundary normal derivatives of the smooth Green radiation Gram kernel. The singular part is the usual principal-symbol assertion for a smooth DtN map; precise adaptation from the local elliptic parametrix to this outgoing Helmholtz operator still needs a complete checked source/proof before native submission. This is not hidden as an assumed accepted fact.

Assuming (13), suppose for contradiction T_x(h,ℓ)=0 for all real test speeds supported in Σ₀. Tests with disjoint supports imply, for y≠z,

\[
0=A(y)A(z)\left[(a(y)+a(z))\cos(\theta(z)-\theta(y))\operatorname{Im}K
 +(a(y)-a(z))\sin(\theta(z)-\theta(y))\operatorname{Re}K\right]. \tag{14}
\]

For z=y+te, multiply by |t| and let t→0. The first term vanishes, while the second gives

\[
 (\partial_ea)(\partial_e\theta)=0\quad\text{for every tangent }e,
 \quad\text{equivalently }da\mathbin{\odot}d\theta=0.          \tag{15}
\]

Where dθ≠0 this forces da=0. The actual coefficient-one plane gives the strong property that θ is not constant on ANY nonempty open wall patch: otherwise Im(e^{-iθ₀}U) has zero Cauchy data there and hence vanishes globally, contradicting sin(kR−θ₀)+O(R^{-1}) along Rd. This is already the carrying argument of ccec proof §5. Consequently {dθ≠0} is dense in Σ₀ and continuity forces da=0 throughout Σ₀.

Thus a=a₀ is constant. It cannot be zero, since P=0 on a patch together with the Dirichlet trace of G(x,·) would contradict its pole by Cauchy continuation. For any nonzero real h supported in Σ₀, strict outgoing flux gives

\[
 T_x(h,h)=2a_0\operatorname{Im}\int_\Gamma\overline{hq}\Lambda(hq)
 =\frac{a_0 k}{8\pi^2}\|F_{\mathcal P(hq)}\|_{L^2(S^2)}^2\ne0, \tag{16}
\]

where \(\mathcal P(f)\) is the actual outgoing Dirichlet solution of trace f. Strictness follows from Rellich: zero far field would imply f=hq=0. This contradicts T_x≡0.

**Candidate conclusion, conditional on the checked local input (13):** for EVERY fixed target x and EVERY nonempty original-wall control patch, either the first real response already spans C, or its transverse second normal-shape response is nonzero. Thus first and second actual wall-response jets together span C at every target, while the deformation retains CB topology. This is a topology-preserving replacement for the C054 small-ball rank mechanism at the level of jets. It is NOT a claim that the undeformed field is regular, a same-data deformation exists, or that a second-order response produces a new physical measurement.

### 5.2 The original-pair second-order consumer, with the full cost

For a fixed original strict nested pair, use q,r,Λ_−,Λ_+,H_−,H_+ and B from ccec. Let (h,g) be a REAL SMOOTH actual first matching pair, B(h,g)=0. Define w^-_{hh} by (9) for D_− and set

\[
 C(h,g)=w^-_{hh}|_{\Gamma_+}
          -2g\Lambda_+(gr)-H_+g^2r.                          \tag{17}
\]

If a twice differentiable same-data path with these initial normal speeds existed, with real normal accelerations η,ζ, its second derivative would necessarily satisfy

\[
 B(\eta,\zeta)=-C(h,g).                                     \tag{18}
\]

This follows by differentiating BOTH original boundary traces twice and keeping their outgoing derivatives. It is a necessary condition only; no such path is assumed or constructed. At an outer point x with r≠0 where the COMPLETE inner first response has rank one, its line is Rr(x). Hence (18) forces

\[
 \operatorname{Im}(\overline r\,C(h,g))(x)=0.                \tag{19}
\]

In particular if g(x)=0, all outer quadratic terms in (17) vanish pointwise and (19) becomes

\[
 \operatorname{Im}(\overline{r(x)}\,w^-_{hh}(x))=0.           \tag{20}
\]

Equations (12), (17)–(20) are the precise original-pair interface. The two-jet control argument ranges over ALL real h. It does NOT show a nonzero transverse second response after restricting h to the true globally matching space M of 9777, with g=−Qh and its full critical divisibility. This restriction is the first unpaid transfer for the stronger control candidate. Even a nonintegrable tangent direction would not exclude an isolated original pair. Therefore (16) must not be advertised as an N contradiction.

### 5.3 Local input (13): outgoing adaptation, recorded at final checkpoint

The primary source just read is Michael Taylor, *The Dirichlet-to-Neumann Map And Fractal Variants*, §2.2, equations (2.2.3)–(2.2.8), PDF pp.11–13: https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf. It proves the smooth-layer orders and obtains the DtN principal symbol by a single-layer parametrix. Its normal/sign is different from ours. The following adaptation avoids a resonant inverse.

For our positive fundamental solution Φ_k and material normal, the actual outgoing representation w=D_k f−S_kΛf has exterior trace
S_kΛf=(−I/2+K_k)f. In smooth wall coordinates, S_k has order −1 with principal symbol +(2|ξ|)^{-1}, while K_k has order −1. These follow by the same local kernel calculation as Taylor: exp(ikr)/(4πr) has the Laplace leading kernel; its remainder does not change the principal symbol, and ν_y·(x−y)=O(|x−y|²) on the wall gives the double-layer order. A LEFT elliptic parametrix Q of S_k therefore gives
Λ=−|D_Γ|+Ψ^0 modulo a smooth kernel. No invertibility of the real-frequency single-layer operator is used. The smoothing remainder composed with Λ remains smoothing by its fixed-domain Sobolev mapping bounds. In orthonormal coordinates, the off-diagonal kernel of −|D| is +(2π|y−z|³)^{-1}, calibrated directly by the reflected half-space Poisson kernel; the order-zero remainder is O(|y−z|^{-2}). This is (13).

Finally Im G has the outgoing radiation Gram representation. Its right side is smooth in both boundary variables, because actual total-plane solutions and all wall derivatives depend smoothly on direction on the compact sphere. Taking both material-normal derivatives shows that Im K is smooth through the diagonal. Thus the analytic input has a concrete standard-layer proof route and a read primary source; this final adaptation is AUTHOR-UNVERIFIED and still needs checking with the entire §5 candidate before native use. The full source-control conclusion remains at candidate level, regardless of this apparent closure of the local input.

## Final scope and continuation point

The strongest new object is the explicit second-response form (12), its off-diagonal obstruction (14)–(15), and the flux contradiction (16), coupled to the original-pair residual (17)–(20). The finite-source tensors (7)–(8) give a separate immediate conditional exclusion test within the same fixed-wall source programme. Neither argument produces an incompatible quantity on the actual globally matching source space M. No conclusion about general N, X, CB or SC follows yet. Every statement above is helper advice/candidate, never a native accepted fact.
