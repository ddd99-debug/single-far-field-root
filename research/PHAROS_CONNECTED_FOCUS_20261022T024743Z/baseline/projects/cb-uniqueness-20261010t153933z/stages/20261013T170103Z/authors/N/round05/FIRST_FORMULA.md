# N05 actual phase-load to physical-source bridge — working equations

Execution backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit authorized.
Started 2026-10-13T20:11Z. This is one continuing derivation, not a new
accepted predecessor. The fixed N04 candidate is preserved unchanged.

Keep the original k,d,p, the two complete separated walls, and the complete
complex shell eigenspace E. All pairings in this round are LINEAR FIRST.
Let K send an inner H^(1/2) trace to its OUTGOING Dirichlet solution on
the whole shell, P=trace_+ K, and J be the positive Yukawa layer on Gamma+.
Write Lambda_j^+ for the outgoing layer trace and Lambda_j^- for its dual
adjoint. B=J^-1(Lambda_+^- -P Lambda_-^- P^dagger) and T=G_+ J.

The load space is F=(H^1(Omega))', with sesquilinear action F(h).
Its fixed global extension is F_tilde(phi)=F(phi|Omega), in H^-1(R^3).
This retains boundary functionals. Interior H^-1(Omega) is a different
space. Put W_F=Phi^+*F_tilde, so L W_F=-F_tilde.

For a complete zero-wall w with Lw=-a F in the interior, define its weak
conormals using the specified FULL F. Then

    q_w=P^dagger r_w+a K^dagger F,
    w_tilde=a W_F+S_+^+r_w-S_-^+q_w,
    B* r_w=a D F,
    D F=J^-1(P Lambda_-^+ K^dagger F-trace_+ W_F).

The candidate adjoint is a function on the shell:

    Z_z=D^dagger z=K Lambda_-^- P^dagger z-S_+^- z,
    (D F,z)_J=F(Z_z).

The full incoming layer identity, derived from complete conormals rather
than from a resonant trace equation, gives

    Z_(T*g)=-U_-[g],
    (T D F)(d)=-F(U_-[delta_d]).

Under the original matching hypothesis e=U_-[delta_d]|Omega lies in E.
For the canonical phase separator F_sep(h)=integral psi w_phase bar(h),

    F_sep(e)=0, F_sep(p)=delta_A^2>0,
    (T D F_sep)(d)=0,
    F_sep(s_-[p])=-delta_A^2.

Thus the corrected source test evaluates the total field. The scattered
term is the whole missing difference, not an error to be dropped.

Two additional consumers under direct reconstruction:

* For odd |m|>=3, a_m=m^2-1 and the ACTUAL phase loads satisfy
  a_m F_tilde_m=mu_m-L V_tilde_m. Both conormal L2 norms of mu_m are
  uniform in m. This yields |m| ||F_tilde_m||_(H^-1(R3))->sqrt(E2),
  while a_m D F_m=B* r_m and a_m K^dagger F_m=q_m-P^dagger r_m.
  Consequently both full boundary images are O(m^-2), keeping a_m.
* The smooth radial bulks have zero COMPLETE Cauchy data and their
  complementary layers have the unchanged q,r. Their volume forcings
  appear to satisfy D F_bulk=D F_layer=0 exactly, although the full-space
  limits retain the nonzero wall source mu=q delta_- -r delta_+.

A materially different test will use the outgoing forced field
v_F=W_F-w_-^+[trace_-W_F] in the complete G_-, and its FF4 far field A_F.
Full Green pairing with the SAME original p+s should give

    F(U_-[p])=A_F(d)-i alpha (A_F,F_far), alpha=k/(8pi^2).

Every sign, domain and source term above is to be reconstructed in the
whole proof. General N, X, CB and SC remain OPEN.
