# R009 A: the second characteristic endpoint and the forced annular lifting

RH_MODE=RETHLAS_ONLY. Role A, history-aware author. Activation `CB2D-R009-20261019T044601Z-54288054`; original problem `cb2d/CB2D-R001-20261016`. T0 `2026-10-19T04:46:01.745453+00:00`, absolute HARD_END `2026-10-19T10:46:01.745453+00:00`. Requested `gpt-6-astra/ultra`; actual backend identity UNKNOWN. Mathematical baseline `a1d964c5e2ee721773036874f0d5c653997bcc5d`; task commit `73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0`. Local hashes bind the actual copies; no live Git verification is claimed.

This is an author derivation and failed-route checkpoint, level **D**. It does not exclude an actual collar, establish M/N2, or supply an original-problem blueprint. The argument below carries out two different calculations, then actually substitutes the first into the second. No new independent review, Rethlas service, Lean build, auxiliary physical scattering problem or adjustable source is used.

## 1. Fixed hypotheses, historical scope, and notation

Assume only for contradiction an original strict nested equal-data pair
\(\overline {D_-}\subset D_+\), with the original fixed \(k>0,d\in S^1\), coefficient-one \(p(x)=e^{ikd\cdot x}\), full smooth Jordan boundaries, and actual fields and sources. Set
\[
 \mathcal A=D_+\setminus\overline {D_-},\qquad U=U_-|_{\mathcal A},\qquad
 q_j=\partial_{\nu_j}U\big|_{\Gamma_j},\quad j=-,+.
 \tag{1.1}
\]
For \(j=+\), the conormal equality follows from the actual equality on the common exterior and smooth traces across a wall lying in \(G_-\). The annular outward normals are \(-\nu_-\) and \(+\nu_+\). Thus \(U\) solves \((\Delta+k^2)U=0\) and has zero trace on BOTH complete walls. It is nonzero on \(\mathcal A\): vanishing on that open set would make the original inner total field zero throughout its connected exterior, contradicting its plane-plus-outgoing behavior. This uses no spectral inverse or simple-eigenvalue assumption.

The actual mixed collar, if it exists, is the one reached from the original outer-wall zero germ on the original normalized \(S\), with its original \(R\), covering disk and angular \(\mu\). Write
\[
 X(t)=(b(t),c(t)),\quad c(t)=\phi(b(t))\in G_-^*,\quad
 \tau=b'(t),\quad |\tau|=1,
\]
\[
 \mathbf F_t(\xi)=\boldsymbol{\mathcal X}_0(\xi)
 -\frac i2\int_t^T J((\xi_1-b(r))(\xi_2-\bar b(r)))
            \binom{q_-(r)}{\bar q_-(r)}dr
 +\frac{i\nu}{2}\mathbf B(\xi),\qquad \mathbf F_t(X(t))=0.
 \tag{1.2}
\]
The upper endpoint \(T\), complete reference \(\boldsymbol{\mathcal X}_0\), and actual integer \(\nu\) remain fixed on this collar. In particular, \(\boldsymbol{\mathcal X}_0\) contains \(p,p^{-1}\), full \(E,E^c\), all logarithms and remote arcs. Set
\[
 A=\partial_{\xi_2}F_{1,t}(X(t)),\quad
 B=\partial_{\xi_2}F_{2,t}(X(t)),\quad
 \Delta=q_- B-\bar q_- A\ne0.
\]
The scalar \(B\) here is not the vector entire period \(\mathbf B\). R007 B002 and its exact R1 report pay local analytic wall/graph/density and both-phase continuation in this stated collar. No global continuation of the entire inner wall is assumed.

