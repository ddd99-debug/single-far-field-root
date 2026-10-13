# D1 frontier — 2026-10-13T03:15 UTC

**Scope and status.** Original arbitrary smooth CB pair, fixed k,d and unit p; equal full far fields assumed for contradiction. All complete walls, overlap and hidden common-fluid fields remain present. Helper candidates only; no fact_submit.

**Actual test and first elimination.** With W_j=1_{G_j}U_j, V=W_1-W_2 and mu=q_1 delta_Gamma1-q_2 delta_Gamma2=LV, choose

    psi=Phi_k*conjugate(V),   Lpsi=-conjugate(V).
    <mu,psi>=-integral |V|^2.                         (F1)

This test sees the entire actual compact difference field, including hidden-fluid differences. Any globally homogeneous correction h leaves this pairing unchanged: <mu,h>=0. Thus adding homogeneous waves cannot turn (F1) into an annihilator unless V was already zero.

**Full-layer dual rows, keeping the coefficient-one plane.** Put S_jq=Phi_k*(q delta_Gammaj), and choose a bounded open O contained in the common unbounded fluid. The complete system is

    S_1q_1=p in D_1,   S_2q_2=p in D_2,
    S_1q_1-S_2q_2=0 in O.                            (F2)

The first two whole-interior equations identify the physical densities, including at every interior resonance; the third gives matching by continuation/Rellich. For volume tests f_j compactly supported in D_j and g compactly supported in O, set Rf=Phi_k*f. Exact elimination is

    <q_1,(R(f_1+g))|Gamma1>
     +<q_2,(R(f_2-g))|Gamma2>
       = integral p(f_1+f_2).                       (F3)

A concrete desired dual test must therefore solve BOTH complete equations

    R(f_1+g)|Gamma1=0,   R(f_2-g)|Gamma2=0           (F4)

and have integral p(f_1+f_2) != 0. No such triple has been constructed. The obvious compact-potential choices f_j=L eta_j, g=0 annihilate p as well.

**First unpaid arrow.** Convert the forced actual-field test (F1) into a triple satisfying (F4) without restoring its mass as a plane/source compensation term. The sign in (F1) is not a proof of vanishing. Neither homogeneous nonradiation nor a formal Hahn–Banach separation pays this arrow.

**Next concrete derivation.** Eliminate a forced Dirichlet correction on each whole original obstacle. Track its far-field plane pairing and the exact resonant compatibility obstruction; do not invert a resonant interior first-kind layer or delete any hidden field.
