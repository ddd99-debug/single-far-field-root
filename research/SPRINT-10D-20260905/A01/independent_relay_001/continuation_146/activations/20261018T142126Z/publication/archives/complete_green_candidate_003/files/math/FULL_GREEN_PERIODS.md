# Complete Green periods, coordinate seams and actual root seams

AUTHOR_RESEARCH. This file is outside both frozen reviews001/002. No new crossing or correction estimate is asserted. All source data below are the actual full field and normal trace on the paid analytic level-source collar of SOURCE_CYCLE.md. Neither a surrogate loading nor a new illumination is introduced.

## 1. Orientation and the exact local regularization

To compare with coordinator input005 use eta=-omega, where omega is the complete Green form (C4) of SOURCE_CYCLE.md. Thus the physical exterior representation is e_sigma=p_sigma-integral eta_sigma. On the analytic source M_epsilon choose the holomorphic normal nu=grad P/sqrt(chi), fixed positive on the real level. At a noncritical zero of q=(Y-v)^2, choose holomorphic source coordinates (q,t), depending holomorphically on Y on a sufficiently small actual target/source patch. Write

\[
 dS=J(Y,q,t)dq\wedge dt,\quad c=(v-Y)\cdot\nu,
 \quad a_\sigma=J e_\sigma c,\quad b_\sigma=J\partial_\nu e_\sigma.
\]

All these functions are holomorphic on the PAID patch. On the actual square-root cover w^2=q,

\[
 \eta_\sigma=\frac{e^{\sigma i\kappa w}}{2\pi}
 \left[b_\sigma-a_\sigma\frac{\sigma i\kappa w-1}{w^2}\right]
 dw\wedge dt.                                                   \tag{G1}
\]

Here a_sigma and b_sigma are evaluated at (Y,w^2,t); in particular they are even functions of w. Formula (G1) follows from partial_nu q=2c, dq=2w dw and the two original Green terms. Since exp(sigma i kappa w)(sigma i kappa w-1)=-1+O(w^2), the simple-pole coefficient is exactly zero. The leading term is a_sigma(Y,0,t)dw wedge dt/(2 pi w^2).

There is a stronger EXACT local decomposition, including its seam primitive:

\[
 \beta_\sigma=-\frac{a_\sigma(Y,w^2,t)e^{\sigma i\kappa w}}{2\pi w}\,dt,
 \qquad
 H_\sigma=\frac{e^{\sigma i\kappa w}}{2\pi}
       (2\partial_q a_\sigma+b_\sigma)\,dw\wedge dt,
 \qquad \eta_\sigma=d_v\beta_\sigma+H_\sigma.           \tag{G2}
\]

H_sigma is holomorphic through w=0. Direct differentiation of beta gives the pole term in (G1) and -2 partial_q a_sigma; adding H restores exactly the full normal-trace term. This verifies input005 with its stated orientation. The pole has not been deleted from an open chain: every integral of beta over its boundary remains.

There is no automatic pointwise cancellation 2 partial_q a_sigma+b_sigma=0. The Helmholtz equation is second order and does not impose such a first-jet relation on an arbitrary noncharacteristic analytic source. In the present task these are fixed ACTUAL functions, not free data to be chosen to force cancellation. Their values and all bounded-patch norms are available from the original source formula, but no vanishing identity for this combination has been obtained.

## 2. Coordinate-overlap seams are explicitly regular; root seams are different

On an overlap with the SAME root label, keep the globally specified q and write t_j=f(q,t_i), f_t!=0. The volume coefficient transforms as J_j=J_i/f_t. Since the field and normal are the same, a_j=a_i/f_t. Consequently

\[
 \beta_i-\beta_j
  =\frac{e^{\sigma i\kappa w}}{\pi}\,
     a_i\frac{f_q}{f_t}\,dw.                         \tag{G3}
\]

This difference is holomorphic even at the divisor. Thus the apparent 1/w coordinate seam cancels exactly. The transition ratio f_q/f_t and all coefficients are paid on smaller compact overlaps; Cauchy estimates give finite bounds. Also H_i-H_j=-d(beta_i-beta_j), so the complete coordinate cocycle is retained. This computes the actual overlap term rather than just naming it.

For a finite subdivided lifted chain C=sum C_i, the complete formula is