R008 MAIN001 v2 and its exact R1/R2 first reports pay, conditionally on this actual collar, a nontrivial compact subarc event with
\[
 \mu(E_I)\ge\frac{1-|\xi_*|}{1+|\xi_*|}\omega_V^{u_*}(I_0)>0.
 \tag{1.3}
\]
They do not establish collar existence or zero mass. R005 C retains precisely its old scoped AUDIT_FINDING_ONLY: the hypothetical N2 pair forces positive Mixed mass for this same source, S and original mu. Its nineteen antecedents are not reaudited here, and it gives neither corner nullity nor nondegenerate-collar existence. The present calculations do not use C to prove anything stronger.

The R008 finite-base R bound and whole-OPEN \(P_{\rm hist}=0\) theorem retain the scopes in MAIN005. Neither is used as properness, a finite global branch bound, a zero-mass theorem, or an assertion about positive-measure zero sets. Those deeper chains are not independently reaudited here.

## 2. Complete kernels and the exact comparison references

Let \(\kappa=k^2/4\), and distinguish phase \(\epsilon\in\{1,2\}\) from wall \(j\in\{-,+\}\):
\[
 \mathbf p=(p,p^{-1})^T,\quad
 \mathbf f_j=(q_j,\bar q_j)^T,\quad
 \mathbf u=(U,\bar U)^T\quad\hbox{on the physical annulus}.
\]
Here the second row is the original companion, not another physical incident experiment. For a mixed field point \((b,c)\) and physical source variable \(a\), set
\[
 t_a=(b-a)(c-\bar a),\quad
 J(t)=\sum_{m=0}^{\infty}\frac{(-\kappa t)^m}{(m!)^2},
\]
\[
 E_1(t)=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J(t)
 +\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa t)^m}{(m!)^2},\quad
 E_2=E_1-\frac i2J,
