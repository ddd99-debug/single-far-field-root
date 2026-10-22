# R007 A001 — Full original sources and local contact continuation

RH_MODE = RETHLAS_ONLY. Role A, history-aware isolated native author.
Problem: `cb2d/CB2D-R001-20261016`. UNIQUENESS_ONLY.
Activation: `01a14f94-82b7-7dd1-b4a7-b0021f40c8bf`.
This is an author mathematical derivation, not an independent audit or a whole-problem verification.

## Strongest candidate and first unproved line

**Contact equivalence, proved below at author level.** At a regular actual mixed collar
\(w=\phi(z)\), arriving at \(P=(b,c)\in\Gamma_-\times G_-^*\), the following three local properties are equivalent:

1. The actual graph \(\phi\) extends holomorphically through \(b\).
2. Both complete actual phase germs, on the arriving sheet, extend holomorphically to a bidisk about \(P\).
3. The physical inner field \(U_-\) has a real analytic Helmholtz continuation to a full physical neighborhood of \(b\).

Each property forces the original inner wall to be real analytic near \(b\), including when its actual normal field vanishes there. The equivalence uses the original reflected phase, the entire actual deck corrections, and the nonzero detector derivative of the regular same-\(S\) collar. It is not a statement about arbitrary determinant roots.

**First unproved line:** the original two-wall system is incompatible with the same-\(S\), positive-original-\(\mu\), fixed-sheet mixed witness, with its full contact defects and end data retained. In the attempted continuation route, the first missing premise is that the outer analytic germ forces one of properties 1–3 on that witness. Even establishing those properties would still require an argument converting local continuation into exclusion of the original angular arrival mass.

The full source comparison below pays the common-domain identity. It does not pay that missing premise. The contact equivalence is a separate, local mechanism calculation. No actual mixed arrival class is claimed excluded merely because its graph can or cannot be continued.

## 1. Frozen hypotheses, notation, dependencies, and scope

Assume the original hypothetical strict nested equal-data pair
\(\overline{D_-}\subset D_+\), with both complete original smooth Jordan walls, the preselected \(k>0,d\in S^1\), and the coefficient-one plane
\[
p(z,w)=e^{\lambda z+\eta w},\qquad
\lambda=\frac{ik}{2}e^{-i\alpha},\quad
\eta=\frac{ik}{2}e^{i\alpha},\quad
\lambda\eta=-\kappa,\quad \kappa=k^2/4.
\]
Let \(G_\pm=\mathbb C\setminus\overline{D_\pm}\). The actual densities are
\(q_\pm=\partial_{\nu_\pm}U_\pm\); they are different unknown functions on different walls. Only \(s_\pm=U_\pm-p\) is outgoing. No resonant kernel is inverted or removed.

Rellich and physical continuation give \(U_-=U_+\) on \(G_+\). The full outer wall is a zero wall of \(U_-\) lying inside its true analytic physical domain. The signed-radius proof in R002 `I/INTERFACE_CHECK.md`, section I, therefore makes \(\Gamma_+\) analytic, even at critical zeros. Its actual \(q_+\) is analytic in an analytic wall parameter, because it is the normal derivative of that same analytic \(U_-\). This says nothing yet about \(\Gamma_-\).

The full original source and log interface is R002 `I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md` and the unchanged `N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md`. The latter's upper endpoint remains its fixed source cut. The unreviewed recovery endpoint erratum is not used.

The normalized component \(S\), its canonical log \(R\), and the disk angular measure \(\mu\) are the original ones. R005 C is inherited only at its audited scope: under this hypothetical pair, \(\mu(\mathrm{Mixed})>0\). The full C proof body and its interface were read; this role has not repeated the independent audit of every historical C dependency. R003's regular mixed-collar theorem and the countable localization in R006 M001 supply a positive-original-\(\mu\) set \(E\) in one regular collar, one actual integer, and one compact other-coordinate set. The graph identities hold on the whole one-sided collar. The measurable set \(E\) need not contain an arc.

All paths and SHA256 bindings are in `READ_LEDGER.json`. Old sources are unchanged. The R006 A001/A002 forcing and volume terms, and B001/B002 topological and endpoint limitations, remain in force.

## 2. Complete source formulas and equality on a genuine common domain

