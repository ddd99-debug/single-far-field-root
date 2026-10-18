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

## Dependencies, exact first gap and reproduction

Use the actual analytic source/collar construction in SOURCE_CYCLE.md (under separate limited coordinator-owned review002), the complete C145 review003 correction proof and return, and the already read original physical Green/plane/sharp foundations. Inputs005/006 were fully read and checked only for the uses identified above. No new external theorem, helper or verifier is used.

Reproduce (G1)-(G2) by differentiating the displayed original kernel, (G3) by the stated coordinate Jacobian, (G5) by the deck transformation including the sign of dw, and (G8) by full real-annulus Green identity. The first unpaid arrow is a complete actual source chain with all edges paired and actual analytic data on every required patch, carrying the same Q-zero branch through a specified new middle portion and independently controlling its C-type escape contribution. No new point beyond all old zero domains, full arriving germ, correction budget or original-pair exclusion has been obtained.
