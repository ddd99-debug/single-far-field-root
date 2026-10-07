# Independent carrying-dependency audit

RH_MODE = AUDIT_RH. Visibility: the user-supplied complete first-order proof, certificate sources, topology addendum, and main Section 7 only; no previous verdict was used. Mathematical model policy inherited: gpt-6-astra / ultra.

## Result

No mathematical error or gap was found in the written first-order construction, the topology addendum, or their use in main Section 7. This review independently reconstructs the analytic deductions; the separate certificate-replay reviewer supplies the two finite inverse replays.

Terminal scope verdict: CHECKPOINT.

Exactly one first open arrow for this subreview: successful independent replay of the supplied first-order finite Arb matrices -> unconditional acceptance of the analytic construction's finite computational premise. This is assigned to the parent's certificate reviewer, not asserted by this subreview.

## Sequential checks

1. First-order Section 1. The density (omega_x+i omega_y)/(4 pi i) gives j_1(r) Psi by differentiating the scalar spherical plane-wave integral. Thus U_0 is entire, its traces vanish on both spheres, and zero scattered fields are valid. Simplicity gives nonzero real kappa_R. Scaling and rotation act as stated.

2. Section 2. The boundary derivative of the total field is -kappa_R Psi f_R. For the interpolating incidence its incident derivative is exp(i z)-U_0; a common outgoing V consequently gives W=exp(i z)+V-U_0. Since U_0 vanishes on both spheres, constructing W_p=exp(i z)+V suffices. Kirsch's fixed-domain argument applies to real C^2 deformations; its linear variational right side permits the stated smooth Herglotz and linearly varying incidence. See reference_checks.json.

3. Section 3. The exact identity follows from (1-t^2)P_l''=2tP_l'-l(l+1)P_l and tP_l'=lP_l+P'_(l-1), giving Q_l=-l(l-1)P_l+2P'_(l-1). Telescoping the derivative recurrence gives precisely B, including l=2 and the two lowest rows j=0,1. The inner-sphere phase equality gives X=conjugate(BY)-p(a); outer-sphere conjugation then gives [B diag(tau)-diag(conjugate(tau))B]Y=d(b)-diag(conjugate(tau))d(a), with all signs as printed.

4. Section 4. Writing S_j=sum_{l>=j, parity j}Y_l, subtraction of adjacent parity residuals yields
   L_(j-2)-L_j=e_j S_j+d_j^* delta_j(S_j-S_(j+2))-delta_j S_(j+2)-d_(j-2)^* delta_(j-2)(S_(j-2)-S_j)-(R_(j-2)-R_j).
   This is exactly e_j(HS)_j-(R_(j-2)-R_j). The definition d_j^*=j(j-1)/(2(2j+1)) matches B and differs from the new paired block's d_j. The zero d_0^*,d_1^* remove nonexistent lower unknowns. Decay of L restores rows 0 and 1 as well as all other rows.

5. Section 5. The positive Hankel-square identity has the stated last term and consecutive normalized-term ratio. Its comparison to an exponential series proves the full-order Hankel bound. The beta-integral representation gives |j_l(z)|<=z^l/(2l+1)!!. These imply the stated tau ratio and e lower bound. Directly expanding Im(h_l(b)/h_l(a)) gives the two terms used for delta. Dividing by e gives constants 15 and 40. Since d_j^*<=j/4, the l-infinity row bound is exactly 15(1+j/2)H_j^*+20(j-2)H_(j-2)^*, bounded by 30jH_(j-2)^*. The ratio 64/((2l+1)(2l+3)) yields the required monotonicity.

6. Section 6. The first-order finite index sets are 2,4,...,128 and 3,5,...,129. All infinite tail rows begin at j=130; the only omitted entries in finite rows are upper entries at j=128,129. Their analytic bounds are smaller than 30*130*H_128^*. Thus a certified finite inverse norm below 1000 combines with the exact analytic tail below 10^-200 by a Neumann series to yield the full inverse norm below 2000. This subreview does not use the old finite operator to certify the new paired matrices.

7. Section 7. From a/b>1/2 and the e lower bound, the printed forcing estimate C*16^j/(2j-3)!! follows from the Bessel bounds for R_(j-2),R_j. Bounded S and the pointwise tail-row estimate give decrease faster than every geometric sequence for S,Y,BY,X. This proves entire K_a,K_b and convergence with all radial and angular derivatives. The smooth exterior spherical Dirichlet solution identifies the series as outgoing without an unjustified exchange of the mode sum with r->infinity. Original residuals decay to zero, so their parity constants vanish.

