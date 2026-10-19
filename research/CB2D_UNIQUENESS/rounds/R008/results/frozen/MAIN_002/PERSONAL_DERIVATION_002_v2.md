# R008 MAIN002 — actual return histories, analytic-source corner barriers, and the surviving thin channel

Date: 2026-10-19. SAME native main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.
Problem: cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY.
Status of all new combinations/propositions in this note: AUTHOR_RESEARCH, not an independent audit.
This is a subround checkpoint; it does not terminate R008.

## 0. Objects, hypotheses, and what is actually being attempted

Assume conditionally the original strictly nested equal-data pair, with the original preselected k,d and coefficient-one p. Write G=C\cl(D_-), Omega=G x G*, and keep the SAME normalized component S, canonical R, physical base s0 and ORIGINAL disk angular measure mu of R002 M004/R003. The complete source fields are

\[
 U=V-\frac{HR}{4\pi},\qquad U^\#=V^\#-\frac{H^\#R}{4\pi},
 \qquad e^R=P=(z-a_0)(w-\bar a_0).
\tag{0.1}
\]

On a finite source chart choose ONE holomorphic L0 with exp L0=P. Then

\[
 u_0=V-\frac{HL_0}{4\pi},\quad
 v_0=V^\#-\frac{H^\#L_0}{4\pi},\quad
 u_0-\frac{in}{2}H=v_0-\frac{in}{2}H^\#=0,
 \qquad R=L_0+2\pi i n .
\tag{0.2}
\]

Here n is the actual integer on the chosen connected piece, not a parameter fitted afterward. Both regular source remainders and the original opposite planes remain in V,V#. On a physical source wall q is the actual normal derivative; q_+ and q_- are different.

The selected initial class consists of an actual regular z-mixed collar with z=b(t) on Gamma_-, w=g(t) in G*, and

