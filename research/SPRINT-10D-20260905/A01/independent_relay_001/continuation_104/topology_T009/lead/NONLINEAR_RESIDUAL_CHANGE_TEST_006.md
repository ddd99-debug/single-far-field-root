# Complete nonlinear test of the radiation residual change

AUTHOR_RESEARCH / PREPARATION. This tests a proposed way to improve the actual source correction, not a new state or a general obstruction. The only attained positive-t states used are the old selected full zeros under the complete C095 premises. No regular selection of those states is assumed.

Fix such a state S, with complete isolated axial eigenspace dimension two, and restrict a trial chart to H=I. On this chart the actual trace F=M g lies in ker T*, by shell Green identity. The actual outer-material radiation defect is

    R=S_Phi F,  S_Phi=(I-Pi)(N_red-Lambda_out).

This S_Phi is not the state label S. N_red is the shell solution perpendicular to the ENTIRE shell kernel with boundary data (0,F). The full projected inverse is the outgoing single-layer response corrected to vanish on A:

    K_Phi r=Tr_B {V_B r-P_A[Tr_A V_B r]}.

With material normal nu_B and single-layer jump q_ext-q_int=-r, Green identity gives S_Phi K_Phi r=(I-Pi)r and K_Phi S_Phi F=F. The kernel of K_Phi is exactly ran T. These assertions concern compatible full Sobolev traces, not arbitrary shell Dirichlet data at resonance. They retain all hidden zero-trace eigenfunctions through the projection and its quotient. Author B supplies the full derivation in PROOF section 3.

Thus the complete nonlinear zero equations on the spectrum manifold are exactly equivalent, including at a nonzero trial residual:

    R(Phi,g)=0 iff F(Phi,g)=0.

The coefficients are actual geometry-dependent operators. Replacing R by S at the initial geometry applied to F at a new geometry is not this equation. Changing shell geometry changes both N_red and Pi and changes the true B exterior DtN.

To test a claimed second-order improvement, take a C2 trial curve through S within a protected H=I chart, with its actual source g(s). This is a trial curve of shells and sources, not an assumed C2 old zero branch. Use a smooth local trivialization of the varying compatible boundary spaces, with the true surface-area pullback and Gram projection. Such a calculation requires a preserved spectral contour and regularity of the reduced shell and forward exterior solves on this trial chart. Its derivatives are

    R'=S_Phi F'+S_Phi' F,
    R''=S_Phi F''+2 S_Phi' F'+S_Phi'' F.

At the base full zero, R'=S_Phi F'. If the first correction is a COMPLETE tangent F'=0, then R''=S_Phi F''. In particular any surviving full second-order compatibility is transported, not canceled, by the residual change. If only the high rows have been solved, F' is the actual two-row residual with its weighted constant; then 2 S_Phi' F' remains. It cannot be dropped because the projected spectral moments happen to vanish. All variations of the spectral frame, Gram matrix, exterior response, pullbacks and source are in these derivatives.

The same check at a finite source target is exact. At fixed attained walls, g_tau=(1-tau)q_z+tau p gives

    F(g_tau)=(tau-t)/(1-t) F(p),
    R(g_tau)=(tau-t)/(1-t) R(p).

The full seed degree-one response and protected old forward continuity give a nonvanishing old-local test for F(p), and likewise for the actual B-response R(p). Therefore neither tau=1 nor tau=1/2 acquires a small full residual by taking the attained old t to zero. The complete high trial has order-one centered size (A's source-specific tail test); small remaining core rows do not make its mixed source/shape nonlinear terms small.

FIRST UNSUPPORTED IMPLICATION: the bounded fixed-shell transmission inverse, together with three independent seed Hadamard directions, supplies an improved nonlinear source step on changed physical walls. The exact operator identities supply no such estimate. One would still have to bound the full real geometry correction for the actual source after all spectral feedback, then prove a lawful step and cumulative margins on newly attained states. This file neither proves that such a bound is impossible nor counts the residual equivalence as a new terminal bridge.

No new numerical or symbolic program was run for this test. Its evidence is an author derivation from the exact complete physical equations and the directed MATH-004 source distinction.