\[
 \int_C\eta_\sigma=\sum_i\int_{C_i}H_i
   +\sum_{E_{ij}}\int_{E_{ij}}(\beta_i-\beta_j)
   +\sum_{E_{out}}\int_{E_{out}}\beta_i.              \tag{G4}
\]

The last sum consists of unpaired physical, collar-boundary or root-cut edges and cannot be discarded. For a fully supplied compact chain on fixed paid charts, every term in (G4) is actual and bounded; that fact does not supply such a chain across the thin-collar obstruction.

In contrast, a switch of root label is the deck transformation tau(w,t)=(-w,t). Its primitive difference is

\[
 \beta_\sigma-\tau^*\beta_\sigma
       =-\frac{a_\sigma\cos(\kappa w)}{\pi w}\,dt,\qquad
 H_\sigma-\tau^*H_\sigma
       =\frac{\cos(\kappa w)}{\pi}
          (2\partial_q a_\sigma+b_\sigma)\,dw\wedge dt.       \tag{G5}
\]

The kernel part of this root seam is independent of sigma; the actual data a_sigma,b_sigma are not. Coordinate change (G3) must not be used to erase the root seam (G5). A tiny closed meridian has zero simple residue, but an open root-cut edge has the explicit nonzero candidate primitive in (G5) and its accompanying H integral. No nonzero value of their completed physical sum follows just from an intersection number.

## 3. What the thin-collar obstruction still demands after regularization

At Y_* the original projected source class has odd local intersection +1 or -1 with each separated divisor piece described in SOURCE_CYCLE.md. Even allowing a closed cycle in the branched cover does not supply a confined lift of that projected class: the pullback of the divisor is twice its ramification divisor, so a projected closed lifted cycle has even intersection with each such piece. Equivalently, in a local normal coordinate q=w^2 the winding degree of q on a small transverse disk of a closed lift is twice that of w. The odd original local degree cannot be preserved by a closed lift confined to this collar. This is a statement about source classes, not physical period values.

The regularization (G2) does not change that projection or its intersection degrees. To proceed using cut/relative chains, one must supply their root-cut and collar-boundary edges and the chains that pair those edges. Within a supplied paid overlap the coordinate seam is already controlled by (G3). The first unpaid piece is therefore the completed chain pairing the remaining edges forced by the separated divisor components, together with

\[
 \sum_{E_{root}}\int_{E_{root}}
       -\frac{a_\sigma\cos(\kappa w)}{\pi w}\,dt
 \quad\hbox{and its matching }H\hbox{ and outer-edge integrals}.       \tag{G6}
\]

If such a chain leaves the paid collar, it requires the ACTUAL continued e_sigma and its normal trace on those additional source patches, with their original labels. Those data are not supplied by noncriticality or the zero simple residue. If it stays inside, its projection and all compensating source classes must be explicitly accounted for; one cannot silently replace the original class by an available even class.

The old endpoint full field is the calibration: the physical continuation there is regular and zero on Q despite the closed-cycle obstruction. Consequently neither an individual term in (G6) nor the topological obstruction is being called a field singularity. Coordinator input006 is used only as its stated diagnostic against the global implication from noncriticality and local regularization; no separate monopole theorem or original-p counterexample is claimed here.

## 4. A part of the actual period that CAN be fixed using the complete zero D wall

Split the ORIGINAL kernel, with its actual root, as

\[
 \Phi_\sigma=\mathcal C+\sigma i\mathcal J,
 \quad \mathcal C(q)=\frac{\cos(\kappa\sqrt q)}{4\pi\sqrt q},
 \quad \mathcal J(q)=\frac{\sin(\kappa\sqrt q)}{4\pi\sqrt q}.       \tag{G7}
\]

The J kernel is an entire function of q (and of Y-v); the C kernel changes sign under a root switch. Let eta_C and eta_J be the corresponding COMPLETE two-trace Green forms with the eta orientation. Apply real Green's identity on the actual full fluid annulus between Gamma_D and Gamma_epsilon, to e_sigma and the entire Helmholtz function J((Y-v)^2). There is no kernel singularity anywhere in this real annulus, for ANY complex Y. The true zero D trace gives the exact entire identity