Define the entire functions
\[
J(t)=\sum_{j=0}^{\infty}\frac{(-\kappa t)^j}{(j!)^2},
\]
\[
E_k(t)=\left[\frac i4-\frac{\log(k/2)+\gamma_E}{2\pi}\right]J(t)
-\frac1{2\pi}\sum_{j\ge1}\frac{(-1)^{j+1}H_j(k^2t/4)^j}{(j!)^2}.
\]
Here \(H_j=1+\cdots+1/j\), and \(\gamma_E\) is Euler's constant. On the chosen actual lift,
\[
K_a(z,w)=E_k(t_a)-\frac{J(t_a)}{4\pi}\operatorname{Log}_a(z,w),
\qquad t_a=(z-a)(w-\bar a).
\tag{2.1}
\]
The companion uses \(E_k^c(t)=\overline{E_k(\bar t)}\), \(p^\#=p^{-1}\), and \(\bar q\), with the same source logarithms. In particular
\(K^c=K-iJ/2\). Off the physical slice, \(\#\) is the reflected analytic phase, not pointwise conjugation at the same mixed point.

For each original wall,
\[
U_\pm=p-\int_{\Gamma_\pm}K_aq_\pm(a)\,ds_a,
\qquad
U_\pm^\#=p^{-1}-\int_{\Gamma_\pm}K_a^c\bar q_\pm(a)\,ds_a.
\tag{2.2}
\]
These are holomorphic on the actual logarithmic cover of
\(G_\pm\times G_\pm^*\). The entire monodromy coefficients are
\[
H_\pm(z,w)=-\int_{\Gamma_\pm}J(t_a)q_\pm(a)\,ds_a.
\]
The original far-field formula and the angular expansion of \(J\) give, first on the physical plane and then everywhere by holomorphic uniqueness,
\[
H_-=H_+=\frac1{2\pi}\int_{S^1}
 e^{\frac{ik}{2}(e^{-i\theta}z+e^{i\theta}w)}F(\theta)\,d\theta=:H.
\tag{2.3}
\]
The same equality holds for \(H^\#\). Thus a log increment \(2\pi i m\) changes either original full field by \(-imH/2\), and its companion by \(-imH^\#/2\). This identifies whole-wall monodromy, not the densities or restricted source arcs.

### Common-domain equality

Choose the same \(a_0\in D_-\) and the physical initial logarithm of
\(P_0=(z-a_0)(w-\bar a_0)\). On the connected logarithmic cover of
\(G_+\times G_+^*\), the two expressions in (2.2) agree, for both phases, on the same lift.

**Proof.** They agree on a physical open set by the original equal-data premise. Near a physical point, the complex linear substitution \(z=x+iy,w=x-iy\) turns their difference into a holomorphic function of complexified \(x,y\). Its zero values on an open real disk force all Taylor coefficients to vanish. The identity theorem then gives equality on the connected cover. Formula (2.3) verifies that continuation around any common deck has the same increment. No new choice of integer is made. \(\square\)

On the physical annulus \(A=D_+\setminus\overline{D_-}\),
\[
U_-=S_+q_+-S_-q_-,\qquad S_+q_+=p\quad\hbox{in }D_+.
\tag{2.4}
\]
The last identity is the full physical interior branch of the outer source. Therefore \(p-S_+q_+=0\) there. It cannot be substituted for nonzero \(U_-\). Equation (2.4) is exact but does not exclude the original source from the full annular resonant trace range.

## 3. Actual outer Cauchy germ and the full two-term Green representation

For sufficiently small \(\delta>0\), move the analytic outer wall inward by its analytic unit normal:
\(\Sigma=\{a-\delta\nu_+(a):a\in\Gamma_+\}\).
The tubular-neighborhood theorem and strict separation make \(\Sigma\) an embedded analytic Jordan curve inside \(A\), still enclosing \(\overline{D_-}\). This auxiliary integration contour changes neither obstacle nor data. Let
\[
g=U_-|_\Sigma,\qquad r=\partial_{\nu_\Sigma}U_-|_\Sigma.
\]
Both are the actual analytic Cauchy traces. For physical points outside \(\Sigma\),
\[
U_-(x)=p(x)+\int_\Sigma
\{g(a)\partial_{\nu_a}\Phi_k(x,a)-\Phi_k(x,a)r(a)\}\,ds_a.
\tag{3.1}
\]
Here is a direct proof using only the original source formula. For a fixed physical \(x\) outside \(\Sigma\), both \(U_-\) and \(\Phi_k(x,\cdot)\) solve Helmholtz on the closed shell bounded by \(\Gamma_-\) and \(\Sigma\). Green's second identity on that shell, with inner outward normal \(-\nu_-\), gives
\[
\int_\Sigma\{g\partial_{\nu_a}\Phi_k-\Phi_kr\}\,ds
+\int_{\Gamma_-}\Phi_kq_-\,ds=0.
\]
The inner Dirichlet term is zero on the full original wall. Inserting this equality into the full original \(U_-=p-S_-q_-\) proves (3.1). No spectral inverse, auxiliary illumination, infinity cancellation, or source extension is needed. Neither Green term is discarded.

Complexify (3.1), retaining (2.1) in both its kernel and source normal derivative. On the actual cover of \(G_\Sigma\times G_\Sigma^*\), it equals (2.2) with the inner source. The proof is the same physical-open-set uniqueness argument. Since \(\Gamma_+\) lies strictly outside \(\Sigma\), this common domain contains a full complex neighborhood of the actual outer zero germ. It also contains physical points in the annulus just inside \(\Gamma_+\). Thus the analytic outer Cauchy germ is genuinely identified with the inner full source before any continuation is attempted.

For the second phase use \(g^\#=\bar g\), \(r^\#=\bar r\), and \(K^c\). Its Green representation follows by conjugating the physical identity, then complexifying. It does not assume that \(U^\#-p^{-1}\) is outgoing.

The complete monodromy coefficient of (3.1) is
\[
H_\Sigma=\int_\Sigma\{g\partial_{\nu_a}J(t_a)-rJ(t_a)\}\,ds_a=H.
\tag{3.2}
\]
For a direct check, apply that same shell Green identity to the entire source-variable Helmholtz solution \(J(t_a)\). It gives
\(\int_\Sigma(g\partial_{\nu_a}J-rJ)\,ds=-\int_{\Gamma_-}Jq_-\,ds\).
Thus (3.2) holds for all complex \(z,w\), independently of any proposed source-contact extension. All source terms are present.

### Exact one-characteristic jump of both Green terms

This computation makes the contour-crossing debt explicit. Parametrize \(\Sigma\) counterclockwise by unit speed \(a(s)\), with fixed cut \(a(0)=a(P_\Sigma)\), tangent \(\tau=a'\), and normal \(\nu=-i\tau\). Write \(b=a(t)\), away from that cut. Match the initial log branches as in original N2b. A single-layer integral \(Q_f=\int K_af\,ds\) has
\[
[Q_f]_{e-i}=\frac i2\int_t^{P_\Sigma}J_af\,ds,
\quad
[(Q_f)_z]_{e-i}=-\frac{if(t)}{2\tau(t)}
+\frac i2\int_t^{P_\Sigma}(J_a)_zf\,ds,
\]
\[
[(Q_f)_w]_{e-i}=\frac i2\int_t^{P_\Sigma}(J_a)_wf\,ds.
\]
The source normal derivative satisfies
\(\partial_{\nu_a}K_a=i\tau(K_a)_z-i\bar\tau(K_a)_w\).
Consequently the complete reference Green field
\(\mathcal G=p+D_\Sigma g-S_\Sigma r\) has
\[
[\mathcal G]_{e-i}(b,w)=\frac{g(t)}2
-\frac12\int_t^{P_\Sigma}
\{\tau g(J_a)_z-\bar\tau g(J_a)_w+irJ_a\}\,ds.
\tag{3.3}
\]
The companion has the identical formula with \(g,r\) replaced by their physical conjugate densities. A different actual log label adds \(-imH_\Sigma/2\) to the entire field; it is not an adjustable cancellation parameter. The regular \(E_k\) integrals remain in the reference field on each side of (3.3).

At \(\Sigma=\Gamma_+\), \(g=0,r=q_+\), so (3.3) reduces to the original complete single-source arc jump. For a nonzero Cauchy trace on an auxiliary \(\Sigma\), the local \(g/2\) and both derivative integrals are essential.

**Failure of the first mechanism.** The genuine common domain of (3.1) excludes the inner source base \(b\in\Gamma_-\), since that point lies inside \(\Sigma\). Local analyticity of \(g,r\) allows local continuation across \(\Sigma\) with its complete correction. It gives no domain or bound for that continuation at the later inner-source contact. Equations (2.4) and (3.3) cannot turn a contour move into a theorem extending the field through \(\Gamma_-\).

## 4. A self-contained Goursat formula with all regular terms

The second attack uses the PDE and the two actual phases, rather than another source pairing. The following formulas are mathematical identities for the same field; no physical incident experiment is introduced.

Let \(u_{zw}+\kappa u=0\) on a product of simply connected local domains. Fix \(z_1,c\), and put \(g(z)=u(z,c)\), \(h(w)=u(z_1,w)\), so \(g(z_1)=h(c)\). Then
\[
\begin{split}
\mathcal V[g,h](z,w)={}&h(c)J((z-z_1)(w-c))\\
&+\int_{z_1}^{z}J((z-\zeta)(w-c))g'(\zeta)\,d\zeta\\
&+\int_c^wJ((z-z_1)(w-\eta))h'(\eta)\,d\eta.
\end{split}
\tag{4.1}
\]
The paths are in the indicated analytic data domains, or on a specified continued path with its local neighborhoods. No integration endpoint is silently moved without changing the data.

**Proof.** The series satisfies \(tJ''+J'+\kappa J=0\), \(J(0)=1\). Differentiating each term, including its endpoints, proves the PDE. For the second term the moving-\(z\) endpoint is \(g'(z)\), independent of \(w\), so its additional mixed derivative is zero; the analogous fact holds for the third term. Formula (4.1) restricts to \(g\) at \(w=c\) and to \(h\) at \(z=z_1\). For uniqueness, the difference has zero data on both characteristic axes. Its power-series recurrence
\((m+1)(n+1)a_{m+1,n+1}=-\kappa a_{mn}\)
makes every coefficient zero, and identity continuation finishes. \(\square\)

This is a complete \(J\)-series, not a leading-log approximation. It acts on the complete source field, so its data already include all \(E/J/\operatorname{Log}\) terms.

### Lemma 4.1 — propagation of a horizontal extension

Suppose \(u\) is holomorphic on \(Z_e\times W\), with \(Z_e\) a small one-sided neighborhood of a smooth boundary point \(b\), and \(W\) connected. If \(u\) extends to a bidisk about \((b,c_0)\), then its extension through \(z=b\) propagates along every fixed finite path in \(W\).

**Proof.** Take a small disk \(B\) about \(b\) in the extension and \(z_1\in B\cap Z_e\). The horizontal datum \(g(z)=u(z,c_0)\) is holomorphic on \(B\). The vertical datum \(h(w)=u(z_1,w)\) is available along the chosen path in \(W\). Apply (4.1) on a simply connected neighborhood of an initial path segment, and repeat across finitely many overlapping segments. Equivalently use the continued path in the last integral. The same \(z\)-disk can be retained after one initial shrink; \(J\) is entire and each finite path is compact. Goursat uniqueness matches the original \(u\) wherever both are defined. The assertion is pathwise; it asserts no global properness or uniform control at infinity. \(\square\)

For an actual logarithmic field, paths and lifts are retained. At the endpoint, a different path can change the branch by the actual entire multiple \(-imH/2\). Thus extendibility is unchanged by a deck, while the value and zero equation are not unchanged.

### Lemma 4.2 — an extendible zero graph pays the field extension

Suppose additionally that \(u(z,\phi(z))=0\) on \(Z_e\), that \(\phi\) extends holomorphically to a disk \(B\) about \(b\), and that \(\phi(b)=c\) lies in the interior of \(W\). Then \(u\) extends holomorphically to a bidisk about \((b,c)\).

**Proof.** Shrink \(B\) and a disk \(W_0\Subset W\) so that \(\phi(B)\subset W_0\), with \(c\in W_0\). Choose \(z_1\in B\cap Z_e\). Let \(h(w)=u(z_1,w)\), which is holomorphic on \(W_0\). Initially \(g(z)=u(z,c)\) is only known on \(B\cap Z_e\). Integrate the middle term of (4.1) by parts. The terms \(h(c)J\) cancel exactly, giving
\[
u(z,w)=g(z)+(w-c)\int_{z_1}^{z}J'((z-\zeta)(w-c))g(\zeta)\,d\zeta+\mathcal H(z,w),
\tag{4.2}
\]
where
\[
\mathcal H(z,w)=\int_c^wJ((z-z_1)(w-\eta))h'(\eta)\,d\eta.
\]
This \(\mathcal H\) is holomorphic on the full product \(B\times W_0\). The zero graph requires
\[
g(z)+\int_{z_1}^{z}\mathcal K(z,\zeta)g(\zeta)\,d\zeta
=-\mathcal H(z,\phi(z)),
\quad
\mathcal K(z,\zeta)=(\phi(z)-c)J'((z-\zeta)(\phi(z)-c)).
\tag{4.3}
\]
Both kernel and right side are holomorphic on full disks. This is a genuine local analytic Volterra equation: the vertical datum \(h\) is already fixed and analytic, unlike the original full-source boundary equation with an unknown global reference field.

On a smaller convex disk, the kernel is bounded by \(M\). If \(T\) denotes its integral operator, the straight-segment iterates satisfy
\[
|T^nf(z)|\le \|f\|_\infty\frac{(M|z-z_1|)^n}{n!}.
\]
The ordered integration simplex proves this bound even though the kernel depends on both variables. Therefore \(\sum_{n\ge0}(-T)^n[-\mathcal H(z,\phi(z))]\) converges locally uniformly to a holomorphic solution on the full disk. At \(z_1\), its value is
\(h(c)-h(\phi(z_1))=h(c)\), since the actual graph is zero. It agrees with the original \(g\) near \(z_1\) by the same Volterra uniqueness estimate, then throughout the connected one-sided overlap by the identity theorem. Formula (4.1) now constructs the desired extension. \(\square\)

No lower bound for \(\phi'\) is needed in Lemma 4.2. Regularity of the actual graph will be needed for the converse in the final contact theorem. The full endpoint and reference data in (4.3) are fixed; this argument does not assert an inverse for the different source equation in `MATH_START.md`.

## 5. Matching both phases at the physical source corner

### Lemma 5.1 — two mixed extensions imply a physical extension

Let \(b\in\Gamma_-\), \(c\in G_-^*\). Suppose both actual full phase germs \(U_\ell,U_\ell^\#\) on one arriving lift extend to a bidisk about \((b,c)\). Then \(U_-\) has an analytic Helmholtz extension to a physical neighborhood of \(b\).

**Proof.** By Lemma 4.1, the first extension can be transported in \(w\) from \(c\) to an exterior point \(w_1\) arbitrarily close to \(\bar b\). It supplies the complete horizontal analytic datum through \(z=b\).

Reflect the second extension using the actual relation
\[
U_\ell^\#(z,w)=\overline{U_{\bar\ell}(\bar w,\bar z)}.
\tag{5.1}
\]
It gives an extension of \(U\) through \(w=\bar b\) near \(z=\bar c\). Apply the coordinate-interchanged Lemma 4.1 along a finite path in \(G_-\) to an exterior \(z_1\) near \(b\). This supplies a complete vertical analytic datum through \(w=\bar b\).

Choose \(w_1=\bar z_1\) in the small exterior product where the two data domains meet. Their pathwise lifts may have different integers. On this connected overlap each lift differs from the original physical lift by one fixed integer. Subtract exactly the corresponding entire multiple of \(-iH/2\) from each transported field to obtain the physical branch there. This is permissible for proving extension of the prescribed branch: the multiple is determined by the two actual paths. It is not chosen to force a zero, and it is not thrown away. The corrected data agree on their original overlap and at \((z_1,w_1)\).

Formula (4.1), now with these horizontal and vertical data on full disks about \(b\) and \(\bar b\), gives a holomorphic Helmholtz field on their full product. Goursat uniqueness identifies it with the physical original field on a nonempty open exterior product, and hence on the connected local exterior overlap. Restricting to \(w=\bar z\) gives the required real analytic physical continuation. \(\square\)

The use of both phases is essential to this proof: one mixed extension gives one characteristic arm; reflection of the other gives the transverse arm. Pointwise conjugation at \((b,c)\) would not provide it. Entire deck terms are essential to the overlap matching.

### Lemma 5.2 — a physical extension supplies all finite mixed extensions

If the original physical field has an analytic continuation through \(b\), then both phases extend at every finite \((b,c)\), \(c\in G_-^*\), on each prescribed arriving sheet.

**Proof.** Complexify the physical continuation near \((b,\bar b)\); its conjugate supplies the companion. Begin at an exterior value of \(w\) close to \(\bar b\) and use Lemma 4.1 along a path to \(c\). Match the actual arriving sheet by its uniquely determined entire \(H\) or \(H^\#\) increment. The extension obtained is the extension of that exact germ. \(\square\)

## 6. Contact equivalence for the actual regular collar

### Statement

Under the frozen hypotheses of section 1, fix a good regular same-\(S\) mixed collar and its actual integer \(n\). Properties 1–3 stated at the beginning are equivalent. When they hold, there is a full local bidisk field germ for each phase and a holomorphic graph through the contact, agreeing with the arriving branch on its genuine exterior collar. Its canonical log remains \(L_0+2\pi i n\) locally; it is not a replacement root.

### Proof

Property 1 implies property 2 by applying Lemma 4.2 to each full actual phase on the source-separated collar. Properties 2 and 3 are equivalent by Lemmas 5.1 and 5.2.

For property 2 implying property 1, use the actual global detector from R003:
\[
\mathcal D=VH^\#-V^\#H=U_nH^\#-U_n^\#H,
\qquad \mathcal F=\partial_z^{m-1}\mathcal D.
\]
The equality is exact since both log terms cancel. The continued full phases and the entire \(H,H^\#\) extend \(\mathcal D\), and hence \(\mathcal F\), to the bidisk. At this good arrival \(\mathcal F_w(b,c)\ne0\), and \(\mathcal F(b,c)=0\). The holomorphic implicit-function theorem gives a unique full graph through \((b,c)\). It agrees with the original one-sided graph by uniqueness. The two actual phases vanish on its open exterior part, so both vanish on its full local extension by the one-variable identity theorem. No switch at a crossing or choice of a new integer is involved.

For the assertion about the original inner wall, property 3 supplies a full analytic physical neighborhood of \(b\). The extension is nonzero: otherwise it would vanish on an exterior open set and then everywhere in connected \(G_-\), contradicting the fixed unit incident plane at infinity. Its zero trace contains the original smooth wall arc. The signed-radius argument from R002 I applies to that original arc. At a critical zero the first nonzero real-phase homogeneous Taylor term is a planar harmonic polynomial; its angular roots are simple. Writing a smooth two-sided arc as \(b+t\omega(t)\) with signed \(t\), the analytic implicit-function theorem makes its angle analytic. Thus the wall arc is analytic even at critical field points. \(\square\)

### Explicit continued germ, full jump, and endpoint data

The new field germ can be constructed directly by (4.1), using the extended horizontal datum obtained in (4.3) and the actual vertical datum. The legitimate domain is a sufficiently small full bidisk about \((b,c)\). Its agreement with the actual field is on the original exterior half of that bidisk.

For a source-integral description, take the original positive arclength parameter \(\gamma:[0,P_-]\to\Gamma_-\), with its fixed cut away from \(b=\gamma(t)\). For \(f=q_-\) or \(\bar q_-\), write \(V_{f,0}^{ie}\) for the complete N2b interior-exterior reference field, including its prescribed plane, full regular kernel and all source logarithms. Set
\[
A_f(t;z,w)=\int_t^{P_-}J((z-\gamma(s))(w-\overline{\gamma(s)}))f(s)\,ds,
\quad B_f(z,w)=\int_0^{P_-}J((z-\gamma(s))(w-\overline{\gamma(s)}))f(s)\,ds.
\]
On the source face, the unchanged full original trace is
\[
U_{f,n}^{ee}(b,w)=V_{f,0}^{ie}(b,w)-\frac i2A_f(t;b,w)+\frac{in}2B_f(b,w).
\tag{6.1}
\]
This uses \(H_f=-B_f\). The same actual integer enters both phases. At the actual mixed graph, the complete right side vanishes for each phase.

Under the equivalent continuation properties, the just-proved physical extension and analytic wall make \(\gamma\) and both actual densities analytic in the local arclength parameter. Let \(t(z)\) be the local holomorphic inverse of \(\gamma\). Complexify \(\overline{\gamma(s)}\) as \(\overline{\gamma(\bar s)}\), and similarly the density. The variable-endpoint arc potential is then defined by a short local complex parameter segment followed by the original fixed real arc to \(P_-\). On the genuine interior-\(z\) side, the continued exterior germ is exactly
\[
\widetilde U_{f,n}(z,w)=V_{f,0}^{ie}(z,w)
-\frac i2 A_f(t(z);z,w)+\frac{in}2B_f(z,w).
\tag{6.2}
\]
The reference field is not deleted. Boundary equality is (6.1); continuity and one-variable Morera gluing, uniformly in the other variable, identify (6.2) with the Goursat extension. This is a local continuation after its analytic endpoint data have been paid, not a deformation of the whole smooth original source contour.

For example, before restriction to the graph, its fixed-\(w\) boundary derivative remains
\[
(U_{f,n}^{ee})_z=(V_{f,0}^{ie})_z+\frac{if(t)}{2\tau(t)}
-\frac i2\int_t^{P_-}(J_s)_zf(s)\,ds+\frac{in}2(B_f)_z.
\tag{6.3}
\]
Along \(w=\phi(z)\), \(\partial_z\) is replaced by \(\partial_z+\phi'\partial_w\) in the integral and reference-field terms. The endpoint contribution remains, as do the actual integer and the full-circle term. On changing the fixed source cut, the initial reference log and its complete reference field must change as well; formulas (6.1)–(6.3) are not reused with an unchanged reference field and a new endpoint.

### Exact scope

At a base \(b\) where the original inner wall is not analytic in any neighborhood, the actual regular mixed graph cannot extend holomorphically through \(b\), and the two full phases cannot jointly extend there. This rules out a proposed *analytic bypass of that source contact*. It does not rule out the one-sided mixed arrival itself.

At a physically extendible base, the theorem constructs continuation of the same local two-phase zero branch, with the full defects in (6.2). The original \(S\) and \(\mu\), however, were defined inside \(G_-\times G_-^*\). An extension beyond that source-separated domain does not by itself remove a boundary arrival of that original surface or its positive harmonic mass. No compact filling, finite global degree, disappearance of corners, or control at infinity follows.

The proposed source-contact theorem therefore gives a precise continuation criterion and a precise obstruction. It does not close M or general N2.

## 7. Abstract stress test: smooth regular mixed graphs need not extend

This is solely a counterexample to an abstract local continuation inference. It introduces no obstacle, density, far field, physical scattering experiment, geometry matching, or counterexample to CB2D. The fixed \(\kappa>0\) below can be the original \(k^2/4\); no parameter is fitted to scattering data.

### Target of the test

The false assertion is: a two-phase Helmholtz zero graph, analytic in the interior and smooth with nonzero tangent up to a finite one-characteristic boundary, must extend holomorphically through that boundary. The example even has smooth full field traces and an interior second coordinate. It does **not** satisfy the prescribed-plane/outgoing source system, and its two reflected phases coincide. It therefore leaves open stronger claims that use the actual source and the original phase independence.

### Exact construction

On \(\{\Re z>0\}\times\mathbb C\), set
\[
F(z,w)=\sum_{n\ge1}e^{-\sqrt n}\exp(-nz+\kappa w/n).
\]
Every summand satisfies \(F_{zw}+\kappa F=0\). The series and every finite derivative converge uniformly for \(\Re z\ge0\) and bounded \(w\), because
\(\sum n^m e^{-\sqrt n}<\infty\) for each fixed \(m\). Thus it is holomorphic in the interior and smooth up to the straight characteristic boundary. Define on the product of right half-planes
\[
T(z,w)=F(z,w)+F(w,z),\qquad
H_N(z,w)=e^{-Nz+\kappa w/N}+e^{-Nw+\kappa z/N}.
\]
These solve the same PDE and satisfy \(T^\#=T\), \(H_N^\#=H_N\), for the reflected operation \(f^\#(z,w)=\overline{f(\bar w,\bar z)}\).

Fix any positive real \(c\), and write \(t_0=T(0,c)>0\). Put
\[
u_N=T-\frac{t_0}{H_N(0,c)}H_N.
\tag{7.1}
\]
Then \(u_N(0,c)=0\). As \(N\to\infty\),
\[
\frac{(H_N)_z(0,c)}{H_N(0,c)}=-N+o(1),\qquad
\frac{(H_N)_w(0,c)}{H_N(0,c)}\to0,
\]
and the latter ratio is strictly positive for all sufficiently large \(N\): its numerator is
\((\kappa/N)e^{\kappa c/N}-Ne^{-Nc}\).
It follows that \((u_N)_z(0,c)\ne0\) for large \(N\). Also \((u_N)_w(0,c)\ne0\) for large \(N\): if \(T_w(0,c)\ne0\), use convergence of the ratio to zero; if \(T_w(0,c)=0\), use its strict positivity. Fix such one integer \(N\).

The smooth implicit-function theorem, followed on the interior by the holomorphic implicit-function theorem, supplies a one-sided graph \(w=\phi(z)\), smooth up to \(z=0\), with
\(\phi(0)=c\), \(\phi'(0)\ne0\), and values near \(c\) strictly in the other half-plane. Both reflected phases vanish on it because \(u_N^\#=u_N\). Every interior point is a holomorphic graph germ.

### Nonextendibility is exact

The function \(F(c,z)\) and \(H_N(z,c)\) are entire in \(z\). In contrast,
\[
|\partial_z^mF(0,c)|
=\sum_{n\ge1}n^m e^{-\sqrt n}e^{\kappa c/n}
\ge (4m^2)^m e^{-2m},\qquad m\ge1,
\tag{7.2}
\]
by taking the single term \(n=4m^2\). No analytic germ at zero can have these derivatives: a holomorphic extension on a disk of radius \(r>0\) would give \(|F^{(m)}(0,c)|\le C m!r^{-m}\), while \(m!\le m^m\) makes (7.2) exceed that bound for large \(m\). Subtracting the entire terms cannot remove this failure. Hence \(u_N(z,c)\) has no analytic extension through zero. Lemma 4.2 then shows that its smooth regular zero graph \(\phi\) has no holomorphic extension through zero either.

This refutes the stated local inference. It explains why the additional extendibility premise in the actual contact theorem cannot be replaced by the already-paid smooth regular collar. It does not refute the actual two-wall source claim; the prescribed unit plane, radiation condition, original full zero walls, and actual source identities are absent from this abstract test.

## 8. What the new calculation changes, and what it leaves open

The first attack establishes equality of the actual two original source representations and the complete two-term analytic outer Green representation on their genuine common domains. It stops at a source-contact continuation premise. This is an exact representation result, not an additional source exclusion.

The second attack uses genuinely different input: the constant-coefficient two-characteristic PDE, analytic Volterra reconstruction from an extendible zero graph, the reflected second phase, and the entire actual deck corrections. It produces the contact equivalence in section 6 and the explicit source-complete germ (6.2). It shows that a claimed analytic bypass over a nonanalytic inner base would force an impossible analytic inner wall. The abstract example shows why the existing smooth collar does not supply that bypass.

A targeted comparison with the complete R004 M003, R005 M009, and R005 C012 proof bodies distinguishes this from the earlier reflection formulas. Those formulas retain the curvature-dependent reflection remainder, correctly, and require continuation of the graph, its inverse branch, and its Cauchy derivative \(B=U_z|_S\) before use at an inner contact. **At the finite mixed contact considered here, holomorphic continuation of the actual graph alone pays local continuation of the complete field and hence of \(B\), for each phase.** Lemma 4.2 uses the existing vertical datum inside \(G_-^*\) to prove this; it does not assume a continued \(B\). The local inverse follows from the existing nonzero \(\phi'\). This removes an independent local Cauchy-data continuation debt once the graph premise is paid. It leaves the graph premise and every global path/end obligation intact. No curvature reflection remainder is set to zero.

This gives the following concrete route decision for main. A proposed outer-Cauchy continuation argument must exhibit an analytic continuation of the actual graph or of both full fields at the inner contact. It must pay the physical continuation consequence; merely citing outer-wall analyticity or changing the Green contour is insufficient. If that premise is paid on an analytic source portion, the local same-branch continuation is available through (4.1)/(6.2), but a further global argument must still control the actual extended component and its end contributions. If the premise is not paid, the remaining route is direct incompatibility of the full one-sided system with the original source, not a presumed analytic extension.

No source arc is inferred from positive mass of \(E\); graph identities on the full collar come from the existing collar theorem. No conditional angular measure is substituted for \(\mu\). No assertion removes corner/mixed coexistence, an unbounded coordinate, an unbounded sheet history, a primitive endpoint value, or hidden fluid in the original nonnested problem. The strict nested result would not close X2.

## 9. Reproduction, evidence boundary, and final state

1. Run `maintain_read_ledger.ps1` from this workspace to recompute the read-source hashes against `input/REFERENCE_CATALOG.json`.
2. Reconstruct common-domain equality from the physical open set before applying any complex identity theorem; retain the common initial lift and the exact entire deck increments.
3. Derive (3.3) from the original fixed-end N2b jumps and \(\partial_{\nu_a}=i\tau\partial_z-i\bar\tau\partial_w\); do not drop the double-layer endpoint.
4. Check \(tJ''+J'+\kappa J=0\), both characteristic traces of (4.1), the integration by parts in (4.2), and the simplex bound for (4.3).
5. In Lemma 5.1 reflect the second phase, transport each arm on an actual finite path, record its integer relative to the physical branch, and only then fill the physical bidisk.
6. Use the actual regular detector to recover the same zero graph. Apply the signed-radius nodal proof only after the physical extension has been obtained.
7. Independently check the derivative lower bound (7.2) and the two nonzero derivative conditions in the abstract example. No floating-point calculation is involved.

Targeted native theorem retrieval returned no applicable theorem for the contact equivalence. A web search found classical reflection/Goursat literature, but no theorem or proof from those search results is used here. The needed formulas and arguments are proved above. No paper download, external theorem import, auxiliary model, subagent, service, Goal operation, Git operation, or shared configuration change was made. The whole-problem verifier is not called: this is a local role derivation, and the original theorem is incomplete.

The source/hash check is reproducibility evidence, not proof verification. The contact equivalence and the two-term jump calculation require fresh nonauthor review before any root promotion. R005 C retains its existing AUDIT_FINDING_ONLY scope. M, general N2, X2 and CB2D remain open.

**Terminal verdict: CHECKPOINT.**