8. Section 8. The complete trace is |Psi|^2 K_i# + Psi^2 K_i = 2 Psi Re(Psi K_i). Hence f_i=-2 Re(Psi K_i)/kappa_i is real analytic across both poles and vanishes there. This is a Cartesian identity on the complete sphere, not merely a divided phase equation.

9. Sections 9-11. Positivity and the fixed radius gap give smooth strictly nested star-shaped obstacles for small real epsilon. Physical scattered-field derivative uniqueness identifies both derivatives with V. The scope is only the first derivative; no nonzero-epsilon equality or nonlinear continuation is inferred. Reproduction uses only the installed runtime.

10. Topology addendum. Kirsch's pulled-back H^1 convergence is ordinary H^1 convergence on a collar where the deformation is zero. The outgoing scattered remainder has trace tending to zero in H^(1/2) on a fixed sphere. The bounded exterior outgoing Dirichlet-to-Neumann map gives the corresponding H^(-1/2) convergence. The displayed Green representation has the correct sign and 1/(4pi) factor for exp(ikr)/r normalization. Observation-direction derivatives of its fixed smooth kernels give each C^m bound, so the asserted Frechet C-infinity topology follows one seminorm at a time. No moving-boundary normal trace is inferred from mere H^1 convergence.

11. Main Section 7, factorization. Multiplication of -(Psi K_R+bar(Psi)K_R#)/kappa_R by P_R+Psi^2 L_R yields exactly A_R=-K_R#P_R/kappa_R, B_R=-K_R L_R/kappa_R, M_R=-[K_RP_R+(1-t^2)K_R#L_R]/kappa_R. Entire radial boundary amplitudes follow from the complete first-order coefficient convergence.

12. Main Section 7, current. J=Im(conjugate(W_p) grad W_p) has zero divergence. On R, its radial flux is -kappa_R Im(bar(Psi)Q_R). The spherical integral of bar(Psi)Q_R equals (8pi/3)m_(R,1); the other azimuthal terms integrate to zero. Therefore b^2 kappa_b q_(b,1)=a^2 kappa_a q_(a,1). At a zero of j_1, kappa_R=j_0(R) and y_1(R)kappa_R=-1/R^2, proving exactly the stated tau_1 scalar compatibility.

13. Main Section 7, Taylor and interpolation. For the explicitly chosen coefficient convention R+epsilon f_R+epsilon^2 g_R and U_0+epsilon W_p+epsilon^2 Z, the quadratic boundary equation has h_R=g_R-f_R^2/R. Replacing W_p by W_p-U_0 gives Q'_R=Q_R-kappa_R Psi f_R and is absorbed by h'_R=h_R+f_R. The added loads have m=0,2, whereas the real h shift has m=+/-1, exactly as required. They do not alter the central m=1 coefficients or actual C_l. The relation g_R=h_R+f_R^2/R uses the final h after this shift. Calling g an acceleration is consistent only with this explicitly printed coefficient convention; the literal second derivative of the graph is 2g. This is a terminology convention, not a mathematical error. Z enters only through its original boundary trace at this order; no inward extension is used.

## Findings and scope

Critical errors: none. Gaps: none in the written analytic deductions and the checked external theorem application.

The original unrestricted inverse-obstacle problem remains unresolved. This review does not infer decay or nondecay of the actual C_l, nonlinear convergence, nonzero-epsilon equality, or continuation to pure plane incidence.

## Reproducibility and provenance

- Read the three required local verification skill files in their required order.
- Inspected verification/mcp/server.py before invoking retrieval. search_arxiv_theorems is a direct requests POST to https://leansearch.net/thm/search, with no local model call or fallback.
- Executed arXiv theorem retrieval first for Kirsch's complete referenced shape derivative statement. All five returned matches were unrelated.
- Then searched the web and read the primary Kirsch PDF hosted by ETH. Saved the PDF, extracted text, and rendered printed pp. 83 and 87.
- All newly produced files remain under this dependency_audit directory. No frozen source, external workspace, Goal, control state, branch, package, or runtime was changed.

