# N08 — first actual-source formula

2026-10-14, stage20261014T075449Z; worker stage11r2n. PHAROS.
AUTHOR_UNVERIFIED. No fact_submit authority; no new accepted result.

Keep exactly the original nested physical setting and canonical source
of accepted ddd197d425ff2446. Write g=p-e_a, psi_a=g-phi_a(theta),
f_a=a psi_a, and Lv_a=-f_a with the complete outgoing zero-inner-wall
condition. All of E is retained in e_a.

On an ACTUAL compact regular rank-two interior zero arc C, let s be
arclength and y its orthonormal normal coordinates. Put
D(s)=d_y(Re U,Im U)(s,0), G=D^T D, u(theta)=(cos theta,sin theta)^T,
and b_phi=integral_0^(2pi) phi_a(theta)u(theta)dtheta in C^2.
The candidate proved in the accompanying whole object is the UNIFORM
stronger version of MAIN23's proposed little-o expansion:

    v_a(s,y)-v_a(s,0)
      =[ |det D(s)| D(s)^(-1)b_phi dot y /(2pi) ] log|y| + O(|y|).

The arc trace is also smooth in s. Neither claim is a general H1
codimension-two trace theorem. Both use the special ACTUAL source.

The final whole proof additionally proves, on the punctured tube,

    grad v_a=N(s)[|det D(s)|D(s)^(-1)b_phi/(2pi)]log|y|+O(1).

Thus b_phi=0 is precisely the bounded-gradient condition near this
regular arc. C1 regularity through the arc is not assumed or asserted.

The mechanism is to use (s,Re U,Im U) as local coordinates BEFORE
linearizing. For each base point the physical source measure becomes

    f_a(Psi_s(t,y)) det(dPsi_s)
       =F_s(arg y)/|y| + O(|(t,y)|/|y|),
    Psi_s(t,y)=gamma(s)+tT(s)+N(s)y+O(|(t,y)|^2),
    F_s(varphi)=det(G)/|D v(varphi)|^3
                    [g(gamma(s))-phi_a(arg(D v(varphi)))].

Here U(Psi_s(t,y))=D(s)y EXACTLY. The bounded phase function has not
been differentiated or given a pointwise Taylor remainder. Near-field
potential increments are O(|y|); far-field kernel and geometric errors
have an integrable gradient. The single logarithmic term is the first
normal moment, integral F_s v=-|det D|D^(-1)b_phi. The outgoing
correction is retained and is smooth on this separated compact tube.

The actual canonical comparison is already more specific than an
unspecified phase moment. With theta_*(mu dx)=kappa dtheta, mu=rho a,
and ALL phase fibers included,

    b_phi=integral (m_g/lambda)u dtheta
         =kappa^(-1) integral_Omega mu(p-e_a)u(theta)dx.

The second equality uses BOTH F_a(U)=0 and F_a(conjugate U)=0;
it does not remove e_a. For B_l(x)=integral Phi_k(x-y)mu(y)u_l(theta(y))dy,

    kappa b_phi,l
      =integral_Gamma+ r B_l - integral_Omega mu e_a u_l
      =integral_Gamma- q B_l + integral_Omega mu(U-e_a)u_l.

These identities will be compared with the complete curve-trace Green
functional and the entire-E local minimum, including its trace-invisible
positive block. The coefficient itself does not force that trace to be
zero or nonzero and does not obstruct finite rho-quotient energy.
The completed comparison is in STATEMENT (C1)--(D4) and PROOF §§6--10;
the exact same-source near/far split is (8.0)--(8.0a).
No physical example, regular-arc existence, nonradiation, opposite
inner return, or N/X/CB/SC exclusion is asserted.