\[
 \int_{\Gamma_\epsilon}\eta_{\mathcal J}[e_\sigma](Y)
   =\int_{\Gamma_D}\mathcal J((Y-v)^2)q_D^\sigma(v)\,dS(v).     \tag{G8}
\]

This keeps both traces on the artificial surface and the full annulus, including hidden fluid. No interior eigenmode has been discarded. Equation (G8) uses the actual zero D wall; it is an independently specified entire source period, not an R defined from a desired zero at a remote target. It is still a Green identity, not a new exclusion.

On an independently supplied balanced far target with Y_L.Y_L=L^2 and |Y_L|<=M L, the principal roots satisfy sqrt((Y_L-v)^2)=L-Y_L.v/L+O(L^{-1}) uniformly on the fixed real source wall. Their imaginary parts are uniformly bounded and their moduli are at least L/2 for large L. Hence the entire period on the right of (G8) has an actual bound C_sigma,J/L. The constant uses the original compact source norm and kappa,M; no unknown arriving correction is hidden in it.

For the original closed source cycle, the entire J contribution is thus fixed and its far scale is paid. Root-seam differences (G5) lie in the C part. Extending this statement to an arbitrary unconstructed escape chain would additionally require that chain's source labels and its full field data; (G8) does not assign a class or estimate to all R by definition. The unresolved nonlocal term is precisely the completed C-type root/escape period, together with any source pieces outside the paid data domain.

## 5. Mandatory comparison with the actual nonzero C_E correction

Under a root flip, Phi_sigma(w)-Phi_sigma(-w)=2 C(q). Thus a root allocation on a cap E changes its full Green period by twice the C-kernel two-trace period. On the TRUE D wall the field-value term is zero but the normal term is not: with the eta convention the cap contribution is

\[
 2\int_E\mathcal C((Y-v)^2)q_D^\sigma(v)\,dS(v)
       =C_Eq_D^\sigma(Y),                              \tag{G9}
\]

where C_E=S_{+,E}+S_{-,E} is exactly the operator of C145 review003. Its actual completed local return has R_contact^sigma=-C_Eq_D^sigma!=0. Formula (G9) shows concretely why eliminating a simple residue or a field-value pole cannot delete the remaining normal-trace period. For the artificial analytic source, both the primitive and the normal-trace terms must instead be kept as in (G4)-(G6).

No nonzero value of an arbitrary escape period is inferred from (G9), and the old local return is not a new far constraint. It is the required calibration of this computation. No independent budget for the actual nonlocal common correction has yet been obtained.

## 6. Complete fluid-shell transfer: the artificial-wall edge term survives

This section tests inputs007/008 on the actual data. It is NOT a new version of C145019/020, whose complete author text020 was reread for comparison. The additional calculation here is the nonzero-value artificial wall: its ordinary two-trace integral has an extra outer-edge contact term. Omitting that term would invalidate the proposed transfer even before addressing continuation.

Put Omega_epsilon=int(Gamma_epsilon) minus closure(D). Write Y=X+iI, I!=0, q=x+iy, and use the principal C kernel f(q)=C(q). Define the locally integrable one-variable distribution

\[
 W(x)={\bf1}_{x<0}\frac{\cosh(\kappa\sqrt{-x})}{4\pi\sqrt{-x}}.
\]

Here W' denotes its distributional derivative, including its endpoint; it is not an ordinary nonintegrable function with the endpoint discarded. The jump of f from Im q<0 to Im q>0 is -2i W. Consequently

\[
 \partial_{\bar q}f=W(x)\delta(y),\qquad
 \partial_q f=g-W(x)\delta(y),                         \tag{G10}
\]

where g is the ordinary off-cut holomorphic derivative, viewed as a locally integrable function of the two real q variables. Its size is O(|q|^{-3/2}). There is no extra point mass at q=0: the boundary integral of f on a small circle is O(sqrt(radius)). For a real source normal nu,

\[
 \partial_{\nu,v} f(q(Y,v))
   =q_\nu g+(\bar q_\nu-q_\nu)W(x)\delta(y),\qquad
 \bar q_\nu-q_\nu=4i I\cdot\nu.                      \tag{G11}
\]

These are full-complex-target distributions. They are well defined without any source-transversality assumption: q as a map of Y is a submersion when I!=0. Pair first with a compactly supported smooth target test; the resulting function of v is smooth, so ordinary real Green's identity applies. Equivalently convolve f in the q plane with a smooth approximate identity, apply the identity first, and take the complete weak limit. No singular source pullback at a critical wall point is being asserted.

