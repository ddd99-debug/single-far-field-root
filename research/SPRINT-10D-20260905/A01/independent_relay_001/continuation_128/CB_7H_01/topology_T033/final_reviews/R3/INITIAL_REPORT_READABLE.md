# R3 initial independent full-chain report — T033 / CB-7H-01

Terminal workflow verdict: **CHECKPOINT**.

This is a completed native cold review of the declared scoped mathematical object, not a service verdict, a formal acceptance, a vote, or a CB/SC endpoint. The existing service state remains **NOT_SUBMITTED**. No formalization was performed. Main retains adjudication authority.

## 1. Object, independence, and result of inspection

The object is `final_candidate002/STATEMENT.md` **together with** `STATEMENT_SUPPLEMENT_001.md`, interpreted using the frozen read/scope and dependency documents. I read all six complete proof files and all three copied dependency originals. `READ_SCOPE.json` records every input's full line range and SHA-256; `INITIAL_BINDING.json` binds this report to those exact inputs. All 15 content files matched both the frozen size/hash manifest and `CHECKSUMS.sha256`. The two manifest files themselves were also hashed. No packet bytes were changed.

I independently reconstructed S1, S2, S3, F1, F2, and the actual new-wall source supplement. **First unsupported mathematical line within this declared chain: NONE identified.** I found neither a mathematical contradiction nor an unfilled carrying estimate in that scope. This finding does not establish priority, quantitative controllability, or any assertion excluded by the statement.

The review did not read other reviewers, earlier Q reports, separate author self-evaluations, M adjudications, ROOT opinions, or other task verdict files. Historical author labels, embedded self-check/status paragraphs, and references to M/ROOT or earlier work occur in the mandated originals; they were unavoidably visible and were not used as premises. `EXPOSURE.json` identifies this exposure. Requested role settings were `gpt-6-astra`, `ultra`, no fork and no descendants; backend identity is **UNKNOWN**, and no model/configuration probe was made.

The reconstructions below unpack arguments already written in the packet. I have not supplied a new carrying proof to replace a failed step, silently repaired the object, or self-accepted a reviewer-authored replacement theorem. No such replacement is being offered.

## 2. Common physical and analytic conventions

The ambient space is three-dimensional. The fixed wavenumber is real \(k>0\), the incident direction \(d\in S^2\) is fixed, and the physical incident wave is always \(p(x)=e^{ikd\cdot x}\) with coefficient one. Materials are bounded smooth one-sided sound-soft sets with connected own exteriors. Normals point from material into fluid. The total field is \(U=p+s\); only (s) is outgoing. The normalization is

\[
s(r\theta)=\frac{e^{ikr}}{4\pi r}F(\theta)+O(r^{-2}),\qquad
\Phi(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|}.
\]

Every own wall is retained. Auxiliary incident-direction families and Herglotz fields are testing solutions, not new physical controls. Globally defined mathematical layers are identified with physical fields only in the appropriate own exterior. The F construction evaluates the two backgrounds only in actual common remote fluid.

