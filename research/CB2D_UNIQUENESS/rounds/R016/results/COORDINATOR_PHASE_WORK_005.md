# R016: actual shape-phase work, and the two-wall cancellation that prevents a conclusion

Recorded 2026-10-21 during the active original R016 window. COORDINATOR AUTHOR_RESEARCH; no independent acceptance. This is an executed alternative diagnostic, not a new terminal theorem or a claimed novel standard flux identity. The complete original p and source are unchanged. No new physical incidence is solved.

Let U=p+s be the actual exterior Dirichlet field of a smooth Jordan material, q=partial_nu U on its entire wall Sigma, nu toward fluid, and g a smooth real normal wall velocity. Define Lambda_out as the original-frequency outgoing exterior Dirichlet-to-material-normal map. Its input here is shape-derivative boundary data, not an additional illumination or measurement.

With material pullback and curvature convention kappa=1/b on a circle, the exact first variation is

\[
 \dot q=-\Lambda_{out}(gq)-\kappa gq.
\]

Indeed W=dot U solves the homogeneous exterior equation, is outgoing, and has boundary value -gq. On the zero wall the Helmholtz equation gives U_nunu=-kappa q, while the tangential derivative of U vanishes. The normal-rotation term is therefore zero. With a unitary square-root-arclength pullback the curvature coefficient becomes one half; either version has the same imaginary work below. A different pullback with tangential velocity must transport all terms consistently.

Let v be the outgoing solution with boundary value f=gq. Green's identity on the full truncated exterior, followed by the original two-dimensional radiation normalization, yields

\[
 \operatorname{Im}\int_\Sigma\bar f\Lambda_{out}f\,ds
 =\frac1{8\pi}\int_{S^1}|F_f|^2d\hat x.
\]

The outer flux coefficient follows directly from v=e^{i pi/4}e^{ikr}F_f/sqrt(8 pi k r)+O(r^{-3/2}); the wall has the opposite normal in the truncated fluid. Thus

\[
 \boxed{\int_\Sigma g\operatorname{Im}(\bar q\dot q)\,ds
 =-\frac1{8\pi}\|F_{gq}\|_{L^2(S^1)}^2.}\tag{PW}
\]

For nonzero real smooth g the right side is strictly negative: if gq vanished identically, q would vanish on an open wall patch where g is nonzero. Together with U=0, zero extension/unique continuation would contradict the unit incoming plane. If F_{gq}=0, outgoing uniqueness gives gq=0. Normal zeros at isolated or other closed sets are retained; no pointwise division by q is used.

On a segment where q is nonzero, PW can also be written as the weighted phase derivative integral int g |q|^2 dot(arg q). This is not a pointwise sign. It neither prevents a q-zero crossing nor makes the winding of q globally fixed without the nonvanishing hypothesis. The source-event probe 004 illustrates that a point sensitivity can have real rank two while the linear correction cost is large. Its finite floating sums are discovery only and do not prove a nonlinear zero.

## Actual second-wall test: the positive radiation does not create a contradiction

Let u be a complete complex Dirichlet kernel field in A=Omega minus closure(D). On the outer and inner material walls put n=partial_nuOmega u and j=partial_nuD u. Along a truly locked real geometry path its Euler derivative v has

\[
 Lv=0,\qquad v|_\Sigma=-g n,\qquad v|_\Gamma=-h j.
\]

Applying the imaginary Green identity to v on the entire annulus (all kernels and both phases retained) gives

\[
 \int_\Sigma g\operatorname{Im}(\bar n\dot n)\,ds
 =\int_\Gamma h\operatorname{Im}(\bar j\dot j)\,ds.\tag{BAL}
\]

The material curvature terms are real in these products and cancel. The minus inner annular normal is essential. Kernel coefficient derivatives and a smooth gauge are already included in v; no arbitrary load has replaced n or j.

At a hypothetical genuinely varying exact same-data pair, n=q_Omega and j=q_D, so PW on each original obstacle converts BAL to equality of the squared norms of the two actual far-field shape derivatives. Their equality already follows from differentiating the same-data condition. Both nonnegative radiation terms survive; neither is zero merely because the shell equation is homogeneous. The same observation applies when one uses equality only to first order.

Therefore the attempted implication “strict exterior phase work plus a real annular kernel forces zero deformation” fails precisely by deleting the inner-wall phase work. It would reproduce an unpaid compensation argument. This diagnostic is frozen here; it is not a new exclusion, a cost contradiction, or an instruction to restart the already frozen R012 route. The finite source-event calculation is not evidence of a root.

General N2/X2, original U/B and all other open branches remain open. The only useful next input would have to constrain the two actual wall contributions beyond BAL, or pay a genuine event/counterpair; PW alone supplies neither. No additional author task is launched merely to restate this identity.