Let A_epsilon,ord be the artificial-wall eta integral formed with the ordinary derivative q_nu g, and let S_D,C be the true-D single layer with the same principal kernel. Define the outer-edge term and full interior term by this full-target regularization:

\[
 B_{\epsilon,\sigma}
 =4i\int_{\Gamma_\epsilon} e_\sigma(v)(I\cdot\nu)
                 W(x)\delta(y)\,dS,
 \qquad
 V_{\epsilon,\sigma}
 =\int_{\Omega_\epsilon}e_\sigma(v)(\Delta_v+\kappa^2)f(q(Y,v))\,dv.
\]

The COMPLETE artificial-wall integral uses the full real-source derivative in (G11), so it is A_epsilon,ord-B_epsilon. Since e_sigma=0 on the complete D wall, its value-term contact disappears there, but its known normal density remains. Real Green gives exactly

\[
 A_{\epsilon,ord,\sigma}-S_{D,\mathcal C}^\sigma
       = B_{\epsilon,\sigma}-V_{\epsilon,\sigma}.       \tag{G12}
\]

This identity includes both original traces on Gamma_epsilon and the whole actual D wall. There is no field in the solid in its hypotheses or proof. The source operator in V is the already known nonzero cut operator

\[
 (\Delta_v+\kappa^2)f
   =8|I|^2[W'(x)\delta(y)-iW(x)\delta'(y)].             \tag{G13}
\]

For a direct check of the constants away from the rim, put I=b n, b>0, v=X+u+t n, u perpendicular to n. Then q=|u|^2+t^2-b^2-2ibt. Across t=0 the kernel jump is 2i W(|u|^2-b^2), while the jump of its ordinary t derivative is 4b W'(|u|^2-b^2). Thus its real Laplacian has 4b W' delta(t)+2i W delta'(t), which is exactly (G13). The endpoint in (G13) is fixed by the full distributional differentiation/regularization above, not by applying this ordinary calculation at the rim. This uses020 only for comparison; (G10)-(G12) independently derive the artificial-wall extension needed here.

There is an equivalent finite-excision identity with no distributions. Remove a thin slit around the real cut disk and a tubular neighborhood of its rim from Omega_epsilon, retaining every truncated wall face. The divergence of eta_C is zero on each remaining branch domain. Hence

\[
 A_{\epsilon,ord,\sigma}^{tr}-S_{D,\mathcal C}^{\sigma,tr}
   +\int_{\mathrm{cut\ faces}}\eta_{\mathcal C}[e_\sigma]
   +\int_{\mathrm{rim\ faces}}\eta_{\mathcal C}[e_\sigma]=0.       \tag{G14}
\]

All normals are outward from the remaining FLUID. At positive truncation parameters this is an ordinary exact identity, including the new D-wall portions. For s=sqrt(b^2-|u|^2)>0 on a compact part of the disk, the two inward slit faces sum to

\[
 \left[
 \frac{b(\cosh(\kappa s)-\kappa s\sinh(\kappa s))}{2\pi s^3}e_\sigma
 -\frac{i\cosh(\kappa s)}{2\pi s}\partial_n e_\sigma
 \right]dA.                                             \tag{G15}
\]

The first term is not integrable by itself at the rim. The rim faces and the truncated outer-wall edges in (G14) must stay until the full limit; (G12) is a precise weak specification of that complete limit. In particular identifying the slit contribution with only V and deleting B_epsilon loses the nonzero-value outer-wall edge. Formula(G14) also answers the possible solid-data objection: when the disk enters D, the fluid boundary closes on Gamma_D, where eta=C q_D. A doubled root sheet supplies exactly 2 C q_D on that cap, with orientation, as in(G9). No analytic continuation of q_D to a complexified smooth D is needed for this real-boundary identity.

### What this complete test does and does not reconstruct

Applying(G12) to the attempted completed exterior formula gives the explicit expression

\[
 \widehat U_\sigma
 =p_\sigma-A_{\epsilon,ord,\sigma}
       +B_{\epsilon,\sigma}-V_{\epsilon,\sigma}
       -\sigma i S_{D,\mathcal J}^\sigma
 =p_\sigma-S_{D,pr}^\sigma.                           \tag{G16}
\]

