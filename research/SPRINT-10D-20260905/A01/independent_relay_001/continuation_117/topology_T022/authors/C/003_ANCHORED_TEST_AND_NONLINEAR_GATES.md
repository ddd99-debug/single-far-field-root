# C117 author C derivation 003 — anchor substitution and independent A/B protection test

This is a substantive test of 001--002 on the actual free-control family, starting at the shared t_b=tau_old/4. No new physical family is assumed as an achieved result. A path used below is a CONDITIONAL actual matched continuation. Controls are whatever its complete real equations determine. No c_t=0, d_t=0, damping or source power is prescribed.

## 1. Actual starting state and endpoint-source comparison

At each fixed lambda in the paid Vbar, the old section supplies A_b,B_b,c_b=t_b d_b and zero complete residual. C111 supplies d_b and its derivatives only in its actual smaller paid boxes. For a boundary label, |d_b|>=5rho, but this is a LOWER bound, not the upper bound on controls required by (002.6). An upper bound may be taken from the actual old derivative supremum K and |d_b|<=K rho about lambda_b. Such K is an old compact-domain constant, not an estimate on later controls.

At a candidate time t, freeze the *endpoint* actual incidence

    I_t=(1-t)q0+t p+sum c_j(t)Q_j

only as a test source while comparing outer geometries B_tau for tau in[t_b,t]. This is not a physical control prescription. Write Phi_D(J)=integral_(boundary D)partial_n U_D[J]dS and psi_D=T_D1. Applying 002.4 to this fixed I_t gives the exact identity

    Phi_Bt(I_t)=Phi_Bb(I_t)
       -integral_tb^t integral_(boundary B_tau)
                        h_B(tau) b_Btau[I_t] psi_Btau dS d tau. (A1)

The initial term retains the whole current source:

    Phi_Bb(I_t)=(1-t)Phi_Bb(q0)+t Phi_Bb(p)
                                  +sum c_j(t)Phi_Bb(Qj).       (A2)

In particular the control fluxes at the actual nonspherical B_b are not zero. The sphere's zero control means can be used only after also paying their deformed response via 002.4. Since R_b=0, beta_b has the old actual flux guard. For t>t_b, (A1) still needs the responses of B_tau to EACH q0,p,Qj, plus psi_Btau, on the full common exterior.

An endpoint-source form has an advantage over taking absolute values of the time derivative: it depends on |c_j(t)| rather than arbitrarily charging the total variation integral|c'_j|. But it still needs a genuine upper bound on |c(t)| and the actual geometry/forward path; neither follows from c=t d alone.

For an off-zero intermediate inner re-solve add exactly integral_Bt R_t psi_Bt to (A1). Combining a legal sphere-to-B_b comparison with the actual outer path gives

    beta_A(t)>= beta_round(t)
       -|zeta| Psi_* [N_q+N_p+|c1(t)|N_1+|c2(t)|N_2]
                       [L_seed_to_b+L_b_to_t]
       -|zeta| Psi_* ||R_t||_L2.                            (A3)

The coarser N_q+N_p bounds (1-t)N_q+tN_p for 0<=t<=1. Each N_J and Psi_* is the supremum of the complete actual normal response along the specified comparison geometries. L denotes the integrated actual normal sup speed; the seed-to-b piece lies in the old chart. This is a real physical comparison with all angular modes. It is not an assumption of a selected section beyond its domain.

At t_b this recovers only an OLD local guard. For t<=1/2, 002 gives beta_round>17181/71000. Thus (A3) is a genuine sufficient source-specific scalar test. No actual new time has been shown to meet its length/control/forward hypotheses.

## 2. Exact missing response quantities; relation to C112 and C105

For the scalar test, the unpaid physical quantity outside a paid forward tube is

    integral_tb^t integral_(boundary B_tau)
       |h_B(tau)| |psi_Btau|
       [(1-t)|b_Btau[q0]|+t|b_Btau[p]|
                          +sum |c_j(t)b_Btau[Qj]|] dS d tau,

together with ||psi_Bt||_L2||R_t||_L2 and the actual control bound. No source-independent uniform bound has been derived on an arbitrary larger geometry set. Complete outgoing solvability at each point does not supply a uniform norm over that set. Conversely absence of such a bound is not a false-statement or impossibility finding.

C112 equation18 already differentiates the true flux:

    beta'=integral Im{e^(-i chi)[bar(zeta)(partial_n W-hR)
                                  +(u'-i chi'bar(zeta))b]}dS.