\[
 \Delta=q(U^\#)_w-\bar q U_w\ne0.
\tag{0.3}
\]

The exact R007/B002 theorem supplies local analytic continuation, with its fixed-hash R1 report limited to that theorem. MAIN001_v2 and A001's original-disk comparison are new author proofs that such an existing collar has positive ORIGINAL mu mass. They are not covered by the old R1 report. In particular a continuation is not deletion of an end.

R005 C is used only as its inherited scoped conditional conclusion mu(Mixed)>0 on this same source/S/mu. It does not prove corner nullity or existence of a member of class (0.3).

The first attack below follows complete actual histories around the source. Its failure is an exactly computed cancellation, not the absence of a plan. The second attack uses the new analytic locus furnished by the local theorem, together with A002's corrected mixed-to-corner carrier. It pays a restricted corner barrier and computes why reflection does not remove the rest.

## 1. Full-source return, with the reference moved correctly

Let b(t) be positively oriented arclength on Gamma_- of period L, tau=b'. For f=q or bar q set

\[
 B_f(z,w)=\int_0^L J((z-b(s))(w-\bar b(s)))f(s)\,ds=-H_f(z,w),
\]
\[
 A_f(t;z,w)=\int_t^L J((z-b(s))(w-\bar b(s)))f(s)\,ds,
\quad
 F_f(t;z,w)=X_f(z,w)-\frac i2 A_f(t;z,w)+\frac{i\nu}{2}B_f(z,w).
\tag{1.1}
\]

Here X_f is the COMPLETE entire-in-z, exterior-in-w characteristic reference from exact final R007/A002. Its branch is fixed initially and then genuinely continued. It includes the original plane and E/log regularization through its original definition; it is not a chosen homogeneous surrogate. The actual reference integer nu is fixed in this chart. Use the vector F=(F_q,F_barq). At a boundary root,

\[
 F(t;b(t),g(t))=0,\qquad
 \partial_tF(t;\xi)=\frac i2
 J((\xi_1-b(t))(\xi_2-\bar b(t)))\binom q{\bar q}.
\tag{1.2}
\]

The derivative is at FIXED field argument xi. It is not the derivative along a root. Consequently, for the full moving source and unwrapped t,

\[
 A_f(t+L;\xi)=A_f(t;\xi)-B_f(\xi).
\tag{1.3}
\]

This verifies the algebra in MAIN001 (4.3), but its literal iB/2 increment holds only with X and its w reference held fixed. For an actual lifted continuation whose w path is closed with winding m_w about D_-*, the same X has increment i m_w B/2. The correct endpoint germ is therefore

\[
 F_f^{\rm end}(t+L;\xi)
 =F_f^{\rm start}(t;\xi)+\frac i2(1+m_w)B_f(\xi).
\tag{1.4}
\]

No layer was renormalized in this calculation. One may instead rewrap t and store the increment in nu; one must not do both. A source cut change adds its entire arc integral to the reference, changes the endpoint integral oppositely, and, if the cut is crossed, accounts for the actual full-wall integer. This keeps F and the arriving R unchanged. Integers written in two unrelated reference charts cannot be directly compared.

### 1.1. Point, germ, and no return

If one actual root has been followed legally for the entire circuit and g(t+L)=g(t), the two root equations and (1.4) give

\[
 (1+m_w)B_q(b,g)=(1+m_w)B_{\bar q}(b,g)=0.
\tag{1.5}
\]

At a point where (H,H#) are not both zero this forces m_w=-1. This is exactly the old canonical-log winding identity, not a new exclusion. At a joint zero of H,H# equation (1.5) alone does not identify the lift or its germ.

Germ return requires continuation of the same normalized branch, not merely equality of two base coordinates. If the returning common germ is the same, (1.4) holds along it. H cannot vanish identically on an open part of the actual S by its construction from the physical outer-wall pairing. Thus the same total-winding cancellation follows. At a regular contact with the same full history and the same local integer, the local implicit graph determines its germ; this local uniqueness does not prove that an arbitrary circuit has those endpoints.

If w_1 differs from w_0, choose a specified endpoint reference and transport X along the ACTUAL path. Relative to that reference the equation is

\[
 F^{\rm start}(t;b(t),w_0)=0,\qquad
 F^{\rm start}(t;b(t),w_1)+\frac i2(1+m)B(b(t),w_1)=0.
\tag{1.6}
\]

Here m is the reference transition of that open path; it is not called a winding until an explicit closing path is supplied. The two equations involve different roots. Neither finite local fibers nor (1.6) says those roots agree. Selecting another zero would change the actual problem.

### 1.2. Both original walls and the nonzero remainder

For the two original walls, equality of their actual full far fields gives, for EACH phase,

\[
 B_{-,f}=B_{+,f},\qquad
 X_{-,f}-X_{+,f}=K_{{\rm tr},f},\qquad
 Y_{-,f}-Y_{+,f}=-K_{{\rm tr},f}.
\tag{1.7}
\]

These identities are first established on the common exterior product with matched refined lifts. K_tr is entire and Helmholtz; its analytically continued difference supplies the stated extension, not an identification of the outer zero interior source branch with the actual annular field. Its reflected relation has exchanged lifts. It is not a same-point conjugacy.

Substitution in the actual endpoint equation leaves

\[
 F_{-,f}=X_{+,f}+K_{{\rm tr},f}
               -\frac i2 A_{-,f}+\frac{i\nu}{2}B_f .
\tag{1.8}
\]

The full A_- is not A_+, and K_tr has not been proved zero. Along a closed field path K_tr has zero monodromy, so the two-wall version of (1.4) has exactly the SAME i(1+m_w)B/2 increment. It supplies no additional winding row. If w enters the outer material, the continued right side of (1.8) is the matching analytic continuation, not the outer physical interior-zero branch.

The fixed unit plane enters substantively in two facts used here: the full actual source determinant is nonzero (the four distinct physical frequencies in R002 M004), and a fixed boundary-z fiber is not identically zero (on a legal finite w lift its original exp(eta w) dominates the source's square-root-exponential growth on a suitable ray, as fully read in R005 A003). These facts give local finite branches/fibers. They do NOT change the compatible winding (1,-1), kill K_tr, or replace either original density.

**First failed line of attack 1:** equating (1.6)'s two endpoints, or replacing (1.5) by an incompatible winding. The complete-source calculation instead permits total winding zero.

## 2. A paid stopping alternative, and the precise survival hypothesis

Here is a useful compact continuation assembly; it is conditional and is not global properness.

### Proposition 2.1

Follow an actual regular source-root lift while t ranges in a bounded interval. Suppose its other coordinate stays in a fixed compact K_w inside G*, its source coordinate stays on a compact source arc, and |Delta|>=delta>0. Then loss of the full-history norm or of the local analytic continuation radius is not an additional independent stopping mechanism. A sequence approaching the endpoint has an actual continuation through a limiting regular contact. The surviving possible exits when these hypotheses are removed are Delta degeneration, approach to the other wall/corner, coordinate infinity, or failure to remain on the specified actual root path.

### Proof

The fully reconstructed R005 M006 argument gives a bound on |R| over every compact subset of Gamma_- x G* separated from the other wall. It uses the original phases and a same-S first-exit argument, not just boundary values at one point. Thus finitely many local L0 charts give finitely many actual local integers. This is reuse, not a new sheet theorem.

The complete source integrals have uniformly bounded one-sided derivatives of every FIXED finite order on a slightly larger such compact. This follows from their separate logarithms: subtract the smooth density at a Cauchy singularity and transfer further derivatives to that density. R004 LOCAL_SOURCE_CHART_003 proves the needed local estimate; N2b retains the endpoint terms. Uniformity here is only on this fixed compact and finite collection of integers.

Since q is bounded and |Delta|>=delta, at least one of |U_w|,|(U#)_w| is uniformly bounded below. A fixed C2 real extension and the parameter implicit theorem therefore provide a uniform C2 graph for one phase on a one-sided source cap. The other coordinate remains away from its wall. The second phase vanishes on this graph by the identity theorem from the actual S patch. This gives a fixed-size genuine fluid cap and bounded graph derivatives; it does not assume a global coordinate covering.

On each of finitely many w reference disks, X_f is entire in z and holomorphic on a slightly larger w disk. The finite endpoint arc integral and the finitely many whole-wall corrections in (1.1) are bounded on a fixed larger bidisk. Individual refined winding counters can be arbitrarily relabeled, but this canonical full F is controlled by the actual R and the local fixed chart; growing separately chosen counters are not a norm blow-up of that state.

For R007/B002's Banach-state equations,

\[
 \dot F(\xi)=-J((\xi_1-z)(\xi_2-Y_1))L,\quad
 \dot C(\eta)=J((\eta_1-Y_1)(\eta_2-z))\Pi L,\quad
 \dot Y=-[DC(Y)]^{-1}\Pi L,
\quad L=DF(X)X',
\tag{2.1}
\]

field derivative evaluation is bounded by the bidisk margin. The inverse determinant is bounded by delta and bounded numerator entries. The source caps and graph C2 bounds just obtained give uniform continuity for X and X'. Hence the local contraction and Schwarz-reflection construction in that fully read proof has a common smaller radius. This also pays a common neighborhood for the analytic density/source continuation; it is not inferred from a smooth ODE alone.

Alternatively at an endpoint subsequence compactness of the actual points and finitely many histories gives a limiting contact with nonzero determinant; its local construction has these same bounds. The original root reaches that local graph by the preceding implicit uniqueness. It cannot stop there solely because a different reference path has a large integer. QED.

The argument does not bound Delta away from zero or K_w away from Gamma_-*. B001's exact feedback retains

\[
 \dot\delta=Q\{T+\kappa(y-z)\delta\},
 \qquad T=E_{aa}-K_2 j_a ,
\tag{2.2}
\]

so it gives no automatic propagation estimate |T|<=C|delta| across singular points. Its local full-J diagnostic is nonphysical and does not disprove an ORIGINAL-source estimate, but it prevents a claim that local finite type alone supplies that estimate.

### Conditional finite return, not an assumed orbit

If a particular actual root survives every positive circuit while satisfying the compact and uniform Delta hypotheses above, then there are only finitely many possible lifted states over one fixed source point. Indeed finite integers plus nonidentically-zero fixed-w fibers give finitely many zeros in the fixed compact K_w; the nonzero w derivative of at least one phase gives a unique local common graph at each regular lifted state. Accumulation would contradict the identity theorem for that fiber. Repeat states and local forward/backward uniqueness then give a finite-period root germ.

After r source turns such a returned actual germ has winding_w=-r. This is still compatible with (0.1). We have not proved the survival premise, have not made every coordinate projection proper, and have not inferred a compact filling from the resulting cycle. A bounded loop on a surface is not a bounding disk. This conditional reduction is a boundary of this attack, not a uniqueness result.

## 3. Different attack: where genuine analytic source continuation eliminates corner sheet loss

This mechanism uses the actual physical continuation furnished by Delta!=0, not the monodromy equation again. It applies to the precise mixed-to-corner remainder retained by A002.

Define the open subset A_phys of the ORIGINAL inner source wall by: at b in A_phys the original physical U and its conjugate have a genuine Helmholtz continuation through a physical neighborhood of b. Do not define this by an unknown abstract state space. Let A_reg be the union of source arcs obtained from actual regular Delta!=0 contacts via the exact R007/B002 theorem and its physical continuation construction. Then

\[
 A_{\rm reg}\subset A_{\rm phys}\subset\Gamma_-.
\tag{3.1}
\]

Neither is asserted to be the whole wall. These are loci of the same physical field q,p; another artificial solution cannot certify membership.

### Lemma 3.1 — complete reference at two analytically accessible source coordinates

If b,c are in A_phys, the full reference fields u0,v0 in (0.2) extend holomorphically to one full complex bidisk about (b,bar c), with their chosen L0 and both phases.

Proof. Physical Helmholtz continuation near b yields a full complex germ near (b,bar b); near c it yields one near (c,bar c). Choose actual exterior characteristic data inside their overlaps. The equation u_zw+kappa u=0 has the entire Goursat kernel J. Transport a transverse z disk along ONE finite w path in G*, and a transverse w disk along ONE finite z path in G. Its Volterra integral formula retains the transverse disk and identifies the result with the actual source field on the genuine exterior overlap. The actual logs of these two transported data differ from the prescribed reference by integers. Correct them by the corresponding entire -imH/2 terms (and by -imH#/2 for the second phase), determined from the overlap, before using them as Goursat data.

In more detail, choose z1 in G close to b and w1 in G* close to bar c. The transported data g(z)=u0(z,w1) extend to a z disk across b; h(w)=u0(z1,w) extend to a w disk across bar c, and g(z1)=h(w1). The integrated Goursat formula

\[
 u_0(z,w)=g(z)
 +\int_{z_1}^z(w-w_1)J'((z-\zeta)(w-w_1))g(\zeta)\,d\zeta
 +\int_{w_1}^w J((z-z_1)(w-\eta))h'(\eta)\,d\eta
\tag{3.2}
\]

is holomorphic on a smaller full bidisk and agrees with the original field on a nonempty open fluid product by Goursat uniqueness. The same construction applies to v0. The finite-path transport is precisely the full-kernel construction used in B002 section 6, not continuation of the zero interior layer branch. No E term, endpoint, or logarithm is deleted. QED.

### Proposition 3.2 — actual-sheet boundedness near A_phys x conjugate(A_phys)

At such a corner (b,bar c), R is locally bounded on the SAME original S. This includes actual interior sequences, and hence finite-sheet mixed arrivals approaching the corner. It does not require negative corner orientation or an isolated punctured end of S.

Proof. With Lemma 3.1 form the genuinely holomorphic full-neighborhood determinant

\[
 D_0=u_0H^\#-v_0H .
\tag{3.3}
\]

It equals V H#-V#H on the fluid overlap, so is not identically zero by R002 M004. Normalize its finitely many local irreducible curve germs in a sufficiently small neighborhood of the corner. This local finite-branch fact is the same Weierstrass/Puiseux construction used in M004; it does not assert finite global degree for z or w. Shrink so each local branch has a connected normalization disk.

A local branch actually met in an OPEN S patch cannot have H identically zero: H is nonzero on the initial physical oval arc and hence is not identically zero on connected S. On that branch u0/H is meromorphic. On any actual S patch the integer n in (0.2) is constant and

\[
 u_0/H=in/2.
\tag{3.4}
\]

The identity theorem for meromorphic functions extends this equality over the local normalized branch. Consequently that SAME local branch cannot carry two distinct actual integers; if it did, subtracting the two identities would give H identically zero there. The finitely many local branches therefore carry only finitely many actual n. L0 is bounded on the smaller bidisk, so R=L0+2pi i n is bounded. Isolated H zeros on those branches do not change the identity, nor may a base crossing switch the actual normalization germ.

An equivalent check uses Q=L0+4pi u0/H on a normalization disk: exp Q=P on its actual patch, and Q'=P'/P removes every possible meromorphic pole. The first proof exhibits more directly why arbitrarily many true sheets cannot enter this full-neighborhood analytic chart. QED.

### What is new here, and what is not

The local meromorphic/no-pole principle is old. The new assembly is its applicability to ALL actual sequences over a corner whose two source coordinates belong to the paid physical-continuation locus, including the mixed-to-corner sequences omitted by A's original draft. The analyticity premise is supplied pointwise by an actual nondegenerate mixed contact, not assumed for an arbitrary smooth inner wall.

Thus any finite unbounded-sheet cluster of the same S satisfies

\[
 (b,\bar c)\notin A_{\rm phys}\times\overline{A_{\rm phys}}.
\tag{3.5}
\]

In particular it lies outside A_reg x conjugate(A_reg). This is a restricted actual-source barrier, not zero original mixed mass. Constants depend on the fixed corner, original source and analytic neighborhoods. No uniform bound as either coordinate approaches the complement is obtained.

If a complete uniformly nondegenerate source circuit from section 2 were actually obtained, it would supply A_reg=Gamma_- and this proposition would exclude every finite corner sheet-loss carrier. Neither the circuit nor elimination of coordinate-infinity loss has been proved, and even that elimination alone would not imply M.

## 4. Reconstruct A002's retained carrier and test reflection as an exclusion

A's corrected author theorem, not its withdrawn A001 sections 6–7, is the input. For actual interior points tending to a finite corner with |n| tending to infinity, (0.2) gives H=H#=0 at the limit. At H_zH_w!=0 put

\[
 \lambda_H=-\frac{H_z\tau_s}{H_w\bar\tau_u}.
\tag{4.1}
\]

Writing z=gamma(s)+r nu_s, nu_s=-i tau_s, and letting a_n be the signed exterior distance of the parameter-implicit H+2i u0/n zero graph to Gamma_-*, direct differentiation gives

\[
 (a_0)_s=\Im\lambda_H,\qquad (a_0)_r=-\Re\lambda_H.
\tag{4.2}
\]

If Im lambda_H !=0, coordinates (r,a_n) give a fixed positive quadrant. If lambda_H<0 is real, the two fluid inequalities give a common epigraph. Each case connects the actual graph patch to a common fluid compact, preserving the second phase and its integer, contrary to the same-S compact bound. Hence the surviving regular case has lambda_H>0 real.

A's full fixed-order jet limit also gives H#=hH near that regular entire H-zero branch, and the exact residual

\[
 W=v_0-hu_0=V^\#-hV,\qquad W(P_j)=0,\quad W(b,\bar c)=0.
\tag{4.3}
\]

This uses the limiting analytic H graph and each fixed smooth source jet, not analytic convergence of arbitrary smooth-wall jets. It remains author-level.

For epsilon=1/n, write phi_epsilon(b)=bar c+epsilon v_1+O(epsilon^2), where

\[
 v_1=-2i\,u_0(b,\bar c)/H_w(b,\bar c).
\]
\[
 a_1=\Re(v_1\overline{\bar\nu_c}),\qquad
 0<r<h_\epsilon(s),\qquad
 h_\epsilon(s_b)=\epsilon a_1/\lambda_H+O(\epsilon^2).
\tag{4.4}
\]

All complete source terms are inside u0. This width is not shown positive; if it is, it can shrink and supplies no common interior compact.

### 4.1. Actual reflection does not give opposite positive widths

Test a plausible second-phase exclusion: could the reflected source strip require the opposite sign? Work first in the regular sector h(b,bar c)!=0; this denominator restriction is essential. Use the conjugate reference at the reflected point P#=(c,bar b), so epsilon#=-epsilon. At H=0,

\[
 H_w(P^\#)=\overline{H^\#_z(P)}
           =\overline{h(P)H_z(P)},\qquad
 u_0(P^\#)=\overline{v_0(P)}
           =\overline{h(P)u_0(P)}.
\]
\[
 \lambda_H^\#=1/\lambda_H,\qquad
 v_1^\#=-2i\,\overline{u_0/H_z}
       =\overline{v_1/\phi_0'},\qquad
 a_1^\#=-a_1/\lambda_H .
\tag{4.5}
\]

For the middle equality use phi_0'=-H_z/H_w. The last equality uses phi_0'=lambda_H bar tau_c/tau_b and bar nu_b=i bar tau_b. Therefore

\[
 h_{\epsilon^\#}^{\#}(s_c)
 =\frac{-\epsilon}{1/\lambda_H}
       \left(-\frac{a_1}{\lambda_H}\right)+O(\epsilon^2)
 =\lambda_H h_\epsilon(s_b)+O(\epsilon^2).
\tag{4.6}
\]

Since lambda_H>0, the two first-order widths have the SAME sign. This calculation uses the actual source residual (4.3), both phases, correct reflected logs, and their actual opposite integers. It is not a free-density example. It does not construct any physical strip or assert that the unresolved original source can realize one.

**First failed line of this reflection attack:** assigning the same n to P and P# or treating # at P as same-point conjugation would reverse one sign and manufacture a contradiction. The exact calculation (4.6) has no such contradiction. The sector h=0, a1=0 and higher-order thickness remains separately unhandled; no division is made there.

The two-wall entire connector does not repair this sign: using (1.8) merely expresses the SAME u0 in (4.4) with K_tr and the complete inner arc retained. Replacing it by the outer zero interior branch would change u0 and erase the actual annular kernel.

### 4.2. Why a pointwise 1/n width is not yet a weighted measure estimate

A002's valid weighted limits are for the ORIGINAL mu:

\[
 f_t(y)=\frac{ty^2}{t^2+y^2},\quad
 \int f_t\,d\mu\to D,\quad
 \int f_t e^{-mA_b}F_b\,d\mu\to0
\tag{4.7}
\]

for m>=1 and bounded holomorphic F on the original S. They cannot be restricted to a selected collar without keeping the complementary term.

To use a narrow-channel attenuation estimate one would need an actual interval with controlled channel length, BOTH actual absorbing source sides, a uniform width bound throughout it, and a comparison of its entrances/returns with the original disk. Equation (4.4) is at one limiting source parameter only. Positive tangency can be isolated or flat; it does not give an interval of coincident source boundaries. Neither local finite roots nor original-mu finiteness supplies the missing uniform interval or sum over visits. We have not used a local cap probability as that sum.

The new proposition (3.2) removes the carrier over A_phys x conjugate(A_phys) altogether; on its complement these channel premises are still unpaid. This is a precise residual class, not an assertion that thin channels are impossible.

## 5. Exact source, measure, and proof-scope confluence

MAIN001's lower original-mu comparison and A001's different zero-extension proof both remain author candidates pending the actually frozen external reviews. Their conclusions are consistent: a paid regular collar has positive original mass. Their common positivity cannot be inverted into a zero-mass result.

B001 pays the full feedback (2.2), not the estimate |T|<=C|delta|. Its explicitly constructed straight-wall full-J local field is not the original unit-plane/outgoing scattering problem. It shows why finite type, h'!=0 and exact local history evolution do not by themselves rule out the singular sector; it does not defeat a new global original-source argument.

C001's FIRST_REPORT checks the fixed R007 MAIN005 source jets only. Its author DIRECT_N2X2 separately reconstructs complete-cell H0^1 membership, phase independence and classical spectral/pressure necessities. In particular

\[
 |C_{\rm cell}|\ge 2\pi j_{0,1}^2/k^2,\qquad
 {\cal P}_+-{\cal P}_-=2{\cal G}_{\rm annulus}>0
\tag{5.1}
\]

are conditional restrictions, with the full resonant eigenspace and all hidden fluid retained. Faber–Krahn/rearrangement and the stress identity are classical mechanisms; arbitrary allowed geometries can have the requisite area and multiplicity. A positive pressure increment is not a contradiction with equal far fields. C's new author proofs are not independently accepted by C's targeted report.

A001's original global support-to-infinity/height conclusion is explicitly NOT used. A002 retains the positive-tangent shared-source corner set, including the full residual (4.3), in addition to infinity. Proposition 3.2 removes only its part with both source coordinates in A_phys; it does not restore the withdrawn general height assertion.

## 6. First open arrow and next executable decision

Exactly one selected first open arrow toward the current regular target class:

**The complete original two-wall source equations exclude an actual Delta!=0 collar on the SAME S/original mu, while retaining possible degeneration, nonreturn, coordinate infinity, and the nonanalytic-source mixed-to-corner carriers.**

This is still open; even a proof of it would leave the singular mixed sector before full M. The return computation did not pay it, and the corner barrier pays only a named stopping subcase.

The next justified mathematical decision is to focus the source return/escape attack on the complement of A_phys: determine whether the same complete source history can reach such a source coordinate from a regular collar before a Delta zero, retaining the residual T in (2.2). The concrete first calculation is a continuation estimate linking the actual physical-source analytic locus and T along that SAME trajectory, or an exact source obstruction to such reach. An assumed global analytic inner wall or |T|<=C|delta| is not a substitute. This is a proposed continuation within R008, not automatic authorization for a new round or a new model.

Status by layer: corner-only contradiction C retains its old scoped audit; corner coexistence remains. Regular mixed collars have local continuation and an author original-mu lower bound, plus the new restricted corner barrier. Singular/nonregular mixed sectors remain. M UNPROVED; general N2 UNPROVED; X2 NOT_COVERED by this main attack (C has conditional necessary restrictions); original CB2D UNPROVED. No whole-target blueprint, Rethlas verification or Lean certification exists.

## 7. Dependencies and reproduction

New bearing bodies read FULL in this stage: exact R007 final A002; R002 N2b; R005 A003 and B/M006; R004 LOCAL_SOURCE_CHART_003; the complete frozen R008 A001/A002, B001 and C001 mathematical packets and scope/addendum. R002 M004 and exact R007 B002 were fully re-read. Other unchanged entrance/source bodies are hash-checked against this same session's READ_LEDGER_001, not described as newly re-read. C's old nineteen-input chain has not been freshly audited.

Reproduce: (1.3) before moving X, then its w monodromy; source normals and determinant bounds in section 2; two physical germ transports and their actual integer corrections in (3.2); finite LOCAL branches and integer constancy in (3.4); normal signs in (4.2), and all three sign changes in (4.5)-(4.6). Check denominators explicitly. These are analytic calculations, with no numerical claim or physical optimization.

Native theorem search and a general web fallback were diagnostic only. No returned paper theorem was imported or used as an unexamined black box. One absent optional historical path was detected; it is not a dependency and no outside-workspace read was attempted.



## 8. Strengthening after the first saved draft: ONE analytic source coordinate suffices

This section was derived after the initial PERSONAL_DERIVATION_002.md was saved. The original is preserved. This v2 contains that complete original text plus the present stronger argument; it is all AUTHOR_RESEARCH. The earlier two-coordinate proposition remains true but is no longer the strongest boundary.

### Lemma 8.1 — one-sided product extension with the other source wall retained

If b is in A_phys and c is any point of the original inner wall, the SAME reference u0,v0 extends to

\[
 {\cal O}=D_b\times (D_{\bar c}\cap G^*)
\tag{8.1}
\]

where D_b is a full disk about b, while w remains on its genuine fluid side. It has all fixed finite smooth derivatives to the w-source edge. Both phases satisfy the Helmholtz equation in this domain. They agree with the full original reference on the open intersection with Omega.

Proof. Take a physical complex germ across b and fix z1 in D_b intersect G and an exterior w1 near bar b. Its horizontal datum g(z) is holomorphic on a full z disk. The vertical datum h(w)=u0(z1,w) is the ORIGINAL full-source field on a prescribed finite exterior w path from w1 toward D_bar c intersect G*. At this fixed exterior z1, the complete single-source Cauchy/log formula has every fixed derivative smooth to the smooth w wall. The Goursat formula (3.2), with that finite path, is entire in the transverse z variable in its kernel and preserves the smaller full z disk. It is holomorphic on (8.1) and smooth in w to the source edge. The terms involving h and h' stay bounded on the fixed path and one-sided endpoint neighborhood; differentiating a fixed finite number of times is legitimate. The same construction applies to v0.

Transported logs are matched to the initially specified L0 on the original open overlap by their actual whole-wall corrections, exactly as in Lemma 3.1. These are constants fixed by continuation, not freely selected integers. After the correction, the identity theorem gives the original u0,v0 on that overlap. The continuation into z material is the continued physical field, not the zero interior source representation. No data from another obstacle or auxiliary wave are introduced. QED.

### Lemma 8.2 — a local analytic reference has only finitely many actual integers

Let an open complex neighborhood Q carry holomorphic continuations of u0,v0,H,H#,L0 matching the original reference on a nonempty open part of Omega. Assume D0=u0H#-v0H is not identically zero there. Any collection of open common-zero graph patches, obtained by continuing original S patches with their actual integers, has locally bounded integers in Q, provided H is not identically zero on those patches.

Proof. Normalize the finitely many local irreducible curve germs of D0. On each branch with H not identically zero, u0/H is meromorphic. A continued patch with integer n gives u0/H=in/2 on a nonempty open piece. By the identity theorem it gives that same constant on the connected local normalized branch. Two different n cannot share it. Finite local branches, followed by a finite covering of a compact in Q, bound the possible integers. Branches on which H is identically zero cannot contain such an open continued original patch: analytic continuation back to S would contradict H not identically zero on that connected S. This is an assertion about these actual patches, not arbitrary roots of the determinant. QED.

### Proposition 8.3 — single analytic source face excludes finite corner sheet blow-up

If b is in A_phys, then R is locally bounded on the ORIGINAL S over every corner (b,bar c), for any c on Gamma_-. By coordinate exchange the same holds if c is in A_phys. In particular an unbounded-sheet finite corner cluster requires BOTH source points outside A_phys.

Proof, regular case. Suppose actual points P_j tend to (b,bar c) with |R_j| tending to infinity. Choose the full local L0, so their actual integers n_j tend in modulus to infinity. The complete equations and one-sided bounds give H=H#=0 at the corner. Assume first H_z(b,bar c)!=0.

Use Lemma 8.1 and a fixed C2 extension in the remaining w-source coordinate only. The parameter implicit theorem for

\[
 H(z,w)+2i\epsilon u_0(z,w)=0,\qquad \epsilon=1/n_j
\tag{8.2}
\]

gives z=psi_j(w) on a fixed full real w disk, converging in C1 to the H-zero graph. For genuine w in D_bar c intersect G*, the implicit solution is holomorphic and its z values lie in the FULL D_b. Thus the genuine domain for this argument is a fixed connected w-fluid half-cap; it is not the potentially shrinking intersection obtained by imposing z in G as well.

Each graph contains an open piece of the original S at P_j, with its integer n_j. The second complete phase H#+2i epsilon v0 vanishes on that piece and hence on the connected w-fluid graph. Also H is not identically zero on this continued graph, because it was not on its original S patch. Fix one w_* strictly on the fluid side. The continued graph points and small patches about them lie in a common compact subset of (8.1), and D0 is holomorphic and proper there. Lemma 8.2 now forbids infinitely many integers. This is a contradiction.

The argument DID continue the graph into z material if necessary, but it has not called those points members of the original S or changed any angular measure. It used the justified continuation of the full fields to show that infinitely many ORIGINAL graph patches cannot coexist. This is the extra domain bridge that a bare continuation slogan would omit.

Proof, critical case. The exceptional entire set

\[
 Z_z=\{H=H^\#=0,\ H_z=0\}
\tag{8.3}
\]

is locally discrete by the fully read R005 A003 argument: a common curve with H_z=0 is characteristic by the Helmholtz lowest-order term, and reflection plus the crossed Goursat recurrence would force H identically zero. This fact concerns H,H#, not the regularity of the wall.

Choose a small ball centered at the proposed corner, with closure inside the full D_b and the chosen one-sided w chart, and with its sphere avoiding Z_z. The extension is used only where w is in the fluid; the ball itself need not lie in the original product. Choose an anchor of the original connected S whose base is outside the ball. For each P_j follow a path on the ORIGINAL S to its first base exit. Such an anchor exists because the original component contains the nonconstant physical outer-wall germ; the ball can be made smaller. Before exit L0 is defined and the actual integer n_j remains constant.

Take a convergent subsequence of the exit bases on the sphere. If its w coordinate is in G*, its z coordinate lies in D_b, so the full analytic reference and Lemma 8.2 give a bounded integer near that point. If w is on the source wall, dividing the complete equations by n_j gives H=H#=0 there, and avoidance of Z_z gives H_z!=0. The preceding regular argument applies at this exit point. These exhaust limits of original paths since w cannot limit inside the material. Both cases contradict unbounded n_j. Thus R is locally bounded.

The reflected argument uses H_w in place of H_z and the opposite coordinate extension. It retains both phases, so there is no assumption of an unrelated holomorphic physical U or of a Schwarz function for the arbitrary smooth c wall. QED.

### Corollary 8.4 — sharpened actual weighted carrier

For the exact weighted weak limits in A002, define Bad=Gamma_- \ A_phys. The strongest combination now reads

\[
 \boxed{\operatorname{supp}\lambda
 \subset I_\infty\ \cup\
 \left(B_{\rm src}\cap({\rm Bad}\times\overline{\rm Bad})\right)'.}
\tag{8.4}
\]

At each finite corner with at least one source coordinate in A_phys, Proposition 8.3 bounds |R| on a neighborhood of ORIGINAL S. The original arriving tails inherit this bound, and f_t(y)<=C/t there. Hence the weighted original-mu mass and any weak-limit support vanish locally. Together with A002's corrected support theorem this proves (8.4). The complement Bad is closed in the source wall; the finite corner carrier therefore remains closed. No integration over the continued surface was used.

This improves the weaker complement-of-a-product bound in section 3. It does not assert Bad is empty, finite, an arc, or null for the relevant joint measure. Neither marginal harmonic-measure bounds nor positivity of an existing regular collar proves any of those assertions. Coordinate infinity is still present.

### Exact new first debt after this strengthening

The source-specific result pays more than the purely geometric sign test: high-sheet loss cannot reach a finite corner having even ONE source point already furnished with original physical continuation. To complete this escape route one must still control reachable corners in Bad x conjugate(Bad), Delta degeneration on the way, and coordinate infinity, on the SAME original source/S/mu.

The selected first open arrow toward M remains the one in section 6. The executable next source calculation is now narrowed to the actual return/escape system reaching Bad, with B001's full T feedback. The local continuation theorem itself cannot prove that reach is impossible. This is still a research checkpoint, not a new general uniqueness theorem.