\]
\[
 \Phi_\epsilon(t_a,\ell_a)=E_\epsilon(t_a)-\frac{J(t_a)}{4\pi}\ell_a,
 \qquad e^{\ell_a}=(b-a)(c-\bar a).
 \tag{2.1}
\]
The harmonic-number sum in (2.1) is the same signed full series as the original source formula. The identity
\[
 (t\partial_t^2+\partial_t+\kappa)E_\epsilon=J'/(2\pi),\quad
 (t\partial_t^2+\partial_t+\kappa)(J\log t)=2J'
 \tag{2.2}
\]
shows that the COMPLETE \(\Phi_\epsilon\), not its regular part alone, solves the source-variable Helmholtz equation away from its characteristic endpoints and cuts. To check (2.2), put \(a_m=(-\kappa)^m/(m!)^2\). The coefficient of \(t^n\) in the first expression is
\(\kappa a_n(H_n-H_{n+1})/(2\pi)=-\kappa a_n/(2\pi(n+1))\), the coefficient of \(J'/(2\pi)\). This proves the recurrence for every \(n\), without a truncation argument.

For any specified source-log references define
\[
 I_{j,\epsilon}^{\rm ref}(b,c)=\int_{\Gamma_j}
        \Phi_\epsilon(t_a,\ell_{j,a}^{\rm ref})f_{j,\epsilon}(a)ds_a,
 \qquad B_\epsilon=\int_{\Gamma_j}J(t_a)f_{j,\epsilon}(a)ds_a.
 \tag{2.3}
\]
Equality of the original complete far fields gives the SAME entire \(B_\epsilon\) for the two original walls. This statement alone is old and supplies no new constraint. It does not identify the two densities or any restricted source arc.

Choose the inner reference to match exactly \(\boldsymbol{\mathcal X}_0-i\mathbf A_t/2\) in (1.2). At \((b(t),c(t))\), this means
\[
 \mathbf p-\mathbf I_-^{\rm ref}
 =\boldsymbol{\mathcal X}_0-\frac i2\mathbf A_t,
 \qquad \mathbf p=\mathbf I_-^{\rm ref}-\frac{i\nu}{2}\mathbf B.
 \tag{2.4}
\]
This is the original matched fixed-END source formula, not a new arbitrary analytic reference or a new choice of \(\nu\). Changing an intermediate log chart requires the corresponding deterministic integer and source-arc changes together.

## 3. Attack 1: both characteristic cuts in the actual annulus

### Statement and exact additional range

First treat an open subarc on which \(y(t)=\bar c(t)\in\mathcal A\). For each fixed point on that subarc, choose a simple cut from \(b\in\Gamma_-\) to \(\Gamma_+\) and a second cut from \(y\) to \(\Gamma_+\), disjoint except possibly at separately resolved outer endpoints. Such cuts exist in a smooth annulus: cut the annulus along the first path, then connect the interior point to the outer boundary in the resulting simply connected domain. No path on S or closed root orbit is being asserted.

On the slit annulus choose the two characteristic logarithms. For each cut \(e\), choose a normal \(n_e\) pointing from its minus side to its plus side, and record its ACTUAL sign
\[
 [\ell]_e=2\pi i\varepsilon_e,\qquad \varepsilon_e\in\{1,-1\},
 \qquad [\Phi_\epsilon]_e=-\frac{i\varepsilon_e}{2}J(t_a).
 \tag{3.1}
\]
The antiholomorphic source factor has the opposite winding from the holomorphic one; the signed \(\varepsilon_e\) convention keeps this explicit rather than silently making both +1. Define
\[
 \mathcal C_\epsilon=
 \sum_e\varepsilon_e\int_e
 \{u_\epsilon\partial_{n_e}J(t_a)-J(t_a)\partial_{n_e}u_\epsilon\}\,ds.
 \tag{3.2}
\]
Both Cauchy traces in (3.2) belong to the same actual annular U or its physical conjugate. They are not exterior-wall interior-zero fields. The full identity is
\[
 \boxed{\quad
 I_{-,\epsilon}^{\rm cut}-I_{+,\epsilon}^{\rm cut}
 =-\frac i2\mathcal C_\epsilon-\frac12u_\epsilon(y).
 \quad}\tag{3.3}
\]

### Proof: cut sides, endpoints, and integrability

Apply Green's identity for \(u_\epsilon\) and the COMPLETE \(\Phi_\epsilon\) to the slit annulus with small endpoint disks removed. On the material walls, \(u_\epsilon=0\), and the annular normals give exactly \(I_-^{\rm cut}-I_+^{\rm cut}\) in the boundary sum \(\int(u_\epsilon\partial_n\Phi_\epsilon-\Phi_\epsilon\partial_nu_\epsilon)\).

The paired sides of a cut contribute
\[
 -\int_e\{u_\epsilon\partial_{n_e}[\Phi_\epsilon]
                 -[\Phi_\epsilon]\partial_{n_e}u_\epsilon\}ds
 =\frac{i\varepsilon_e}{2}\int_e
       (u_\epsilon\partial_{n_e}J-J\partial_{n_e}u_\epsilon)ds.
\]
These signs use the outward normal +\(n_e\) of the minus-side region and -\(n_e\) of the plus-side region.

At the interior endpoint \(a=y\), write \(a=y+re^{i\theta}\). Since \(b\ne y\), one characteristic factor vanishes and the other does not. On the chosen bounded-argument branch,
\[
 \Phi_\epsilon=-\frac1{4\pi}\log(c-\bar a)+O(1)+O(r|\log r|),
 \quad \partial_{n_{\rm hole}}\Phi_\epsilon
 =\frac1{4\pi r}+O(1+|\log r|).
 \tag{3.4}
\]
The normal of the removed disk is inward radial. Since \(u_\epsilon(a)=u_\epsilon(y)+O(r)\), its boundary integral tends to \(u_\epsilon(y)/2\). The term involving \(\Phi_\epsilon\partial_nu_\epsilon\) is \(O(r|\log r|)\) and tends to zero. The same radial coefficient occurs for either phase; the difference in E is regular.

At \(b\), the actual physical Dirichlet trace implies \(u_\epsilon=O(r)\). Hence the small boundary contributions are \(O(r)+O(r|\log r|)\) and vanish, even though the source kernel has its other logarithmic endpoint there. The outer cut endpoints are regular for this interior-y case and their small-circle terms vanish. Full wall logarithms are integrable; the usual local arclength bound \(\int_0^\delta|\log s|ds<\infty\) pays the limits. Sum all boundary contributions, use the homogeneous source-variable equations (2.2), and obtain (3.3).

This is the finite-coordinate extension that R008 MAIN003 §4 explicitly did not claim: there its \(w\in G_+^*\) premise kept the second endpoint outside the annulus. The old formula remains correct in that old range. We have not added an unrecorded assumption that every collar lies in the new range.

### Full source-arc and actual-layer conversion

On each complete physical wall, compare the slit source log to its own specified reference:
\[
 \ell_{j,a}^{\rm cut}-\ell_{j,a}^{\rm ref}=2\pi i m_j(a),\qquad
 M_{j,\epsilon}=\int_{\Gamma_j}m_j(a)J(t_a)f_{j,\epsilon}(a)ds_a.
 \tag{3.5}
\]
The integer function is piecewise constant on the actual source arcs separated by the old cut and the new cut endpoints. It is not replaced by one freely chosen whole-wall integer. Directly,
\[
 I_{j,\epsilon}^{\rm cut}=I_{j,\epsilon}^{\rm ref}-\frac i2M_{j,\epsilon},
\]
\[
 \mathbf I_-^{\rm ref}-\mathbf I_+^{\rm ref}
 =-\frac i2\boldsymbol{\mathcal C}-\frac12\mathbf u(y)
                  +\frac i2(\mathbf M_--\mathbf M_+).
 \tag{3.6}
\]
Since \(b\in D_+\) and \(c\in D_+^*\), the outer SOURCE reference may be taken to be its actual ii branch. The complete original identity gives \(\mathbf I_+^{ii}=\mathbf p\). This identity follows by holomorphic continuation of the physical interior zero identity on the connected product \(D_+\times D_+^*\); it says nothing about the annular physical U. In particular the \(\mathbf u(y)\) in (3.6) remains.

Combine (2.4) and (3.6):
\[
 \boxed{\quad
 \mathbf u(y)=-i\boldsymbol{\mathcal D},\qquad
 \boldsymbol{\mathcal D}=
 \boldsymbol{\mathcal C}-\mathbf M_-+\mathbf M_++\nu\mathbf B.
 \quad}\tag{3.7}
\]
This is two complete rows with the actual q and bar q, both actual full walls, all E/Ec/log terms implicit in their explicitly written integrals, both cuts, both endpoint conventions and the original integer. No root or germ is declared returned.

The physical conjugacy of the LEFT side gives only
\[
 \mathcal D_2=-\overline{\mathcal D_1},\qquad
 -\mathcal D_1\mathcal D_2=|U(y)|^2.
 \tag{3.8}
\]
Equation (3.8) does not make either cut pairing a modulus square at the mixed point. It just identifies the nonnegative physical quantity after all original complex terms have been included. Nothing here makes that quantity zero.

### First failed implication and coverage

The failed implication is **(3.7) implies \(\boldsymbol{\mathcal D}=0\)**. That would require an unproved zero value of the actual annular field at y, or some genuinely new global relation on the whole bracket. Substituting the outer ii zero into \(\mathbf u(y)\) is false domain identification.

If \(y\in G_+\), there is no interior endpoint and R008's old formula applies, with the outer specified ie reference still present and not zero. If \(y\in\Gamma_+\), a separate one-sided limiting Green identity has a boundary endpoint where \(U=0\); its endpoint term vanishes. This boundary case is not inferred by uniform estimates as the interior endpoint coalesces with the wall, nor is it used for exclusion here. The local collar may meet any of these three regions; no exhaustiveness of the interior-y subcase is claimed.

The original same-S association is used in (1.2)/(2.4) to select the actual two zeros, history and integer. This Green computation does NOT subsequently use connectedness to construct an extra cycle or a globally single-valued lifting. That is exactly why its identity is compatible with the already assumed source system. Differentiating (3.7) along the actual collar merely differentiates that identity, including moving-cut and endpoint terms; it cannot be counted as a new independent row.

## 4. Attack 2: the original plane forces a nonzero global lifting defect

This mechanism works in the entire actual physical annulus, rather than at a source-kernel mixed point. It does not invoke a bounded inverse at resonance. Let \(L=\Delta+k^2\) and use \(\langle f,g\rangle=\int_{\mathcal A}f\bar g\), linear in the first slot.

### Lemma: exact outgoing flux in the fixed normalization

For the original outer scattered field \(s_+=U_+-p\), Green's identity outside \(D_+\) and the original outgoing asymptotics give
\[
 \operatorname{Im}\int_{\Gamma_+}\bar s_+\partial_{\nu_+}s_+ds
 =\frac1{8\pi}\int_{S^1}|F(\theta)|^2d\theta=:\mathcal Q>0.
 \tag{4.1}
\]
Indeed the squared far-field amplitude is \(|F|^2/(8\pi kr)\); multiplication by the leading radial derivative \(ik\), boundary length r, and taking imaginary part gives \(1/(8\pi)\). The derivative expansion follows also by differentiating the complete layer with its fixed compact source, so a derivative of a bare big-O remainder is not assumed. On the wall \(s_+=-p\), \(\partial_\nu s_+=q_+-\partial_\nu p\), and \(\int_{\Gamma_+}d\cdot\nu_+ds=0\). Therefore
\[
 \mathcal Q=-\operatorname{Im}\int_{\Gamma_+}\bar p q_+ds
 =\operatorname{Im}F(d)>0.
 \tag{4.2}
\]
Here F is the same fixed-incidence far field. F cannot vanish identically, by outgoing uniqueness and the nowhere-zero original incident plane on a nonempty wall. This optical identity is inherited standard source mathematics (also reconstructed in the fully read R001 source-radiation body), not a new exclusion.

### Proposition: no homogeneous separating lifting; quantitative forced remainder

For EVERY \(V\in H^2(\mathcal A)\) with traces
\[
 V|_{\Gamma_-}=0,\qquad V|_{\Gamma_+}=p,
 \tag{4.3}
\]
one has
\[
 \boxed{\quad \langle LV,U\rangle=\overline{F(d)},\qquad
 \|LV\|_{L^2(\mathcal A)}\ge
       \frac{|F(d)|}{\|U\|_{L^2(\mathcal A)}}\ge
       \frac{\mathcal Q}{\|U\|_{L^2(\mathcal A)}}>0.\quad}
 \tag{4.4}
\]
Thus no homogeneous Helmholtz solution has (4.3), and even a sequence of such liftings cannot have its L2 forcing tend to zero. Constants belong to this actual hypothetical pair, not uniformly to all geometries.

Proof: U has zero trace and LU=0, so Green's identity, including the annular inner normal, gives
\[
 \langle LV,U\rangle
 =-\int_{\Gamma_+}p\bar q_+ds
 =-\overline{\int_{\Gamma_+}\bar p q_+ds}
 =\overline{F(d)}.
\]
Cauchy--Schwarz and (4.2) give (4.4). No eigenvector was deleted, no scalar spectrum was assumed, and no derivative of measured data in k or in incidence was used.

In particular choose any REAL smooth \(\chi\) equal to 0 near the entire inner wall and 1 near the entire outer wall. The actual test lifting \(V_+=\chi p\) has
\[
 g_+=L(\chi p)=p(\Delta\chi+2ikd\cdot\nabla\chi),\qquad
 \langle g_+,U\rangle=\overline{F(d)}.
 \tag{4.5}
\]
This displays the compulsory volume forcing. Treating \(p\chi\) as a homogeneous solution would contradict the directly computed nonzero projection. This is the real-variable analogue of retaining the \(ph\) forcing, not a way of deleting it.

For \(V_-=\chi p^{-1}\), let \(g_-=L V_-=\bar g_+\). The FULL two-phase pairing is
\[
 \begin{pmatrix}
  \langle g_+,U\rangle&\langle g_-,U\rangle\\
  \langle g_+,\bar U\rangle&\langle g_-,\bar U\rangle
 \end{pmatrix}
 =\begin{pmatrix}
  \overline{F(d)}&\overline{F(-d)}\\
  F(-d)&F(d)
 \end{pmatrix}.
 \tag{4.6}
\]
The -d is an OBSERVATION direction in the original single column, not a second illumination. The determinant is \(|F(d)|^2-|F(-d)|^2\), whose sign or nonvanishing is not assumed. Both rows have been retained; no artificial positive matrix is produced.

If \(E=\ker(-\Delta^D_{\mathcal A}-k^2)\) is the full eigenspace and \(P_E\) its orthogonal projection, then U belongs to E and
\[
 \|P_Eg_+\|\ge |F(d)|/\|U\|>0.
 \tag{4.7}
\]
For any two liftings with the same traces, their difference has zero trace; pairing its L-image with EVERY e in E gives zero. Thus this full resonant projection is independent of the lifting. This is a consequence of the Green identity, not an arbitrary inverse-operator construction. Formula (4.7) is not a coercive estimate for U and does not exclude U.

### A nonphysical countercheck of the inference from a forcing obstruction

On the one-dimensional interval (0,pi), take \(L_1=d^2/dx^2+1\), \(u=\sin x\), \(p_0=e^{ix}\), and \(v=(x/\pi)p_0\). Then \(L_1u=0\), both endpoint values of u vanish, and
\[
 L_1v=(2i/\pi)e^{ix},\qquad
 \int_0^\pi (L_1v)u\,dx=-1
 =-v(\pi)u'(\pi).
\]
The nonzero lifting defect coexists with the nonzero Dirichlet eigenfunction. This is ONLY a differential-equation countercheck of the inference “a separating lifting is obstructed, hence the resonant field cannot exist.” It is not a planar physical obstacle, has no original outgoing scattering realization, and does not refute N2 or the original problem. It does not test away the extra optical condition (4.2); it shows why a bridge from that condition to a forced nonexistent lifting must actually be supplied.

## 5. Executed gluing check: volume, boundary, cut and endpoint defects

For a piecewise H2 function V on an annulus cut into finitely many smooth pieces, suppose first its endpoint behavior is bounded and regular enough that small-circle contributions vanish. Put
\[
 r_-=V|_{\Gamma_-},\qquad r_+=V|_{\Gamma_+}-p,\qquad f=LV
 \quad\hbox{on each open piece}.
\]
With the same plus/minus convention define its jump pairing
\[
 \mathcal J(V)=\sum_e\int_e
      \{\bar U[\partial_{n_e}V]-[V]\partial_{n_e}\bar U\}ds.
\]
Piecewise Green gives the exact defect budget
\[
 \boxed{\quad\overline{F(d)}=
  \int_{\mathcal A}f\bar U
  +\int_{\Gamma_+}r_+\bar q_+ds-\int_{\Gamma_-}r_-\bar q_-ds
  +\mathcal J(V).\quad}
 \tag{5.1}
\]
If V has logarithmic interior endpoints, use the punctured domain and add the term \(-\mathcal E(V)\) on the right, where
\[
 \mathcal E(V)=\lim_{\epsilon\downarrow0}\sum_{\text{endpoint circles}}
    \int(\bar U\partial_{n_{\rm hole}}V-V\partial_{n_{\rm hole}}\bar U)ds.
 \tag{5.2}
\]
No unproved H2 assertion about a logarithmic endpoint is needed: (5.1)--(5.2) are read on the truncated pieces before taking the displayed, explicitly paid limits.

To verify the sign, the outer walls contribute \(\overline{F(d)}-\int r_+\bar q_++\int r_-\bar q_-\). The two cut sides contribute \(-\mathcal J(V)\), and endpoint circles contribute \(\mathcal E(V)\). Their sum equals \(\int f\bar U\). Rearrangement gives (5.1) with -\(\mathcal E\).

Consequences that are actually paid:

* A global homogeneous V has a nonzero boundary mismatch functional equal to \(\overline{F(d)}\).
* A piecewise homogeneous V with the desired boundary traces must have nonzero cut/endpoint defect \(\mathcal J(V)-\mathcal E(V)=\overline{F(d)}\).
* A smooth separator \(\chi p\) puts the same nonzero defect entirely into the volume term (4.5).

These statements specify what cannot be thrown away. They do not prove that the original mixed collar produces a V with all defects zero.

### Actual substitution of the full kernel, rather than a proposed future calculation

Use the second-phase COMPLETE source kernel from Attack 1 as a physical-source-variable test:
\[
 V(a)=\Phi_2((b-a)(c-\bar a),\ell_a^{\rm cut}).
\]
Its piecewise forcing is zero by (2.2). With \(\Delta I_2=I_{-,2}^{\rm cut}-I_{+,2}^{\rm cut}\), the four terms in (5.1)--(5.2) are exactly
\[
 \int f\bar U=0,\quad
 \int r_+\bar q_+-\int r_-\bar q_-
       =-\Delta I_2+\overline{F(d)},
\]
\[
 \mathcal J(V)=-\frac i2\mathcal C_2,\qquad
 \mathcal E(V)=\frac12\bar U(y).
 \tag{5.3}
\]
Substituting the fully computed (3.3),
\[
 -\Delta I_2-\frac i2\mathcal C_2-\frac12\bar U(y)=0.
 \tag{5.4}
\]
Thus (5.1) becomes exactly \(\overline{F(d)}=\overline{F(d)}\). The apparent nonzero optical obstruction does NOT turn this full kernel into a forbidden separator: the kernel does not have traces (0,p), and its boundary defects, cuts and endpoint retain the exact compensation. Including the source-arc conversions (3.5) merely rewrites the same identity with their full compensating terms.

There is a simpler physical check on a proposed source-only separator. On the actual annulus,
\[
 S_-q_-=p-U,\qquad S_+q_+=p.
\]
Both source layers have trace p on BOTH walls. The original total U has zero trace on both walls. Any constant linear combination of these three fields still has equal coefficients of p on the two walls, so cannot have traces (0,p). Spatially varying coefficients bring back the nonzero forcing (4.5). This uses the full original second wall and actual annular U; it does not freely choose source data.

The original-plane-annihilator route was also screened against the fully read R007 MAIN002. Its existing full-E alignment and exact negative cross term are already paid failures, so they are not presented here as new progress. The present different computation is the prescribed boundary-lifting defect and its explicit cut/endpoint budget. The later R008 C spectral/pressure file was only index-searched for overlap; no theorem from that unread full body is imported.

## 6. Result levels, first open arrow, and next executable work

| Object | Actual result of this subround | Level / limitation |
|---|---|---|
| Interior-other-coordinate actual collar | Two-cut full-source identity (3.3)--(3.7), including half-field endpoint | D, author derivation; no exclusion |
| Original plane on the full physical annulus | Nonzero lifting residual (4.4), two-phase matrix (4.6), full kernel retained | D, exact diagnostic; no new N2 contradiction |
| Full-source kernel inserted in lifting test | Exact cancellation (5.3)--(5.4), with boundary mismatch and endpoint paid | D, failed mechanism, not I/S/T |
| Actual Delta!=0 collar and original mu | Historical conditional positive lower bound remains; no class removed | S not achieved |
| M / general N2 | No complete proof or actual class exclusion | T not achieved, UNPROVED |
| X2 | No hidden-fluid identification; this annulus argument is restricted to strict nesting | NOT_COVERED here |
| Original CB2D | Original quantifiers unchanged, no full blueprint | UNPROVED |

Exactly one first open arrow for this author lane is:

> From the complete original fixed-plane two-wall system and the actual same-S collar history, obtain a global incompatibility beyond the automatic full-source identities. In the tested lifting formulation, this would require constructing a well-defined annular V for which the complete right side of (5.1)--(5.2) vanishes; the existing collar and kernel do not supply it.

This is missing evidence, not a claim that such a global mechanism is false or that the original theorem is refuted. In particular the conditional lower bound (1.3) cannot be replaced by a convenient new measure, and neither (3.7) nor (4.4) proves zero original mass.

The next executable calculation, if an actual candidate transport is supplied, is narrowly specified: give its value as a function of the physical annular variable, its prescribed source paths and original integers, then compute the four scalars in (5.1)--(5.2) before any comparison. The simple full-kernel candidate has ALREADY been tested in (5.3)--(5.4) and must not be redispatched as unperformed work. Needed new input is an explicit construction from the original outer zero germ through the SAME S that changes this boundary/cut defect balance; a claim of geometric Jordan closure, local analyticity, or bounded R is insufficient.

For the first attack alone the strongest formula is (3.7); a proposed additional cut deformation must compute both new source-arc integer functions and the interior endpoint value, not only the J period. For the second attack the strongest formula is the strict bound (4.4) and exact budget (5.1). No future long task is launched here.

## 7. Dependency and reproducibility record

The original statement is the unchanged input problem; its SHA256 must equal `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`. Exact file hashes, display ranges, indexed-only sources and binding checks are in READ_LEDGER_001.json. The six input documents were read completely before reasoning. No old complete read from a different context is claimed as this session's full read. Truncated displays were repaired by specific subsequent ranges; manifest parsing and hash scanning are distinguished from proof reading.

Load-bearing full readings: original problem; R002 complete product-source and fixed-cut N2b; R007 B002 and its R1 first report; R008 MAIN001 v2 and exact R1/R2 first reports; R008 MAIN003, including its final reference-conversion section; R001 complete radiation source body. R005 root C adjudication and R008 REPORT/inventory/MAIN005 selected adjudication and final ledger establish only the precisely preserved historical scopes. R007 MAIN002 was read fully to avoid repeating its failed spectral alignment test. The old C proof and all nineteen antecedents were not freshly audited. The R008 full finite-base author chain was not reaudited or used to deduce a new consequence.

The special-function coefficients are the provided exact source convention; (2.2) is proved by its all-index recurrence here. Green, local smooth traces, Cauchy--Schwarz and outgoing uniqueness are used in their displayed domains. No newly retrieved paper theorem is imported, so no unsupported external paper/theorem identifier is used as a black box.

Reproduce in order: verify local hashes; fix the original collar reference in (2.4); orient both cuts; check the full-circle coefficient 1/2 at y in (3.4); convert every source subarc with (3.5); derive (3.7) without deleting U(y); recompute the 1/(8pi) outgoing flux and all four entries in (4.6); perform the piecewise Green sign calculation in §5; finally substitute (3.3) into (5.3). The optional exact arithmetic script checks series coefficients and linear bookkeeping only, not a proof of the original theorem or an independent audit.

Native persistence is incomplete: this subround's memory_init was rejected once by automatic approval review, with the capacity reason recorded in NATIVE_INTERFACE_LIMIT_001.json. It was not retried or bypassed, and the old rejected R008 append was not touched. The theorem-search request was also rejected; no returned theorem exists. No subagent/model/verification service, Goal, Git, service configuration, permission or shared configuration was modified or launched. Files were only newly created beneath results/R009_A/.

Terminal verdict: **CHECKPOINT**.
