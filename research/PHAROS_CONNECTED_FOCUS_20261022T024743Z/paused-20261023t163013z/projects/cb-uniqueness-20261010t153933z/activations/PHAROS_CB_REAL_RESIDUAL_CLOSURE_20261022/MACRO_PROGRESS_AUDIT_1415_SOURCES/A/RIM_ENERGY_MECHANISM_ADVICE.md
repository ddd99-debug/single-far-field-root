**Rim energy and trace mechanism — ADVICE_ONLY, sub79, 2026-10-23**

The useful local route is a uniform \(W^{1,q}\) estimate for some \(q>2\), on the **whole fluid junction** in comoving, radius-scaled coordinates. It would give
\[
 \|\nabla v_h\|_{L^2(N_\rho(\mathscr R))}\le C\rho^\sigma,
 \qquad \sigma=1-2/q>0,
\]
without a uniform curvature bound. The sharp limiting edge suggests \(2/3\), but the sources read do **not** establish that exponent uniformly for this changing rounding or its parameter derivatives. There is also a substantive trace-interface problem: the physical housing cut develops a tangential fringe on its tube side. Use straight-collar cuts for the two-sided energy trace space; use the complete physical cap as an observation of the full field. Neither local ingredient alone pays N60's complete normalized derivative forcing.

This continues the report received under 71a13ae320149057. N59's scalar cancellation and moving-cut term are retained, at AUTHOR07247d312d6022ab scope. Its nontrivial correlated lift holds the rows fixed in \(a\); it is distinct from the literal outer-only segment, on which the inner field and roots have zero \(a\)-derivative.

**Actual local geometry and the possible exponent.** At either mouth put \(z=kx=y+rRX\), \(r=\ell h(1+h\beta)\), \(\rho=h^2/(100r)\). The two active functions are the wall function and the exact circular distance function:
\[
 m_\rho\!\left(F_{\rm wall}(y+rRX;p)/r,\,
                  (|X_\perp|^2-1)/2\right)=0.
\]
Retain the actual positive slope \(c(p)=|\nabla F_{\rm wall}(y;p)|\); rescaling an arbitrary defining function changes the rounded pattern. The wall expansion is \(c(p)X_3+O(r|X|^2)\), with the sign oriented into material. Locally material is the intersection of the positive wall and positive tube-side regions; fluid is their union of complements. Thus the limiting meridian **fluid** angle is \(3\pi/2\), at both inlet and outlet, up to reflection. These are two Dirichlet faces of one fluid, not a mixed boundary condition or a material-contrast transmission problem.