Thus this PARTICULAR complete cut+rim+cap construction is exactly the independently defined principal reference, not a new full-field branch. It initially matches the physical full germ where the real cut misses all sources. At the old paid endpoint it can be compared with the already known full germ; this comparison does not extend its normal germ through an unpaid middle region. The remaining defect is explicitly the original principal-source cut current, not an omitted solid field. For example its full-target antiholomorphic derivative is

\[
 \partial_{\bar Y_j}\widehat U_\sigma
 =-2\int_{\Gamma_D}(\bar Y_j-v_j)q_D^\sigma(v)
                         W(x)\delta(y)\,dS.           \tag{G17}
\]

Use the full-target regularization at nontransverse configurations. The same scalar jump applies to both kernels; their original densities remain different. Equation(G17) identifies the exact term left by this construction. It is NOT an assertion that its value is nonzero at every target or for every hypothetical pair. No actual cancellation making(G17) zero on a useful new full neighborhood has been proved. Target holomorphy and the target Helmholtz defect are the known019/020 requirements; (G16) does not solve them. A correction would have to cancel both defects and match the original complete normal germ. Merely setting its Q value to minus the reference would leave a free homogeneous Helmholtz summand and is not allowed.

At a balanced far target, the cut misses any fixed real compact shell for sufficiently large L, so B and V vanish there and (G16) is again the far principal reference. This says nothing about the analytic continuation of the initial corrected germ to that target: replacing each intermediate branch by(G16) is exactly the branch-reset operation being tested. The fact that this reset expression has good far estimates cannot be used as a bound for the arriving common R.

### First erroneous stopping premise, now explicitly withdrawn

The intermediate suggestion that material penetration itself forces unknown field values inside D was too strong. The full fluid boundary (G14), including its known q_D caps, removes that supposed data gap. It is retained here as the first failed premise of this test. The revised failure is precise: the completed real-shell transfer (G16) returns the principal reference and leaves(G17) and the target PDE defect; it has not produced a new matched holomorphic germ. This is not a proof that every finite-history real-data construction fails. In particular a moving cap on a fixed real wall is not, by itself, a failure of the compact-source far estimate.

## 7. A concrete attempted real outer closure: its missing inner Cauchy face

The other executable closure tested here is to move the artificial source to a large REAL sphere Sigma_R, centered at the fixed real origin and enclosing K. All actual e_sigma and its normal derivative on this sphere are known real exterior data. This test retains the original unit planes and both phases; it is not the monopole calibration of input006.

Let

\[
 \mathcal O_R=\{Y=X+iI:|X|+|I|<R\}.
\]

For every real v in Sigma_R and Y in this domain,

\[
 \Re (Y-v)^2\ge(R-|X|)^2-|I|^2>0.                    \tag{G18}
\]

Thus the principal COMPLETE sphere period A_R,sigma=int_Sigma_R eta_sigma[e_sigma] is a single-valued holomorphic Helmholtz function on this connected convex domain. Its value is EXACTLY

\[
                  A_{R,\sigma}(Y)=p_\sigma(Y).        \tag{G19}
\]

Here is the proof with the physical label retained. For a real target inside the sphere, the complete Green period of the entire incident plane is p_sigma. The corresponding period of the sigma-radiating scattered field is zero: apply Green in the real exterior of the sphere with that field and the same sigma kernel, then let the outer radius tend to infinity. Their matching radiation signs cancel the leading Wronskian and the remaining integral tends to zero. This is the original outgoing case for plus and its complete sharp incoming case for minus, not a new incident solution. Therefore(G19) holds first on a real open exterior-D subset inside Sigma_R. Both sides are holomorphic on O_R, so the real-form identity theorem and connectedness give(G19) everywhere there. No field inside D has been used.

For any prescribed finite complex target one can choose R>|X|+|I|, so this supplies an ACTUAL incidence-free real source surface with bounded multiplicity and both actual traces. Nevertheless inserting it into the original EXTERIOR formula would give

\[
                         p_\sigma-A_{R,\sigma}=0      \tag{G20}
\]