At fixed labels u'=chi'=0. For an outer OWN zero problem, R=0 and
W=U_B[I']-P_B[b_B[I]h], I'=p-q0+sum c'_jQj. Reciprocity then gives

    beta'=Im{bar(zeta)e^(-i chi)
              [Phi_B(I')-integral h b_B[I]psi_B dS]}.       (A4)

This is exactly the differential form of A1--A2. The Green/shape identities and flux recovery are OLD/REUSE or direct corollaries, not a new principal theorem. The extra calculation in 002 is the actual-template signed spherical margin plus explicit comparison error. It supplies no new complete flux theorem and no independent proof of actual new coverage.

C105 III.6 already proves the paired complex weighted flux coefficient and quadratic remainder, with true area, on the WHOLE small complex state neighborhood. Our real positive scalar cannot replace that paired proof for complex parameter holomorphy. A new complex neighborhood would need its own paired coefficient estimate and the full source/normal domain; real positivity on this slice alone is insufficient. C095 an:projected-correction applies flux only AFTER all nonconstant real rows and the actual nonlinear remainder have been paid. The order is unchanged here.

## 3. Whole old coverage comparison

Distinct OLD sets are: (i) the source-independent small complex geometry domain for the full forward inverse; (ii) the full normalized seed high inverse, including the optional .001 u strip; (iii) C105's complete small complex STATE domain with including-source normals, reciprocal b_R, both source columns, low rows and weighted flux; (iv) its common external (t,u,chi) domain for the selected nonlinear section; (v) C111's smaller real root/sign disks and time; (vi) C116's sign-test radius r/4 and the potentially smaller feedback disk constrained by K rho<=r/(8M). None are identified with each other.

The scalar comparison uses OLD forward machinery at larger allowed source amplitudes, exploiting forward linearity. Its geometric chart is still old. There is no proved set-difference from the entire C105 sufficient domains, no paid larger section and no new zero-control state. Merely attaining a scalar inequality at a formal t=1/2 comparison sphere is not an attained t=1/2 pair.

## 4. Independent test of A001, B001 and lead001 (read full at this revision)

A001's specific two-row phase separation is a potentially useful lower-cost test at the exact spherical seed. A correct bound there would concern the full source-specific seed derivative, not the finite support of the source. It does not transfer automatically to the positive t_b anchor: at A_b,B_b the normals include c_b, the source columns have nonzero high return, and the row normalizer uses the actual Q. A quantitative operator/source difference is necessary. Nor would a large seed speed alone exclude a later nonlinear turn or continuation. A new-range conclusion still needs a cumulative budget, not one launch derivative.

B001's Banach-dual formula correctly retains the complete high return and original two controls. Its boundary signed functional is n_b dot Pi(q0), with the true inverse-weighted dual state. Our beta scalar controls the weighted constant only and has NO established equality, lower bound or sign relation with that two-dimensional adjoint pairing. Substituting the positive beta margin for the missing sign in B001 would be unsupported. At present B001 itself does not make that substitution.

Lead001's endpoint comparison keeps grad D.v, so it retains tangential displacement for the separately nonzero q0/V traces. Its estimate still needs the normalized analytic all-mode norm of r_B-E r_A and a paid real extractor. C0/L2 control of beta is not such an estimate. The actual trace-to-low response of that residual remains the substantive target.

## 5. Remaining nonlinear and physical guard ledger

* Complete real projected inverse: b_R reciprocal on the FULL complex ellipse, infinite normalized high response, both control columns with high return, both low rows. The scalar beta margin proves none of these. Never divide by a or b themselves, nor infer their complex nonvanishing from real nonzero values.
* Off-zero recovery: b_A=b_B+T_B R with all modes. T_B R retains a normal derivative cost even when its integral uses reciprocity. Split q0,V derivatives retain T_chart.grad R_J and all Hessian/inner-normal/source terms; only the complete current zero field removes its total tangential term.
* Both means/modulus: dQ=Q(A0-B0), f0=B0 and both Laurent directions are retained. Removing a mean or freezing Q is not allowed.
* Pole regularity: actual M,J divided differences and the symmetric holomorphic charts must stay valid with their fixed margins; a real scalar surface integral does not pay those complex pole margins.
* Analytic widths: keep H-log(1/Q)>sigma_min and charge all losses. Old delta^-15 corrections and delta^-40 nonlinear residuals require the actual lossy iteration or another proved method. L_B in A3 is a real C0 length and gives no replacement analytic-width bound.
* Gap, reach and embedding: gap(t)>=gap_b-integral(||h_A||_infinity+||h_B||_infinity) is only one bound; separate C2 chart/reach and positivity estimates are required. No reset at a new anchor.
* Complete source and exterior: I-p=(1-t)(q0-p)+sum c_jQj. Fixed labels make template norms bounded on each fixed compact, but moving complex embedding/source compacts and BOTH actual P_A/P_B inverse bounds still require protection. t<1,c=0 remains auxiliary.
* True center: z=Vol(A)^(-1)integral_A y3. Its velocity is Vol(A)^(-1)integral_boundaryA(y3-z)h_A dS, with the quotient/area terms retained at second order. Both walls, field and source are translated together and phased once. The uncentered flux in 002 is not exported unchanged: under U_z(x)=e^(-iz)U(x+ze3), its complex integrated flux gains e^(-iz). Cotransporting the scalar weight by e^(iz) exactly recovers the uncentered beta; retaining the original phase weight instead needs an additional phase budget. This bookkeeping changes no source label and creates no control.

## First open arrow and reproduction

One first open arrow toward the assigned goal remains: establish a source-specific COMPLETE real response and nonlinear budget on an actually larger family, sufficient to keep all guards above and the explicit scalar inequality A3. The current scalar estimate neither closes this arrow nor refutes its possibility. Reproduce A1 from 002.4 with the endpoint incidence fixed during a geometric comparison; expand A2 using the actual four sources; recover A4 from C112.18 and compare with C105 III.6. No scan, numerical continuation or new tool service is used.