For the ideal edge the angular pencil has \(\alpha_j=j\pi/(3\pi/2)=2j/3\). Writing \(\delta\) for distance to the rim, a nonzero leading term \(\delta^{2/3}\Phi\) has gradient of size \(\delta^{-1/3}\), so its energy **norm** in a rim layer is of order \(\rho^{2/3}\) (squared energy \(\rho^{4/3}\)). This is an allowed singularity, not a claim that its coefficient is nonzero in every physical column. The fixed circular-edge calculation, including nonaxisymmetric data, is supported by Yosibash–Shannon–Dauge–Costabel, equations (8), (15), Remark 2 and §2.2, [author PDF, HAL v2, 8 October 2010](https://dauge.pages.math.cnrs.fr/publis/YoSaCoDa10.pdf). That paper supplies no changing-rounding or differentiated-receiver estimate. Curvature shadows and possible logarithmic terms are reasons to seek a strict subcritical power before claiming the endpoint \(2/3\). Uniform \(H^2\) or endpoint \(W^{1,6}\) bounds should not be presumed.

The monotone smoothed minimum has gradient a convex combination of the two active gradients. Their angle and magnitude margins give a direction with uniformly positive derivative. On a fixed small scaled rim chart this yields a Lipschitz graph with uniform slope and chart radius, despite second derivatives of size \(1/\rho\). This applies to the **full** junction. Constants depend on the actual defining-function slopes, angle margin, fixed mollifier, finite wall/route jets and patch radius. They include the selected ordinary profile's jets and can depend on the frozen design \(n\); no uniformity as \(n\to\infty\) is obtained. Any dependence of those input jets on the originally selected \(h_*\) remains in the final certificate.

**An exact primary result that fits this local route.** Haller-Dintelmann–Jonsson–Knees–Rehberg, [arXiv:1310.3679v1](https://arxiv.org/abs/1310.3679v1), Theorem 5.6 and Remark 5.7(iv), give a common near-\(2\) \(W^{-1,q}\to W^{1,q}\) inverse for \(-\operatorname{div}(A\nabla)+1\) on a fixed domain, for uniformly bounded, uniformly elliptic coefficients. Its assumptions include a codimension-one Ahlfors-regular Dirichlet part and a common Sobolev extension operator. A fixed fully Dirichlet half-cube satisfies them. Theorem 6.3's proof gives the uniform argument for symmetric coefficient families. This fits a localized Lipschitz pullback of the **entire** rounded junction; it does not assert an outgoing Helmholtz inverse.

Concretely, localize the scaled field with a cutoff vanishing at the artificial patch boundary, and pull it to that fixed half-cube. The principal coefficient is real symmetric with common ellipticity bounds determined by the graph Lipschitz constant. Move the scaled Helmholtz term \(r^2v_h\) to the right. Cutoff commutators are controlled by the local \(H^1\) norm; in three dimensions their zeroth-order \(L^2\) terms define \(W^{-1,q}\) data for \(q>2\) sufficiently close to \(2\). Preserve the actual inlet moment-density forcing. This gives the worker a precise local target
\[
 \|\nabla v_h\|_{L^q(U')}
 \le C_q\bigl(\|v_h\|_{H^1(U)}
               +\|F_h\|_{L^q(U)}+\|g_h\|_{L^2(U)}\bigr),
 \quad -\operatorname{div}(A_h\nabla v_h)=\operatorname{div}F_h+g_h.
 \tag{L}
\]
The layer has volume \(O(\rho^2)\) around a rim of bounded scaled length; Hölder gives the power displayed at the start. \(C_q\) depends on the fixed patch/extension/cutoff constants, ellipticity bounds and the chosen \(q\), not on the curvature \(1/\rho\). The paper gives no numerical universal \(q\). Its uniform inverse proof uses common coefficient and coercivity bounds and fixed reference interpolation constants; these must be recorded, rather than replacing them by an unspecified “smooth-domain constant.”

Accepted428 P5 supplies normalized local base energy at \(u=0\) on its supplied path: inlet normalization \(r\), outlet normalization \(r e^{-S}\), \(S=\kappa_r\ell\), including the complete transverse field. Its inlet scaled moment forcing also has a bound. Thus the base-field use has concrete inputs to exploit. It does **not** supply normalized energy for the new \(a\)-derivative. An arbitrary forcing bounded only in \(H^{-1}\) does not meet (L)'s stronger data condition. No division by a possibly zero spherical-mode coefficient is appropriate.

**What the parameter chart must prove.** Remove endpoint translation, rotation and radius scaling first. Here
\[
 \rho_a/\rho=-r_a/r=O_{\rm data}(1),
\]
with bounded analogous mixed logarithmic jets. The sharp normalized cell is parameter independent; the varying wall curvature is \(O(r)\), and changing the defining-function slope changes the microscopic rounding pattern. The proposed improved chart estimate is
\[
 |A_a|+|A_t|+|A_{at}|
 \le C_{\rm data}\bigl(h+\mathbf1_{N_{C\rho}(\mathscr R)}\bigr)
 \tag{G}
\]
in bounded scaled junction patches, after the scalar and normalization terms have been separated. Align the actual unrounded rim, or enlarge the layer to \(C(\rho+r)\); for this fixed design these thicknesses are comparable. The two cutoffs of N52 §1 are relevant: localization must hold off the zero level as well as on the wall. Generic N59 finite jet bounds do not prove (G). Verify it from the literal mollifier and transported defining functions, through the required parameter order. In particular, this is **not** an \(O(h)\) assertion on the whole macroscopic housing or receiver.

If (G) and (L) hold for a solution \(v\), with their right-hand sides uniformly bounded, then the rim part of the variational derivative has the useful applied estimate
\[
 \left|\int A_a\nabla v\cdot\nabla\bar\phi\right|
 \le C(h+\rho^\sigma)\|\phi\|_{H^1}.
 \tag{D}
\]
Small support alone would not imply a small operator norm on arbitrary energy fields. Writing \(\mathcal L_h\) for the full pulled operator, the mixed equation has the distinct terms
\[
 f_{at}-(\mathcal L_h)_{at}v-(\mathcal L_h)_a v_t-(\mathcal L_h)_t v_a.
\]
Consequently one needs the relevant normalized bounds for the lower derivatives \(v_a,v_t\), or another explicit bound on those two products. The first-\(a\) estimate uniformly in \(t\) does not automatically pay the mixed one.

**Trace identification: use a collar cut, not an unproved cap isomorphism.** Two issues arise from the actual rounding.

* Restricting the rounded cap trace to the sharp unit disk and zero-extending it can introduce a nonzero edge jump. Such a trace need not belong to accepted428's \(\mathcal E\), whose half-order zero-extension norm detects that jump.
* Mapping the entire enlarged cap to a disk does not alone solve the two-sided lifting problem. Because the mollified minimum agrees smoothly with the original housing outside its active band, the rounded wall meets the housing cut tangentially. In the added fringe the tube-side fluid is a thin region \(0<z<b_\rho(s)\), with \(b_\rho\) vanishing at the outer fringe edge. Zero physical-wall trace imposes the necessary energy cost
\[
 \int_{\rm fringe}\frac{|j(s)|^2}{b_\rho(s)}\,ds
       \le C\int_{\rm thin\ region}|\partial_z v|^2,
 \tag{T}
\]
with the local surface metric included. The thickness vanishes faster than the distance to that edge for a smooth tangential join. This is a stronger requirement than ordinary disk half-order trace control. Thus a uniform two-sided right inverse from the usual disk \(\mathcal E\) at this housing cut cannot simply be assumed.

This diagnosis concerns the proposed interface space; the full fluid domain remains uniformly Lipschitz. A safer identification is on N59's cuts \(q=Mh\) and \(q=1-Mh\) inside the exact straight collars. In mouth units their distance is
\[
 X_{\rm cut}=M/(1+h\beta),\qquad
 \partial_a X_{\rm cut}=-Mh\beta_a/(1+h\beta)^2=O(h).
\]
A fixed-width straight strip exists on both sides of each cut. Full disk spectral extensions and their reflected counterparts provide the appropriate \(\mathcal E\) trace/lifting mechanism there, without truncating modes. This geometry avoids the tangential fringe. It does **not** remove the physical area, conormal, frame, field-normalization or length-scalar derivatives from N59 P9.4.

Keep the cap observable by zero-extending the zero-wall field through material and taking its ambient trace on the smooth housing surface. This is a uniformly bounded **forward** trace route. For parameter differentiation, use an exact finite-\(h\) material chart carrying both wall and cap, prove its improved first/mixed jets, and trace the material derivative; include the surface Jacobian. One need not claim a cap-space isomorphism or differentiate an arbitrary \(H^1\) trace under displacement. Comparison with the sharp limit must identify these transported solution traces, including the fringe. Base compact trace convergence from accepted428 does not identify their derivatives.

**The remaining physical obligations are separate.**

| Input or obligation | Actual scope now |
|---|---|
| Normal-ended circular routes, fixed mollifier, separated mouths/control supports | Explicit in accepted428's supplied inputs and N59's declared construction; N59's new lift remains AUTHOR and conditional on its input checks. |
| Base normalized local energy and full-cell \(C^0\) identification | Accepted428 P3–P5 on that supplied path; useful starting occupancy, not a derivative theorem on an independent rectangle. |
| Uniform local Lipschitz chart and the near-\(2\) regularity mechanism | Directly compatible with the literal geometry; the displayed application and constants are advice to prove within N60. |
| Improved parameter jets (G), normalized first/mixed data and material-trace identification | Still to be established for the declared lift. |
| Matched cut flux, all-mouth forced receiver, large-distance matching, root jets | Not paid by the local rim power. |

At the outlet, the dimensionless gradient-energy normalization is \(r^{3/2}e^{-S}\) (physical gradient norm has the additional factor \(k^{-1/2}\)), while physical cap mass restores \(r^3e^{-S}/k^2\). These are different scales. Retain the full receiver's zero-cut particular solve and accepted428 P3.5's forcing-dual penalty, with \(M_{\rm rec,0}\) and its continuity/coercivity constants. Prove the differentiated forcing bound in the **normalized** dual norm, together with both transported cut pairings. Local regularity neither makes that forcing homogeneous nor estimates its remote part. After subtracting the prescribed limiting incoming amplitude and its derivative, (D) can pay a local contribution \(C_R(h+\rho^\sigma)\); cut/receiver mismatch and far matching remain separate terms. Do not rename their sum a proved modulus.

Finally keep fixed-control geometric derivatives separate from composition with the same six roots. For \(Q=\Re Z-\vartheta^2A\), \(J=Q_u\), retain N59 S7's \(u_a,u_{at}\) equations and the terms
\[
 D_u\widehat H_h\,u_a,\quad D_u\widehat H_h\,u_{at},\quad
 D_u^2\widehat H_h[u_a,u_t],\quad
 D_{au}\widehat H_h\,u_t+D_{tu}\widehat H_h\,u_a .
\]
The known \(D_u\widehat H_h=O(h^{-2})\) and \(u=O(h^3)\) do not bound these derivatives. The background defect, complete load/Gram coefficients and housing-kernel derivatives also remain in \(\Xi_h\). Only their assembled price at the already frozen \(h\), and actual row-target tracking, can establish
\[
 |a_*|\sup\|\Xi_h\|_{Y_+}\le(\bar q-q)e.
\]
This probe provides a plausible local mechanism and a correction to the naive cap-trace formulation; it establishes neither that inequality nor its failure.

The recent Costabel–Dauge [pseudo-corner paper, v2](https://arxiv.org/html/2507.22178v2) was screened at its introduction and regular-cone definitions. Its self-similar conical-point framework is not this curved edge with a parameter-changing rounding; no estimate was imported from it. No primary source read supplies the complete present physical theorem.

The [complete reading/source ledger](RIM_ENERGY_MECHANISM_READ_LEDGER.md) and [SHA-256 manifest](rim_energy_mechanism_sources/SOURCES.sha256) distinguish fresh reading, reused history, metadata-only inspection and unreviewed material. No advice here becomes a fact.