as a full ambient function. This matches the desired zero value on Q but fails the starting normal germ. The actual normal quotient g_sigma cannot vanish identically on the paid noncharacteristic Q patch: zero value and zero normal Cauchy data would imply a zero full local Helmholtz solution, hence by the supplied physical continuation a zero exterior total field, contradicting the original plane and radiation. This is a concrete rejection by the FULL initial data, not just by a topological source index.

The precise extra face in this outer-closing construction is the inner Cauchy boundary left when Green's formula is applied on the region swept around the target. On a paid full target ball it can be represented by

\[
 \Sigma_{Y,h}=\{v=Y+h\omega:\omega\in S^2\subset\mathbb R^3\},
 \quad h>0\text{ small},\qquad
 \int_{\Sigma_{Y,h}}\eta_\sigma[U_\sigma]=U_\sigma(Y). \tag{G21}
\]

The label on this face is the CONTINUED original full field, not a reset principal reference. Formula(G21) is ordinary Green's formula after the complex translation v=Y+z: U_sigma(Y+z) is a genuine Helmholtz solution on the small real z ball and the kernel has its positive radial root there. Its outward flux is the target value. The inner boundary in the complementary region has the opposite orientation. Its derivatives in Y carry the actual complete normal germ. Removing that face is exactly the missing Cauchy charge in(G20). At an unpaid middle target, both traces on this complex translated sphere are precisely the data that have not been supplied. At an old paid endpoint the face is available and restores the already known field; this is not a new arrival. This identifies a specific additional source face and its label for THIS closure attempt, without claiming that all conceivable completed histories must use a moving sphere.

There is also no hidden far estimate in(G19). To keep Y_L in O_R one needs R>|Re Y_L|+|Im Y_L|>=L. The fixed-source O(1/L) expansion requires L large compared with a FIXED R, and cannot be used uniformly on these expanding enclosing spheres. More directly, their exact two-phase periods are p_+ and p_-, whose product is one. The inner face in(G21) moves with the target and contains the very continuation being sought. Neither term provides an independently small common-correction budget.

These two explicit tests exhaust the currently specified complete real-shell candidates: the slit/rim/D-cap formula in section6 gives the branch-reset reference, while the incidence-free outer enclosure in this section drops the inner full Cauchy charge unless(G21) is retained. No general impossibility of a DIFFERENT actual finite-history compact-real-data representation is asserted. Such a representation, including its full initial matching and multiplicity/variation bounds, has not been constructed here. There is no justified promotion from any of these identities to a new middle zero-Q point or to T_QN.

## 8. Subsequent actual noncancellation test

ABEL_FOLD_TEST.md now resolves the local cancellation question left after(G17). With the actual source Jacobian and the true density, its Abel limit in a nearby actual contact normal direction is q_D^sigma(A')/(4 sqrt(1+B_* f_xixi(A'))). The complementary-source cut gap persists. Since the true density cannot vanish on an open wall patch, nearby contacts give nonzero reset defects in EVERY full endpoint neighborhood, even if q_D vanishes to infinite order at A. This is later AUTHOR_RESEARCH and is not covered by reviews001/002. The target family lies inside the old paid ambient ball and need not lie on Q. This excludes the specific reset(G16) as a full holomorphic entrance; it does not construct its missing continuation or constrain its far correction.

## Dependencies, exact first gap and reproduction

Use the actual analytic source/collar construction in SOURCE_CYCLE.md (review002 now correct ONLY in its frozen A-D scope), the complete C145 review003 correction proof and return, and the already read original physical Green/plane/sharp foundations. Inputs005/006/007/008 were fully read and checked only for the uses identified above. C145020 was reread in full to identify, not relabel as new, the already known principal-current defect. The standalone C145_019.md is not present; its complete text was previously read at the bound complete-proof location recorded in DEPENDENCIES.md. No new external theorem, helper or verifier is used.

Reproduce (G1)-(G2) by differentiating the displayed original kernel, (G3) by the stated coordinate Jacobian, (G5) by the deck transformation including the sign of dw, (G8) by full real-annulus Green identity, and (G12)-(G16) by the complete ordinary Green identity before taking the specified weak limit. The first unpaid arrow is a complete actual source chain with all edges paired and actual analytic data on every required patch, carrying the same Q-zero branch through a specified new middle portion and independently controlling its C-type escape contribution. No new point beyond all old zero domains, full arriving germ, correction budget or original-pair exclusion has been obtained.
