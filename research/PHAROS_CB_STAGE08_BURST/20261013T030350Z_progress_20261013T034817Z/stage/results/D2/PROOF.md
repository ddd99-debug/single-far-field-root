# D2 — exterior-sphere DtN and mixed original-source pairing

Exploratory candidate only. No native submission or accepted status is claimed.
First formula saved 2026-10-13T03:12Z, before the remaining derivation.

Let R contain both original obstacles, z=kR, and let Y_lm be an orthonormal complex spherical-harmonic basis on the unit sphere. Set h_l=h_l^(1). The complete outgoing spherical DtN operator has eigenvalues

\[
 T_RY_{lm}=\lambda_lY_{lm},\qquad
 \lambda_l=k\frac{h_l'(z)}{h_l(z)},\qquad
 \Im\lambda_l=\frac1{kR^2|h_l(z)|^2}>0.
\tag{D2.1}
\]

For the coefficient-one incident plane p=exp(ikd·x), the exact total-field boundary condition is affine:

\[
 \partial_rU=T_R(U|_{S_R})+b_R,\qquad
 (b_R)_{lm}=-\frac{4\pi i^{l+1}\overline{Y_{lm}(d)}}{kR^2h_l(kR)}.
\tag{D2.2}
\]

Derivation: p_lm=4π i^l j_l(kR) overline(Y_lm(d)); use j_l h_l'-j_l' h_l=i/z². There is no division by j_l, so interior Dirichlet resonances have not been deleted. For real z>0, j_l and y_l cannot vanish simultaneously, so h_l is nonzero. The skew-Hermitian DtN form has every angular channel; it is positive but not asserted uniformly coercive on arbitrary Cauchy data.

The next calculation will pair the actual total field with an original-field-derived outgoing test and retain both original walls and all hidden fluid. First unpaid arrow: extraction of a sign-definite constraint from the remaining mixed phase/source term.

## First mixed elimination (saved before frontier deadline)

Use the convention T=partial_d-ik, v=TU=Ts, Jz=p² conjugate(z), delta=d·nu, q=partial_nu U. Then Lv=0, L(JU)=4ik Jv, U=JU=0 on the full original wall, and v=delta q there. On Ω_R=G∩B_R, with the material-outward normal nu,

\[
 4ik\int_{\Omega_R}p^2\overline v^{\,2}
 =\mathcal B_R(JU,v)-\int_\Gamma\delta p^2\overline q^{\,2},
\qquad
 \mathcal B_R(z,v)=\int_{S_R}(\overline v\,\partial_rz-z\partial_r\overline v).
\tag{D2.3}
\]

At the sphere, writing u=U|S_R and a=v|S_R, the EXACT affine-DtN expression is

\[
 \mathcal B_R(JU,v)
 =\int_{S_R}p^2\{\overline a\,\overline{T_Ru+b_R}
       +2ik(d\cdot\theta)\overline a\,\overline u
       -\overline u\,\overline{T_Ra}\}.
\tag{D2.4}
\]

Thus the original coefficient-one source b_R remains even though Tp=0. The remaining volume term is the complex square of the actual source-derived field, not its nonnegative norm.

Let e=JU-U and c=k/(16π²). The outgoing far field of v is A=-ik(1-d·theta)F. The inherited full-own-exterior Green pairing (accepted edce6d1507222d53, proof §2 read) gives

\[
 \mathcal B_R(U,v)=\int_\Gamma\delta|q|^2
 =-2ck\int_{S^2}(1-d\cdot\theta)|F|^2=-\mathrm{Fwd},
\tag{D2.5}
\]

exactly for every enclosing R. Subtracting it from D2.3 gives the sourced mixed elimination

\[
 \mathcal B_R(e,v)
 =\mathrm{Fwd}
  +\int_\Gamma\delta p^2\overline q^{\,2}
  +4ik\int_{\Omega_R}p^2\overline v^{\,2}.
\tag{D2.6}
\]

This separates the measured angular intensity functional from the phase-sensitive wall and volume terms. Both real and imaginary parts are retained. No sign follows for either complex-square term. For a same-data pair, D2.6 is applied to both COMPLETE own exteriors before subtracting; their common unbounded-fluid contributions cancel, while the two actual hidden-fluid fields remain separately in the bounded remainder. This remainder is being developed next.

### Duplication audit at03:17 UTC

A further bearing read of accepted fact 4cd51a75ed22d09d, statement parts5–6 and complete proof §§6–7, shows D2.3–D2.6 and their hidden-fluid difference are ALREADY accepted there. They are retained here only as a sign-checked independent derivation, NOT new progress or a submission candidate. The distinct continuation below is the spherical DtN source functional and its exact radiation-space domain, followed by a second original-field-derived test with the complete reactive cross term retained.

## The complete spherical source functional and its exact domain

All brackets in this section are linear in the first entry:
\([f,g]_R=\int_{S_R}f\bar g\), and on S² the analogous ordinary-area bracket. Write
\(T_R=A_R+iB_R\), where A_R and B_R are self-adjoint diagonal operators with real eigenvalues Re λ_l and Im λ_l. In particular B_R is strictly positive on every individual channel. For an outgoing field z with FF4 far field Z,

\[
 z_{lm}(R)=\frac{k i^{l+1}}{4\pi}h_l(kR)Z_{lm},\qquad
 [B_Rz,z]_R=\frac{k}{16\pi^2}\|Z\|_2^2=c\|Z\|_2^2.
\tag{D2.7}
\]

The second identity follows coefficientwise from D2.1 and includes the factor R² in the sphere area. For smooth physical data the expansions converge in the required Sobolev spaces; the identity extends by completion to the outgoing radiation norm. No bounded inverse in a Cauchy norm is inferred.

The source that enters the *skew* total-field form is not merely b_R. Set

\[
 a_R=(T_R-T_R^*)p+b_R=\partial_rp-T_R^*p,\qquad
 (a_R)_{lm}=\frac{4\pi i^{l+1}\overline{Y_{lm}(d)}}{kR^2\overline{h_l(kR)}}.
\tag{D2.8}
\]

For any smooth outgoing test z with trace g and FF4 far field Z, direct coefficient substitution gives the exact original-plane source evaluation

\[
 [a_R,g]_R=\overline{Z(d)}.
\tag{D2.9}
\]

Consequently, with f=s|S_R and u=p+f,

\[
 [T_Ru+b_R,g]_R-[u,T_Rg]_R
 =2i[B_Rf,g]_R+[a_R,g]_R
 =2ic\int_{S^2}F\bar Z+\overline{Z(d)}
 =\int_\Gamma q\overline{z|_\Gamma}.
\tag{D2.10}
\]

The last equality is full-own-exterior Green; it is the accepted edce §2 formula in the opposite conjugation convention. It makes explicit which part is the measured far angular pairing and which part is the incident source. In particular retaining only B_R acting on u gives the wrong formula.

There is a sharp domain obstruction to completing a finite source square in this positive DtN form. Let P_N retain all degrees0≤l≤N. The addition theorem gives

\[
 \|B_R^{-1/2}P_Na_R\|_{L^2(S_R)}^2
 =\|B_R^{-1/2}P_Nb_R\|_{L^2(S_R)}^2
 =\frac{16\pi^2}{k}\sum_{l=0}^N\sum_m|Y_{lm}(d)|^2
 =\frac{4\pi}{k}(N+1)^2.
\tag{D2.11}
\]

Thus a_R and b_R do not belong to the range of B_R^(1/2) with an L² preimage. Equivalently Z↦Z(d) is not bounded in the radiation L² norm. A direct witnessing sequence is the normalized reproducing kernel

\[
 Z_N(\omega)=\frac{\sqrt{4\pi}}{N+1}
     \sum_{l=0}^N\sum_mY_{lm}(\omega)\overline{Y_{lm}(d)},
 \qquad \|Z_N\|_2=1,\quad Z_N(d)=\frac{N+1}{\sqrt{4\pi}}.
\tag{D2.12}
\]

These are diagnostic mathematical outgoing tests, not proposed physical fields or additional illuminations. The physical test remains source-correlated. This observation refutes only a uniform radiation-norm bound on the plane source functional; it does not refute physical-source-specific control. Neither deleting resonant j_l zeros nor retaining a nonzero zeroth angular channel repairs the full-domain issue.

## A concrete incoming-adjoint, original-field-derived test

For any real vector a put \(T_a=a\cdot\nabla-ik(a\cdot d)\) and \(v_a=T_aU=T_as\). This is outgoing and its complete trace is \(v_a=(a\cdot\nu)q\). Take the incoming adjoint test \(z_a=\overline{v_a}\). It obeys \(\partial_rz_a=T_R^*z_a\) on every enclosing sphere. R1's whole-exterior incoming identity, checked directly by Green and the affine boundary condition, gives

\[
 \int_\Gamma(a\cdot\nu)q^2
 =[b_R,z_a]_R
 =F_{v_a}(-d)
 =-2ik(a\cdot d)F(-d).
\tag{D2.13}
\]

To avoid any unproved angular-basis parity step, the middle equality also follows from bilinear Green: the outgoing/outgoing Wronskian of s and v_a is zero, and the whole plane contribution is the outgoing representation evaluated against exp(+ikd·x). This is the same FF4 convention as F(-d)=−∫Γp q. The sphere bilinear sum gives it as well, using Y_lm(−d)=(−1)^lY_lm(d).

In vector form the actual entire-wall phase-square moment is

\[
 \int_\Gamma\nu q^2=-2ikdF(-d),\qquad
 \int_\Gamma\nu|q|^2=2ck\int_{S^2}(\omega-d)|F|^2.
\tag{D2.14}
\]

The second identity is accepted edce, not new. The first is a concrete nonzero-channel incoming-adjoint source constraint; for every a perpendicular to d its left side is zero. Both hold on each original wall, retain all zeros of q, and have no sign assumption on q. For a nested same-data pair the complete shell stress identity gives equality of the two phase-square moments, so D2.14 alone supplies no separation. In particular the unmeasured q-phase moment cannot be replaced by its |q|² analogue.

## Two outgoing derivative tests: radiation and the residual wall phase tensor

For real a,b, use the complete outgoing v_a,v_b. Define α_a=a·ν, a_T=a−α_aν, H=div_Γν and j_a=Im(bar(q) a_T·∇_Γq). The smooth whole-wall Cauchy data are

\[
 f_a=\alpha_aq,\qquad
 g_a=a_T\cdot\nabla_\Gamma q-H\alpha_aq-ik(a\cdot d)q.
\tag{D2.15}
\]

The curvature terms in the skew-Hermitian Green form cancel. The real tangential divergence vanishes because
\(\operatorname{div}_\Gamma(\alpha_a b_T-\alpha_b a_T)=0\), by symmetry of the second fundamental form. Thus the entire complex form reduces to

\[
 \int_\Gamma\{\alpha_a j_b+\alpha_b j_a
       -k[(a\cdot d)\alpha_b+(b\cdot d)\alpha_a]|q|^2\}
 =2ck^2\int_{S^2}[a\cdot(\omega-d)][b\cdot(\omega-d)]|F|^2.
\tag{D2.16}
\]

This follows directly from ∫Γ(bar(f_a)g_b−f_b bar(g_a))=2ic∫F_b bar(F_a) and F_a=ik[a·(ω−d)]F. No incident-direction derivative has been used. Combining with the complete force vector in D2.14, for j=Im(bar(q)∇_Γq), gives the real symmetric phase-current tensor

\[
 \frac12\int_\Gamma(\nu\otimes j+j\otimes\nu)
 =ck^2\int_{S^2}(\omega\otimes\omega-d\otimes d)|F|^2.
\tag{D2.17}
\]

For each nonzero a⊥d this yields the genuine original-source constraint

\[
 \int_\Gamma(a\cdot\nu)j_a
 =ck^2\int_{S^2}(a\cdot\omega)^2|F|^2>0.
\tag{D2.18}
\]

Strictness: F is continuous and nonzero for a nonempty sound-soft obstacle under the fixed plane; if F vanished, Rellich and connected-exterior continuation would force U=p, contradicting its zero wall. A nonzero continuous F is nonzero on an open angular patch, which cannot be contained in the great circle a·ω=0. Formula D2.18 excludes vanishing of this complete transverse wall phase current, but the hypotheses of a general same-data pair do not presently force that vanishing. It is not an N or X exclusion theorem.

## Nested consumer: complete two-response matrix after the same far field cancels

This section was developed after reading A1/A2 frontier and the specified carrying passages of their drafts; it is an exposed, different implementation, not blind verification. Restrict ONLY this section to a hypothetical original strict nested pair \(\overline{D_-}\Subset D_+\). Put \(\Omega=D_+\setminus\overline{D_-}\), \(u=U_-|_\Omega\), \(r=\partial_{\nu_+}u\), and

\[
 e=p^2\bar u-u,\quad f=Le=4ikp^2\overline{(\partial_d-ik)u},
 \quad\kappa_+=p^2\bar r-r.
\tag{D2.19}
\]

Both complete Dirichlet traces of e are zero. In the open original exterior G_-, the compact extension \(e_0=1_\Omega e\) obeys
\(Le_0=1_\Omega f-\kappa_+\delta_{\Gamma_+}\).
The inner conormal is retained as the actual boundary normal trace; it is not an interior delta of the OPEN domain G_-.

Let G_-(x,y) be the complete outgoing Dirichlet Green function of G_-, with LG_-=-δ. It exists without a shell nonresonance assumption by the accepted ccec outgoing construction. Define

\[
 W(x)=\int_{\Gamma_+}G_-(x,y)\kappa_+(y)dS_y,\qquad V=W-e_0.
\tag{D2.20}
\]

Thus LW=−κ_+δΓ+, LV=−1Ωf, both vanish on Γ_- and are outgoing. Equivalently V is the outgoing volume potential of f. This also reconstructs existence for the ACTUAL source without assuming arbitrary cross-wall Cauchy estimates. The traces of V,W coincide on Γ_+ and on every outer sphere, and V=W throughout G_+. Write w=V|Γ+=W|Γ+ and g_R=V|S_R=W|S_R. Their common auxiliary far field is denoted ℱ; it is derived from the original field, not a second physical datum.

On X_R=G_-∩B_R define the complete finite-sphere form, linear in its first slot,

\[
 \mathfrak a_R(z,y)=\int_{X_R}(\nabla z\cdot\nabla\bar y-k^2z\bar y)
                         -[T_R(z|_{S_R}),y|_{S_R}]_R.
\tag{D2.21}
\]

Surface-source equations are interpreted weakly. Put

\[
 C=\int_\Omega\bar W f
   =\int_{\Gamma_+}\bar w\kappa_+,
 \qquad E_0=4k^2\|u\|_{L^2(\Omega)}^2.
\tag{D2.22}
\]

The equality defining C follows by Green between W and e on the COMPLETE shell: LW=0 there, e=0 on both walls, and W=0 on Γ_-. It is precisely the full outer-wall/volume mixed phase term. The original unit source is still explicit:
\(u=p-S_-q_-\), \(f=-4ikp^2\overline{T S_-q_-}\),
\(r=ik(d\cdot\nu_+)p-\partial_{\nu_+}S_-q_-\).

The entire two-response matrix is exactly

\[
 \left[\mathfrak a_R(Z_i,Z_j)\right]_{Z_1=W,Z_2=V}
 =\begin{pmatrix}C&C\\C&C+E_0\end{pmatrix}.
\tag{D2.23}
\]

Proof: the weak source equations give a_R(W,W)=∫Γ+κ_+bar(w)=C and a_R(W,V)=C because V,W have the same outer-wall trace. They also give a_R(V,W)=∫Ωf bar(W)=C. Finally a_R(V,V)−a_R(V,W)=∫Ωf(bar(V)−bar(W))=−(e,f)_Ω. The exact original modulation energy is (e,f)_Ω=−4k²||u||² (accepted 4cd proof§3, read at its full carrying calculation). This proves the last entry. Alternatively, e has zero shell traces and W is homogeneous in the shell, so both real-energy cross terms with e vanish; the full energy of e is E_0.

In particular the Hermitian and skew-Hermitian matrices are

\[
 \operatorname{Herm}\mathfrak a
 =\Re C\begin{pmatrix}1&1\\1&1\end{pmatrix}
       +E_0\begin{pmatrix}0&0\\0&1\end{pmatrix},
\qquad
 \operatorname{Skew}\mathfrak a
 =-c\|\mathcal F\|_2^2\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\tag{D2.24}
\]

Here Skew means (matrix−matrix*)/(2i). Indeed

\[
 \Im C=-[B_Rg_R,g_R]_R=-c\|\mathcal F\|_2^2,
\qquad
 \Re C=\int_{X_R}(|\nabla W|^2-k^2|W|^2)-[A_Rg_R,g_R]_R.
\tag{D2.25}
\]

Every angular channel of BOTH A_R and B_R remains in these exact equalities. The direction V−W has zero sphere trace and zero radiation but strictly positive real form E_0. Thus the positive radiation norm cancels identically from this difference; it does not control the residual real term Re C. The real part of the actual total-volume work is Re C+E_0. Dropping Re C from one row but retaining it in another would create a false inequality.

For the full shell eigenspace, write e=c_0+h with c_0=ΠJu−u and h=QJu=R_Ωf. No mode of c_0 is removed: its zero energy and zero source inner product coexist with its generally nonzero conormal. Formula D2.23 is valid with that ENTIRE e. No inverse at a resonant eigenvalue has entered.

**A1 alignment.** For the A1 test T_0=Qp and z=R_ΩT_0, the free-space forced test η=Φ_k*overline(T_0) has backward source coefficient C_p=||Qp||². Correcting its inner wall by the complete homogeneous outgoing h consumes exactly the SAME coefficient: F_h(−d)=∫Γ−ηq_-=C_p. Hence the corrected outer-trace annihilator has zero backward source channel. In the spherical implementation this is the exact bilinear b_R pairing, not an estimate: the two b_R pairings are both C_p and cancel. The full nonzero complementary conormal remains on both shell walls. This recovers A1's computed obstruction and supplies no independent inequality against it.

## General geometry and the first unpaid arrow

D2.1–D2.18 apply separately on each COMPLETE original own exterior, with no material/boundary connectedness needed beyond the given own-exterior condition. Applying them to a same-data pair makes their sphere terms equal, but does not identify the two fields in hidden common fluid. The general difference of any actual volume term is the two bounded own-filled integrals; in particular the calibrated D2.6 difference has hidden contribution
\(\int_Hp^2(\overline{v_1}^{\,2}-\overline{v_2}^{\,2})\), where H is ALL bounded common fluid. No term on H is set to zero. D2.19–D2.25 are explicitly N-only and cannot be used as an X geometry reduction.

The precise unpaid N arrow is an independent source-specific restriction on the real mixed functional C (or an equivalent full Cauchy constraint) incompatible with D2.23. Radiation gives only its imaginary part. The original transverse current constraint D2.18 is strict, but a second complete wall currently makes corresponding shell moments match rather than vanish. General N, X, CB and SC therefore remain OPEN. The formulas here are helper candidates/advice; no native submission or new fact is claimed.

## A further original-field mixed row for the nested remainder

The finite-sphere matrix above has a useful additional row obtained from the original outgoing derivative v_a=T_aU_-; it does not introduce a new incident column. Put \(q=q_-\), \(\alpha_\pm=a\cdot\nu_\pm\), and retain W from D2.20. The original total U_- vanishes on Γ_+ as well as Γ_-, so Green with U_- gives BOTH source conditions on the auxiliary far field:

\[
 \mathcal F(-d)=0,\qquad
 \mathcal F(d)=2ic\int_{S^2}\mathcal F\bar F.
\tag{D2.26}
\]

The first is bilinear Green (or the whole Dirichlet-Green reciprocity at −d). The second is sesquilinear Green: the volume/surface work −∫Γ+κ_+bar(U_-) vanishes, while the complete outer flux is −ℱ(d)+2ic∫ℱbar F. Neither condition is an extra observation.

With the original-field derivative v_a, the exact nonzero mixed row is

\[
 K_a:=\int_{\Gamma_-}\alpha_-\bar q\,\partial_{\nu_-}W
       -\int_{\Gamma_+}\alpha_+\bar r\,\kappa_+
 =2ic\int_{S^2}\mathcal F\overline{F_a}
 =2ck\int_{S^2}[a\cdot(\omega-d)]\mathcal F\bar F,
\quad F_a=ik[a\cdot(\omega-d)]F.
\tag{D2.27}
\]

Derivation: integrate bar(v_a)LW−W Lbar(v_a). Its source side is −∫Γ+α_+bar(r)κ_+. The complete inner-wall contribution is −∫Γ−α_-bar(q)∂ν−W; W itself has zero inner trace. The outer outgoing skew form is 2ic∫ℱbar(F_a), by D2.7. This proves every sign. In particular the inner response conormal cannot be suppressed.

For V the same row is

\[
 \int_{\Gamma_-}\alpha_-\bar q\,\partial_{\nu_-}V
    -\int_\Omega\overline{v_a}f
 =2ic\int_{S^2}\mathcal F\overline{F_a}.
\tag{D2.28}
\]

Subtracting pays exactly the complete shell Green identity; it does not leave a fresh positive term. Before subtraction, D2.27 retains the relative phase between ℱ and the measured physical F. The radiation-norm estimate is

\[
 |K_a|^2\le4 E_a E_{\mathcal F},\qquad
 E_a=ck^2\int[a\cdot(\omega-d)]^2|F|^2,
 \quad E_{\mathcal F}=c\|\mathcal F\|^2.
\tag{D2.29}
\]

There is a source-specific *strictness* statement in the distinguished direction a=d: if ℱ is nonzero, then

\[
 |K_d|^2<4 E_D E_{\mathcal F}.
\tag{D2.30}
\]

Indeed equality would require ℱ=ζF_d for nonzero ζ. Since F_d(d)=0, D2.26 would give 0=ζ∫F_d bar F=−ikζ∫(1−d·ω)|F|², impossible for a nonempty obstacle. If ℱ=0, all terms of D2.29 are zero; no resonant channel is deleted. This strictness gives no uniform numerical gap and no bound on Re C. The unbounded point-evaluation functional in D2.11 explains why an L²-only quantitative gap does not follow just from the single linear forward condition. Any stronger estimate must exploit the full source-correlated class of ℱ, including its complete inner conormal in K_d.

### Exact limit of the qualitative strictness: two forward/backward constraints give no uniform radiation gap

This is a diagnostic of the TWO displayed angular conditions only, not a construction of an actual obstacle source. It identifies the further source information an eventual quantitative consumer must use. Let
\(L_F(g)=g(d)-2ic\int g\bar F\), and let A=F_d=−ik(1−d·ω)F, nonzero. On S² put K_N(ω,ξ)=Σ_(l≤N,m)Y_lm(ω)bar(Y_lm(ξ)),

\[
 k_N^\pm=\frac{4\pi}{(N+1)^2}K_N(\cdot,\pm d),\qquad
 \rho_N=\frac{(-1)^N}{N+1},\qquad
 h_N^\pm=\frac{k_N^\pm-\rho_N k_N^\mp}{1-\rho_N^2}
 \quad(N\ge1).
\tag{D2.31}
\]

The addition theorem and parity give k_N^±(±d)=1, k_N^±(∓d)=ρ_N and ||k_N^±||_2=√(4π)/(N+1). Thus h_N^+ has values (1,0) at (d,−d), h_N^- has (0,1), and both norms are O(1/N). Since L_F(h_N^+)=1+O(1/N), for all sufficiently large N set

\[
 \beta=-A(-d),\quad
 \alpha_N=-\frac{L_F(A)+\beta L_F(h_N^-)}{L_F(h_N^+)},\qquad
 g_N=A+\alpha_Nh_N^++\beta h_N^-.
\tag{D2.32}
\]

Then exactly g_N(−d)=0 and L_F(g_N)=0, while α_N is bounded and g_N→A in L². The fields g_N are the actual outgoing derivative far field A plus finite spherical multipole corrections; they define smooth outgoing solutions outside an enclosing sphere. They are NOT asserted to extend across either original wall or satisfy the original source κ_+. Consequently

\[
 \frac{|\int g_N\bar A|^2}{\|g_N\|_2^2\|A\|_2^2}\longrightarrow1.
\tag{D2.33}
\]

So D2.26 alone cannot improve the constant in D2.29 uniformly below1, even though exact equality is excluded for a nonzero auxiliary field by D2.30. The unpaid condition is specifically the realizability of the correlated actual whole-wall source and its inner conormal, not missing zeroth modes or a formal point-evaluation bound. No physical pair/radius/root/donor construction or computation is involved.