The complete outgoing inverse in the copied C090 proof is applicable: on an enclosing sphere its multipliers are \(k h_l'(kR)/h_l(kR)\) for **every** (l,m). The radial Wronskian excludes real denominator zeros, and the imaginary multipliers are positive. Their large-degree difference from the exterior Laplace multipliers is compact on the trace scales. A coercive reference form plus this compact perturbation gives index zero. The homogeneous imaginary identity makes every outer trace coefficient zero, and the outgoing extension and unique continuation then give uniqueness. Boundary lifting supplies general outgoing Dirichlet data. The physical total-field forcing is \(\partial_r p-Tp\), not zero.

The compactly supported graph pullback leaves that outer operator and incident forcing unchanged. Its metric and mass coefficients are a small bounded perturbation of the fixed invertible form. Differentiating the inverse along finite smooth parameter slices, with the stated collar regularity, supplies the ordinary shape differentiability used in S3. No real shape-control inverse is used. The same fixed forward construction yields the Green kernel and all fixed finite-order remote/source-direction estimates used by F.

## 3. S1 — signed complete moment, all positive radii

**Exact hypotheses.** The receiver/material is the centered sound-soft ball \(B_R(0)\), \(R>0\), with the above unit plane, \(z=kR\), and \(t=d\cdot n\). Its actual normal is (q(t)). No restriction on zeros of (q), size of (z), or angular degree is imposed.

**Independently reconstructed chain.** The exact radial zero-wall solution gives

\[
q(t)=\sum_{l\ge0}(2l+1)i^l Q_lP_l(t),\qquad
Q_l=-\frac{ik}{z^2h_l(z)}.
\]

The radial Wronskian gives \(T_l'=-2j_ly_l/(z^2|h_l|^4)\) and \(\operatorname{Im}Q_l^2=-k^2 T_l'/z^2\), where \(T_l=|j_l/h_l|^2\). These signs agree with the material-outward convention.

For \(P=z^2|h_l|^2\), the radial ODE gives \(P'''+4(1-l(l+1)/z^2)P'+4l(l+1)P/z^3=0\). Its even-polynomial coefficients therefore satisfy the written positive recurrence, yielding

\[
P=\sum_{m=0}^l\frac{(l+m)!}{(l-m)!}\frac{\binom{2m}{m}}{4^mz^{2m}}.
\]

In particular both \(P\ge1+l(l+1)/(2z^2)\) and the last-term lower bound are valid, including \(l=0\). The regular Bessel series then yields the factorial majorants in `PROOF_S_MOMENT.md:117–121`. On each compact positive (z) interval they dominate the full normal series, all polynomially weighted products and derivatives, and the shifted terminal terms. They justify the moment calculation and differentiation of (W); no missing tail is being inferred from a two-mode computation.

Writing \(w_l=2l+1\), \(\Delta_l=(2l-1)(2l+3)\), \(d_l=w_l/\Delta_l\), the Legendre recurrence and orthogonality give the diagonal coefficient \(-d_l/2\) and the cross coefficient (2(l+1)(l+2)/(2l+3)). The adjacent Hankel Wronskian gives the stated imaginary contiguous product with the minus sign. With \(b_l=(l+1)(l+2)/(2l+3)^2\), the identity \(b_l-b_{l-2}=2w_l/\Delta_l^2\) for \(l\ge2\), and the explicitly treated first two indices, yield

\[
\int_{\partial B_R}(1/2-t^2)\operatorname{Im}(q(t)q(-t))\,dS
=2\pi\,[W'(z)-8zV(z)].
\]

The factor \(2\pi\) includes the physical \(R^2\) surface measure and \(z=kR\); it is not a unit-sphere-only calculation.

I checked the full derivative remainder and all real-(z) intervals:

* The rational telescoping majorant has sum (13/18); replacing its \(l=1\) term gives \(3/10+49/(180\sqrt2)<89/180\). Thus \(W'\le-\sin(2z)/3+(89/180)z\).
* On \(0<z\le1\), the exact \(l=1\) bound is less than (z/7), and the **entire** \(l\ge2\) remainder is less than (z/100), using the ratio (1/875). The sine lower bound gives \(W'<-103z/700\).
* On \([1,\pi/2]\), the \(T_0\) lower bound gives \(8zV\ge50z/81>89z/180\).
* On \([\pi/2,2]\), \(V>342/3125>1/10\); hence the upper bound for (W'-8zV) is \(1/3-11z/36<0\).
* On ([2,9/4]), both \(T_0,T_1\ge1/2\), with the displayed arctangent comparisons, and the same strict upper bound applies.
* On ([9/4,3]), \(T_1\ge3/4\), giving \(1/3-203z/900<0\).
* For \(z\ge3\), the exact two-by-two quadratic form gives \(T_0+T_1\ge1-(1+z^2)^{-1/2}\). Combined with the **all-degree** derivative estimate, this gives \(W'-8zV<1/3-61z/540\le-1/180\).

The lower bounds on (V) legitimately discard positive terms; the derivative upper bound has already paid their complete tails. Endpoint overlaps leave no exceptional radius. The saved tiny exact arithmetic diagnostic checks the contiguous cleared-denominator polynomial and selected rational margins; the analytic inequalities and tails are reconstructed here rather than inferred from that diagnostic.

**Disposition.** The signed-moment theorem follows as written. First unsupported line: **NONE**. No genuine error or carrying missing proof identified. Its raw sign is a statement for the centered coefficient-one convention; an arbitrary translation phase must not be applied to this product without normalization. S2 handles that phase explicitly.

## 4. S2 — actual compact-wall sources and the full azimuthal argument

**Exact hypotheses.** \(D_1,D_2\) are the two fixed actual materials under the same original plane; they may intersect or be nonnested. Put \(g=\overline{F_1-F_2}\). The receiving ball \(B_R(0)\) is independently specified. (a) is the actual complete zero-wall normal response on that ball to \(H_g(x)=\int_{S^2}g(\theta)e^{-ik\theta\cdot x}\,d\theta\). Its scattered part is outgoing. The hypothesis is the pointwise whole-sphere identity \(\operatorname{Re}(qa)=0\).

**Independently reconstructed chain.** Green representation gives the own-wall source

\[
F_j(\theta)=-\int_{\Gamma_j}q_j(y)e^{-ik\theta\cdot y}\,dS_y.
\]

Taking conjugates, expanding the plane, and using the full harmonic addition identity gives exactly the source coefficient vector bound in `PROOF_S_SOURCE_CHAIN.md:25`, with \(K=kL\), (L) enclosing both walls and \(M=\sum_j\int|q_j|\). These constants are finite for this pair, not uniform geometry constants. This representation does not evaluate a physical field inside the other material.

The receiver multiplier is \(a_{lm}=4\pi(-i)^lQ_lg_{lm}\). The two double-factorial denominators give a bound \(C\sqrt{l+1}(zK/4)^l/(l!)^2\). With the stated permissible harmonic phase convention \(Y_{l,-m}=\overline{Y_{lm}}\), removing just the real factor \((1-t^2)^{|m|/2}\) leaves an entire \(A_m(t)\). The Legendre derivative estimate and the complete coefficient bound give

\[
\log^+M_{A_m}(r)\le C_m\sqrt{1+r}+C_m\log(2+r).
\]

This is for each integer (m), without a common cutoff. If \(a\ne0\), at least one such azimuthal profile is nonzero. Fourier coefficients of the real identity yield \(qA_m+q^*A_{-m}^*=0\). The written sum and difference combinations of the (m,-m) profiles reduce this to \(qb+q^*b^*=0\) for a nonzero entire (b) with that same growth bound. This step does not divide by a pole factor or by (q).

The proof of the exact order of (q) is sufficient. The Frobenius recurrence for \(y_l\) has denominator (2n(2l+1-2n)), never zero at integer \(n\ge1\). For \(l\ge1\) its absolute value is at least (2l). Thus the written geometric relative-error bound gives the eventual positive lower bound for \(\operatorname{Re}Q_l\). In \(P_l(i\tau)=i^lR_l(\tau)\), every coefficient of \(R_l\) is nonnegative and its leading coefficient is ((2l-1)!!/l!). The high-degree terms of \(\operatorname{Re}q^*(i\tau)\) therefore dominate a positive exponential; the finitely many remaining terms only subtract a polynomial. Together with the one-factorial upper bound, this proves order exactly one.

The exact reflected difference \(e=q^*-q_-\) has coefficients proportional to \(j_l/|h_l|^2\), not just a qualitative small error. Its three-factorial bound gives growth at most \(\exp(Cr^{1/3}+C\log(2+r))\). The star/reflection identity \(e^*=-e_-\) is consistent.

I reconstructed the quotient step with zeros retained. Jensen's formula bounds the circular mean of \(\log^-|g_0|\) by that of \(\log^+|g_0|\) plus a constant, after removing its origin zero. If \(f_0/g_0\) is entire, this bounds its circular mean of \(\log^+\); the subharmonic Poisson bound on a circle of radius between (2r) and (3r) gives the same maximum-modulus growth class. There is no pointwise lower bound on a product or assumption that common zeros are absent.

Exact elimination of the two reflected equations gives

\[
q(bb_--b^*b_-^*)=-e b^*b_-+e_-b^*b_-^*.
\]

If the bracket is nonzero, numerator and denominator both have the order-at-most-one-half bound, and their entire quotient (q) contradicts its order one. If the bracket is zero, multiplying the original and reflected identities and cancelling the nonzero entire product \(bb_-\) gives \(qq_-=q^*q_-^*\). S1 excludes that identity by its nonzero imaginary moment. Thus \(a=0\), and every nonzero \(Q_l\) then gives \(g=0\). This is the full all-(m) conclusion.

For a receiver centered at \(x_0\), the exact density \(g_0(\theta)=e^{ikd\cdot x_0}e^{-ik\theta\cdot x_0}g(\theta)\) is the conjugated residual after coordinate translation and normalization of the original incident phase. Its source positions are translated and its coefficient bound is preserved. This justifies the stated translation qualification; rotation preserves the same argument.

**Disposition.** The actual-source exclusion follows as written. First unsupported line: **NONE**. No genuine error or carrying missing proof identified. Replacing the actual compact-wall source class by all \(L^2(S^2)\) densities would remove the extra factorial decay and is not established. There is no quantitative lower bound for the real response and no contradiction at \(g=0\).

## 5. S3 — qualitative finite descent

**Exact hypotheses.** The actual pair is distinct and in the stated CB class, one member is a ball, and the full original-plane residual \(r=F_1-F_2\) is nonzero. Relabeling permits the ball to be the first member.

**Independently reconstructed chain.** Bilinear reciprocity for a whole-wall outgoing datum (f) gives far field \(\int f\,\partial_\nu U(x;-\theta)\,dS\). Differentiating the actual zero wall gives datum (-h q). Consequently

\[
J'[h]=-2\int hG\,dS,\qquad
G=\operatorname{Re}(qN_{D_1}\overline r),\qquad J=\|r\|_2^2.
\]

The factors and conjugations are correct. S2 implies \(G\not\equiv0\), and the full sphere responses make (G) smooth. Choosing the real smooth normal speed \(h=G\) gives \(J'[G]=-2\|G\|_2^2<0\). The copied C090 pullback construction gives the actual finite-domain differentiability, so the strict derivative produces strict decrease for all sufficiently small positive parameters. A compact witness in the symmetric difference, or the positive Hausdorff separation of the distinct closed regular materials, survives a sufficiently small displacement. The ball's small normal graph is an ambient diffeomorphic material, preserving the local topological class; the other material is unchanged.

**Disposition.** This qualitative finite-step conclusion follows. First unsupported line: **NONE**. It is not a bound on the step, efficiency, normal-control norm, or repeated iteration. The receiver normally ceases to be a sphere after the step. The inspected C091 example is compatible with it: that example proves nonstationarity alongside arbitrarily poor relative gradient efficiency near the diagonal.

## 6. F1 — planar inverse, solved source, complete output, and positive balls

**Exact hypotheses.** Fix the two bounded smooth backgrounds and their own complete forward fields, and fix positive real \(\sigma,A\). Write \(R=R_{\rm rem}\), \(L=A\sqrt R\), \(\Omega_L=\{|z|<L,\ z\perp d\}\), and \(x_z=-Rd+z\). Both backgrounds remain fixed while \(R\to\infty\). The physical members add common finite balls of radius \(b=\sigma h^2>0\) at centers of square cells contained in this disk. No connected-material conclusion is claimed.

### 6.1 Complete sheet equation and coercivity

The diagnostic operator and its source are

\[
H_j a=4\pi\sigma\int_{\Omega_L}G_j(x_z,x_{z'})a(z')\,dz',\quad
A_j^s=I+H_j,\quad f_j=U_j(x_z).
\]

The fixed old-boundary solver and enclosing-sphere representation give \(s_j(x_z)=O(R^{-1})\) and \(R_j(x_z,x_{z'})=O(R^{-2})\), with the required fixed derivatives. Each of the two old returns is included. The free kernel is exactly \(\sigma e^{ik|z-z'|}/|z-z'|\), bounded on this finite disk by Schur with constant \(4\pi\sigma L\).

Fourier transforming the damped outgoing Green function gives \(i e^{i\kappa|t|}/(2\kappa)\), where \(\kappa=\sqrt{(k+i\epsilon)^2-|q|^2}\) is in the first quadrant. Thus its real part at \(t=0\) is positive. Zero extension of disk functions, Plancherel, and finite-disk operator-norm convergence as \(\epsilon\downarrow0\) prove \(\operatorname{Re}\langle H_0a,a\rangle\ge0\). The propagating multiplier is imaginary and the evanescent multiplier is positive real; the grazing singularity has not been bounded by a fictitious uniform multiplier norm.

The old-return perturbation is \(O(L^2/R^2)=O(R^{-1})\). The resulting real lower bound \(\operatorname{Re}\langle A_j^s a,a\rangle\ge\|a\|^2/2\), and the same lower bound for the Hilbert adjoint, give surjectivity and inverse norm at most two. The exact solved sources satisfy

\[
\|a_j\|=O(L),\qquad
A_1^s(a_1-a_2)=h_R=f_1-f_2-(H_1-H_2)a_2,\qquad
\|h_R\|+\|a_1-a_2\|=O(L/R).
\]

### 6.2 Actual bulk source and angular output

The exact finite-disk polar identity is \(H_01(Lu)=i\gamma+\sigma J_L(u)/(ik)\), with \(\gamma=2\pi\sigma/k\). For each \(0<|u|<1\), the boundary-distance phase has no interior stationary point on either open semicircle. Deleting small neighborhoods of the two endpoints, integrating by parts, and then restoring them proves \(J_L(u)\to0\). Its bounded magnitude gives \(E_L=\|J_L\|_{L^2(|u|<1)}\to0\) by dominated convergence. The disk center exception is measure zero and is explicitly retained; no false uniform pointwise convergence is used.

For \(T=(1+i\gamma)^{-1}\), the proved inverse applied to the actual trial residual gives

\[
\|a_j-e^{-ikR}T\|\le C L(E_L+R^{-1}).
\]

The **solved-source** full flux identity is

\[
c_{\rm rad}\|Q_j^s a\|_2^2
=4\pi\sigma\operatorname{Im}\langle A_j^s a,a\rangle,
\qquad c_{\rm rad}=k/(16\pi^2).
\]

Its sign follows by adding the Green identities on both sides of a layer with derivative jump \(-4\pi\sigma a\). Every old-wall term is zero because this layer uses the full Dirichlet Green kernel. Smooth compactly supported sheet densities approximate arbitrary disk \(L^2\) densities; the finite-disk trace and angular maps are bounded, so the identity extends to the required sources. Applying it to the **equation** for \(a_1-a_2\) gives \(\|Q_1^s(a_1-a_2)\|=O(L/R)\), including the grazing angular sector.

For the other output term, exact reciprocity gives \(B(-d,\theta)=F_1(\theta;d)-F_2(\theta;d)\). The actual direction derivative and radial remainder yield

\[
(Q_1^s-Q_2^s)a_2=t_RF+e_{\rm ang},\quad
t_R=\sigma\int e^{ikr_z}a_2(z)/r_z\,dz,\quad
\|e_{\rm ang}\|\le C\sigma(C_{\rm ang}L^3/R^2+C_{\rm ret}L^2/R^2).
\]

These are fixed-background family constants, not constants proportional to \(\|F\|\). Replacing the source by its proved bulk limit and using the **uniform** Fresnel phase expansion gives

\[
t_R\longrightarrow \frac{i\gamma}{1+i\gamma}(1-e^{i\phi}),\qquad
\phi=kA^2/2.
\]

The polar integral has sign \((2\pi/(ik))(e^{i\phi}-1)\). Thus the complete paired output is \(\alpha F+o_{L^2}(1)\), where \(\alpha=(1+i\gamma e^{i\phi})/(1+i\gamma)\). The errors are separately controlled by \(E_L\), the radial/Fresnel error \(R^{-1}\), and the complete angular/difference-source error \(R^{-1/2}\). No angular truncation is present.

### 6.3 Full trace-space realization and order of limits

For each fixed \(R\), the full sphere spaces have squared weights \((2l+1)^{-1}\) and \(2l+1\). The Laplace self-layer is an isometry between them and has quadratic form \(\|v\|_X^2\). A kernel with bounded value and separate first surface derivatives maps \(L^2\to H^1\), while its adjoint gives \(H^{-1}\to L^2\); interpolation gives \(X\to Y\). This reconstructs the full-space bound, not a finite harmonic matrix assumption.

For \(v_i=\sqrt b\,\tau_i\), the center constant-mode matrix is \(4\pi b\Phi(z_i-z_l)\). The cell comparison matrix is

\[
\frac{4\pi\sigma}{h^2}\int_{C_i}\int_{C_l}\Phi(z-z')\,dz\,dz'.
\]

It is precisely the compression of the positive-real-part planar operator on the orthonormal functions \(1_{C_i}/h\), including its self-cell entry. Every other sphere mode stays in the positive self-layer. The complete errors are:

* self Helmholtz-minus-Laplace kernel: \(O(kb)\);
* sphere-to-center cross kernel, with separate sphere derivatives: \(O(\sigma b V_h)\);
* cell-to-center kernel, treating touching and self cells by rescaling: \(O(\sigma h V_h)\),

where \(V_h=1+\log(1+L/h)+kL\). The annular sums use the two-dimensional cell density \(h^{-2}\). The near-cell integral of \(1/|z-z'|\) is finite and contributes \(O(\sigma h)\), rather than an invalid derivative estimate through a touching-cell singularity. The actual old return contributes at most \(C_D B/R^2\), \(B=Nb\le\sigma\pi L^2\). First taking \(R\) large and then \(h\) small yields the full inverse with lower bound one-half.

The actual layer representation therefore imposes every old and new zero wall and is outgoing relative to the unchanged original plane. Finite disjoint balls with collars preserve connected own fluid by local path detours. Exterior uniqueness identifies these full-density solutions with the physical fields.

For fixed \(R\), cell averaging \(P_h\to I\) strongly in disk \(L^2\), including the omitted boundary strip. Coercive Galerkin convergence gives \(a_j^h\to a_j\). The constant trial \(\widehat v_i=\sqrt b\,a_{j,i}^h\) has norm squared \(4\pi\sigma\|a_j^h\|^2\); it is only a residual test in the full sphere space. The written residual \(\rho_j(R,h)\to0\) controls **all** density modes by \(\|v_j-\widehat v_j\|\le2\rho_j\). The exact sphere flux identity then gives

\[
\|Q_j(v_j-\widehat v_j)\|\le\sqrt{2/c_{\rm rad}}\,\rho_j.
\]

The remaining cell/sphere evaluation errors use the actual smooth finite-\(R\) angular family and Galerkin convergence. They prove individual full far-field convergence at this fixed disk. The sheet and realization errors are kept separate. There is no need, and no claim, of a uniform-in-\(R\) homogenization rate.

Choose \(h(R)>0\) after \(R\), with separation, \(kb\le1/4\), coercivity, full realization error at most \(R^{-1}\), and \(h(R)\le R^{-1}\). This proves the stated actual F1 family. It also verifies \(|\alpha|^2=1-2\gamma\sin\phi/(1+\gamma^2)\); the given real positive choice \(\gamma=1,\phi=\pi/2\) indeed has \(\alpha=0\).

**Disposition.** F1 follows with its existential mesh selection and complete output norm. First unsupported line: **NONE**. No genuine error or carrying missing proof identified. It supplies actual finite positive materials and arbitrary eventual fractional reduction when \(F\ne0\), not an exact finite zero, a numerical geometry certificate, or a connected CB construction. The historical unpaid-arrow paragraph in `PROOF_F_SETUP.md` is paid by the subsequent `PROOF_F_MAIN.md`; it is not a gap remaining in this combined object.

## 7. F2 — radiation and old local fields on the same realization

**Exact hypotheses.** These are exactly F1's fixed backgrounds, positive \(\sigma,A\), and one mesh choice made small enough to pay all stated errors. Set \(\mathrm{area}_R=\pi A^2R\).

**Radiation reconstruction.** Since the pairing is linear in its first entry, the bulk limits give

\[
\langle f_j,a_j\rangle/\mathrm{area}_R\to\overline T,
\qquad \operatorname{Im}\overline T=\frac{\gamma}{1+\gamma^2}.
\]

The full flux identity therefore gives

\[
\frac{\|Q_j^s a_j\|_2^2}{\mathrm{area}_R}
\to C_\sigma=\frac{4\pi\sigma\gamma}{c_{\rm rad}(1+\gamma^2)}>0.
\]

The old \(F_j\) is fixed, so its cross term with \(Q_j^s a_j\) is only \(O(\sqrt{\mathrm{area}_R})\). The individual realization error at most \(R^{-1}\) also disappears after this squared-norm normalization. For \(\sigma=k/(2\pi), A^2=\pi/k\), the values are \(C_\sigma=16\pi^2\) and \(\mathrm{area}_R=\pi^2R/k\), giving **\(16\pi^4R/k\)**. The displayed corrected coefficient is consistent; the older typo mentioned in provenance is not used.

**Local-field reconstruction.** Expanding the source variable in \(\Phi(x-x_z)\), then applying the same fixed old-boundary correction, gives

\[
G_j(x,x_z)=\frac{e^{ikr_z}}{4\pi r_z}U_j(x;-\omega_z)
+O_{C^m(K)}(R^{-2}).
\]

It holds on every fixed compact in the true old exterior, and by fixed smooth boundary regularity on own-side old-wall collars. Direction differentiation of the actual fixed forward family gives \(U_j(x;-\omega_z)=U_j(x;d)+O_{C^m(K)}(|z|/R)\). Using \(\|a_j\|_1=O(L^2)\) then gives the written local error \(C_{j,K,m}(E_L+R^{-1/2}+R^{-1})\) and limit \(\alpha U_j\). Taking one more derivative yields the old normal traces, with their own-side convention.

The fixed-\(R\) transfer to physical balls is valid in these norms as well. In particular, full trace duality bounds a separated layer evaluation by a constant times \(\sqrt{Nb}\,\|v\|_{\ell^2X}\); \(Nb\) stays bounded when this disk is fixed. Thus the density residual does not acquire an uncontrolled factor from the increasing number of balls. Smooth evaluation kernels also control the Galerkin and cell errors. This is the bounded evaluation step asserted in the written proof, not a new physical approximation.

The single diagonal mesh can pay a growing **finite** list of compact/derivative tests, together with old-wall collar tests and the full far field. Choose the exhaustion index slowly enough that its current compacts are separated from the remote disk; every fixed compact and finite derivative order is eventually included. These are simultaneous local conclusions, not uniform estimates on growing regions. The source supplement below adds only finitely many further scalar tests at each \(R\).

**Disposition.** Both F2 conclusions follow on the same chosen realization. First unsupported line: **NONE**. No genuine error or carrying missing proof identified. At \(\alpha=0\), local old total fields and old normals vanish while each individual far-field norm grows like a constant times \(\sqrt R\). The unaltered unit incidence for each finite member is compatible with these limits because the additional material escapes to infinity.

## 8. Source supplement — actual new-wall normal mass

**Exact hypotheses.** Use that same finite positive-ball family and sufficiently small \(h\), so \(kb<\pi\). Let \(q_{j,R}\) be the actual material-outward total normal derivative on the new physical spheres.

**Independently reconstructed chain.** The mathematical expression \(U_{\rm old}-w\) is defined in the old exterior, including the locations of the future balls. Inside each such ball it solves homogeneous Helmholtz and has zero trace. The first interior Dirichlet eigenvalue of a radius-\(b\) ball is \(\pi^2/b^2>k^2\); hence this auxiliary expression vanishes inside. Its exterior derivative jump is \(+\tau_i/b\), because the subtracted single layer has jump \(-\tau_i/b\). Therefore the actual new exterior normal is \(q_{\rm new}=\tau_i/b\). This is an identification of the solved density, not a prescribed charge.

The physical area factor gives

\[
\sum_i\int_{\partial B_i}q_{\rm new}\,dS
=\sum_i\sqrt b\int_{S^2}v_i\,dS.
\]

Duality against the constant harmonic, whose \(Y\) norm is \(\sqrt{4\pi}\), gives the written error \(2\sqrt{4\pi Nb}\,\rho_j(R,h)\) relative to \(4\pi\sigma\int_{\Omega_h}a_j^h\). Galerkin convergence pays the remaining charge error at fixed \(R\). This only uses the integral functional on \(H^{-1/2}\); it does **not** infer an \(L^1\) density bound from a negative Sobolev norm. Actual finite smooth walls provide classical smooth normals, so their individual \(L^1\) integrals are defined.

The same diagonal mesh can make these scalar errors small alongside all earlier tests. The bulk source then gives

\[
\frac{e^{ikR}}{\mathrm{area}_R}\sum_i\int q_{j,R}\,dS
\to4\pi\sigma T,
\qquad
\liminf\frac{\sum_i\int|q_{j,R}|\,dS}{\mathrm{area}_R}
\ge4\pi\sigma|T|.
\]

The second conclusion is the triangle inequality after the first limit, not a missing trace estimate. At the stated zero-multiplier choice the unnormalized lower asymptotic cost is \(\sqrt2\,\pi^2R\) for each problem's added-wall source mass.

**Disposition.** The source supplement follows, including its sign, phase, area factor and simultaneous mesh choice. First unsupported line: **NONE**. No genuine error or carrying missing proof identified. It is an individual source cost. It neither controls the signed **difference** of the two new-wall sources from below nor bounds every representation of the paired residual.

## 9. Dependency and quantitative-cost audit

The three copied originals were fully read. Their roles are narrower than all their historical claims:

* `DEP_FULL_SPHERE_SPACES_AND_FORWARD.md`: the full harmonic trace norms, interpolation, fixed old-background inverse and remote estimates, and all-wall physical identification were reconstructed and used. The axial Toeplitz theorem is not a premise of the planar coercivity proof.
* `DEP_COMPLETE_FLUX_RECIPROCITY.md`: the full derivative-jump flux, its positive sign and \(k/(16\pi^2)\) normalization, and bilinear reciprocity were reconstructed and used. The old axial uniform radiation bound and uncontrolled scalar return are not imported. Its reference to a separate D2_002 finite-array output bound is unnecessary for the used flux identity: boundedness at fixed geometry follows directly by duality against the smooth full testing family.
* `DEP_C090_C091.md`: the fixed complete outgoing inverse, safe pullbacks, own-side regularity, reciprocal formula and finite-parameter physical differentiation were reconstructed. The included Hessian derivation keeps \(2w\Lambda(wq)+q[Hw^2+2\tau\cdot\nabla_\Gamma w-\mathrm{II}(\tau,\tau)]\); its integrated tangential term keeps the area density inside the divergence. Its critical \(H^{1/2}\) estimate is consistent with full DtN duality. S3 only needs the weaker ordinary finite-slice differentiability. C091's actual small-amplitude sequence, factorial adjoint estimates, nonlinear-error payment and nonstationarity were inspected for the comparison below, not used to prove S1 or S2.

No public paper theorem is a carrying black box here. Bibliography in the copied C090 source is provenance; I did not inspect those external papers or grant them a novelty verdict. Likewise no acceptance transfers to unprovided old files merely mentioned in the originals.

All non-explicit constants used in F are finite norms of the two fixed complete forward families, the stated kernel estimates, or fixed compact/derivative tests. Their finiteness is justified; their numerical size is not certified. In particular \(C_{\rm ang}, C_{\rm ret}, C_D, C_{12}\) cannot be silently replaced by multiples of \(\|F_1-F_2\|\). The limit \(E_L\to0\) and the fixed-\(R\) realization convergence suffice for the stated existence selection but give no advertised effective rate.

The costs belong to this actual family:

\[
N h^2\sim\mathrm{area}_R,\quad
\sum_i b_i\sim\sigma\mathrm{area}_R,\quad
\sum_i|\partial B_i|=4\pi\sigma^2h^2|\Omega_h|,\quad
\sum_i|B_i|=\frac{4\pi}{3}\sigma^3h^4|\Omega_h|.
\]

Small area and volume do not control reach, support or source norms. The ball radii tend to zero, reach is at most \(b\), the component count grows, and support reaches distance \(R\). With a nonempty fixed background the diameter is at least \(R-C_{\rm old}-b\). The shared added sphere walls are exposed in both problems. Adding connectors would change the exact response and is not paid by any of these estimates.

## 10. Four separate assessment axes and nearest inspected prior

| Clause | Correctness of frozen scoped chain | Increment over the targeted inspected prior | Actual physical state/range increment | Original CB/SC contribution |
|---|---|---|---|---|
| S1 | Reconstructed; no unsupported line identified | The included C091 fixed-radius factorial analysis does not contain this signed moment for every \(kR>0\). The radial identities themselves are standard/reconstructed ingredients. | A strict full physical moment for every centered sphere radius; not a new equal-data pair. | Supplies the sphere exclusion ingredient only. |
| S2 | Reconstructed, essentially using the compact-wall source class | Compared with the included C091 particular sequence, this excludes a nonzero **actual** residual from annihilating an independently specified sphere receiver, for every radius and all azimuths. | A qualitative restriction on actual residual-generated normals; no bounded response inverse. | Does not rule out zero residual or treat general nonspherical receiver stationarity. |
| S3 | Reconstructed qualitative finite consequence | Included C091 already proves nonstationarity for its specially constructed near-diagonal sphere/graph pairs. The scoped increment is the universal nonzero-residual sphere-member case; the shape formula itself is not new. | A lawful arbitrarily small finite descent exists for such a pair. No uniform efficiency, protected continuation or continuing sphere class. | A local descent statement, not matching or general uniqueness. |
| F1 | Reconstructed with all-angle error and positive-ball realization | The inspected axial dependencies give forward/flux tools and an actual scalar-return identity but do not evaluate this transverse solved-source multiplier. Claims about older phase037 shielding are not independently checked here. | Exact original-plane finite **disconnected** materials realize the stated multiplier asymptotically; at the special parameters the paired residual tends to zero. | No new CB matching region, connected realization, finite exact equality or controlled CB near-root. |
| F2 | Reconstructed on the same diagonal family | The flux identity is already in the inspected dependency. The specific transverse radiation coefficient and old local-field limit are the additional calculation. | Quantifies diverging individual radiation and the own old-field/normal limit. | Explains costs and noncommuting limits, not an exclusion of all possible CB mechanisms. |
| Source supplement | Reconstructed on that same family | Adds the actual layer-to-normal identification and charge asymptotic to this particular transverse realization; no universal source-minimization assertion. | Individual new-wall source mass has the stated positive linear-area lower cost. | Does not bound minimal paired-residual sources and supplies no endpoint exclusion. |

The precise inspected C091 limitation is important: both of its materials converge to the same sphere, while their actual residuals remain nonzero and their relative full real gradients tend to zero factorially (even faster after fixed heat smoothing). Its positive amplitudes pay the nonlinear errors using the exact nonzero linear-response norms. Thus it establishes neither a protected non-diagonal region nor a contradiction to S3. It rules out promoting qualitative nonstationarity to a uniform relative efficiency claim on a region approaching the diagonal.

The precise inspected axial limitation is also important: the old forward and flux results retain an actual solved scalar \(t_N\); they do not establish its useful contraction inequality. The current planar proof derives a different operator and solves its source rather than substituting old scalar or isolated-ball charges. This supports the limited comparison above. It is **not** a worldwide or full-corpus firstness assessment. The named older shielding mechanism outside this packet was not opened, so I do not independently certify its relationship beyond the packet's declared comparison boundary.

## 11. Error classification, reproducibility, and closeout

**Genuine mathematical error:** none identified in the declared chain. **Missing carrying proof:** none identified. **Wording/scope:** the historical author-only labels and the supplement's frozen statement that review had not yet been requested are provenance, not live review status. The statement's exclusions of arbitrary \(L^2\) sources, uniform descent efficiency, connected F materials, exact finite roots and worldwide novelty are necessary and supported by the actual proof. No packet edit is proposed or performed.

**First open arrow beyond this scoped object:** obtain or exclude controlled actual residual correction in the original connected-material class while maintaining protected distinctness and sufficient cumulative geometry/control bounds. Neither S3's one step nor F's escaping disconnected family supplies that arrow. This is not a missing premise of the scoped S/F statements.

To reproduce this review, first recompute every frozen hash and compare `READ_SCOPE.json`. Read the two statements and all named proofs/dependencies in the recorded ranges. Check the S1 Wronskian/Legendre calculation and six interval bounds, the S2 two-/three-factorial growth and quotient elimination, the full planar quadratic form and solved-source flux, and then the fixed-\(R\) full-density realization before making any diagonal selection. Finally check the radiation normalization, own-side local Green expansion and actual normal jump with the physical area factors. `PROPOSITION_CHECKS.ps1` and its saved actual output supply only the named tiny exact integer/rational diagnostic; they are not a numerical scattering certificate or a substitute for these infinite-dimensional arguments.

No tool or computation failure occurred in this review; the separate `TOOL_AND_COMPUTATION_STATUS.json` records that fact and the actual limited diagnostic. No service was invoked, no denied capability was retried, no network search or model probe was made, and no Goal/Git/GitHub/account/configuration/database action was taken. All writes are new files in R3's permitted directory.

R3 has **no descendants and no pending owned requests**. The initial report and its evidence are complete for Main to inspect. No further stage, background work or publication is promised.
