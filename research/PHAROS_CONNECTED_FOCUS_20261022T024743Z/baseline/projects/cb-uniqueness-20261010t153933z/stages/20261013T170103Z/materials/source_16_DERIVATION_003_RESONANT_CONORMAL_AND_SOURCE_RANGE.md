# I-003: Conormal signs and the exact original-source range condition

Author I; same J-U001 and fixed k,d,p. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. This is an interface analysis of A32 Sections 4,8,9 and B33 Sections 2,4, not an assumption that their exact cosine hypotheses hold for a general pair.

## 1. A complete filled correction necessarily changes its boundary source

Let O be any one of the bounded filled sets of I-002. Let A be its variational Dirichlet Laplacian, L_O=k^2-A, Pi the whole k^2 eigenspace projection and Q=1-Pi. For f in L^2(O), write f_0=Pi f, f_perp=Qf, and z=(L_O|ran Q)^(-1)f_perp. The inverse is used only on the full complement, with the fixed actual gap; no uniform gap or positive sign is asserted. Set

    N_z(phi)=integral_O [f_perp phi+grad z.grad phi-k^2 z phi].

This bilinear functional vanishes on H_0^1(O) by the weak equation. It is thus the entire conormal functional on H^1/H_0^1. For a smooth patch it is integral phi partial_n z, where n is the outward normal of O.

For every ambient smooth compact test phi, integration by parts using z in H_0^1 gives

    <L z_ext,phi>=integral_O z Lphi
                 =integral_O f_perp phi-N_z(phi).       (1.1)

This sign is consistent with the own-exterior extension in I-001: on an own wall the outward normal of the fluid is -nu, so -partial_n U=+q. On a filled patch whose outward normal is nu_2, the inserted source is instead -partial_nu2 z. It is the same integration convention, not a different physical normal.

If w solves Lw=f on O, with any smooth actual trace, replacing w by w-z removes f_perp in the interior but adds +N_z to its zero-extension equation. It retains f_0. If a further lift ell is subtracted with Lell=f_0 and the nonzero trace of w, that operation also changes the original Dirichlet boundary data. Removing bulk forcing alone therefore does not preserve the original gluing conditions.

The exact commutator sign may be checked without a simple eigenvalue. For u in ker L_O, coordinate multiplication t=d.x preserves the variational operator domain and L_O(tu)=2u_t. Self-adjointness against every resonant vector gives Pi u_t=0 and

    R u_t=(1/2)Q(tu).

Similarly L_O(t^2u)=2u+4tu_t and pairing with u gives <u,tu_t>=-||u||^2/2 as a complex equality. Since the inner product is conjugate-linear in its first slot,

    <u_t,Ru_t>=-||u||^2/4.                             (1.2)

Thus reduced-resolvent positivity fails even on this actual derivative direction. This is a direct internal sign test, not construction of a physical counterexample. A32's more specific value Im N_z(conj(v))=(gamma_0-1)kP+O(sP) requires its exact supported polynomial test and cosine/least-jet entrance; (1.1)–(1.2) do not.

## 2. What the finite Gram formula does and does not solve

Fix a sphere S_R strictly enclosing both original materials. For a distinct pair, at least one filled O_j is nonempty. Let H_joint be the complex vector space of pairs (w_1,w_2) that solve Helmholtz smoothly on their own truncated exteriors, vanish on their entire own walls, and have equal value and radial derivative on S_R. No incident wave is assigned to these mathematical pairs.

Cauchy uniqueness from the enclosing sphere gives equality on the accessible common region. The I-002 distance-cutoff argument therefore sends each pair's restriction to a nonempty O_j into the full k^2 Dirichlet eigenspace there. This restriction is injective: if that restriction is zero, continuation on its connected own exterior kills w_j; the equal sphere Cauchy data then kill the other field. Since the full eigenspace has finite multiplicity, H_joint is finite dimensional. This does not require a finite number of discrepancy cells.

Choose any basis Psi_a, a=1,...,m, and write u_a,t_a for its common outer value and radial derivative. Let Lambda_out be the complete outgoing sphere DtN, with radial outward normal, and set

    b_a=t_a-Lambda_out u_a,
    b_p=(partial_r-Lambda_out)p|S_R,
    Bc=sum_a c_a b_a,
    G_ab=integral_SR conj(b_a)b_b,  g_a=integral_SR conj(b_a)b_p.

B is injective. If Bc=0, glue the common outer trace to its outgoing sphere solution. Its radial derivative matches exactly, producing an outgoing homogeneous zero-wall solution on each full own exterior. Original exterior uniqueness gives that solution zero, and hence c=0. Thus G is positive definite for m>0. This is an abstract finite-dimensional property of the complete joint space, not a measured or computed new inverse.

The projected coefficient formula in A32 (9.5) is

    c_*=G^(-1)g.

Its exact remaining residual is

    rho_p=b_p-Bc_*,  B^*rho_p=0,
    ||rho_p||^2=||b_p||^2-g^*G^(-1)g.                 (2.1)

When m=0, define rho_p=b_p and omit G. A hypothetical actual equal pair gives rho_p=0. Conversely rho_p=0 is precisely the original-source compatibility: glue the common trace u=sum c_*u_a to

    U_ext=p+outgoing_solution_with_trace(u-p).

The outside radial derivative is Lambda_out u+b_p=t, by Bc_*=b_p, so both Cauchy data match. Each field is then an actual coefficient-one-p, zero-entire-wall exterior solution. This proves the equivalence, retaining the complete outgoing operator and every angular mode.

Positive definiteness of G does not imply rho_p=0 or rho_p!=0. It only solves the normal equations. The first missing uniqueness arrow in this representation is a strict lower bound

    ||b_p||^2-g^*G^(-1)g>0

for every distinct lawful CB geometry. No value of this residual or such lower bound has been computed here; it is not a near-root, search proposal or fabricated existence certificate.

## 3. Connection with the source/current differences

All stress, modulation and conormal formulas in I-001/I-002 are evaluated at the hypothetical actual coefficient c_p for which rho_p=0. They are not additional freely selectable constraints on an arbitrary projection c_*. The common-E cancellation removes the same source term from both identities, so it cannot by itself prove the strictly positive residual required in (2.1).

The single first open arrow remains the independent actual-source exclusion recorded in I-002. Equation (2.1) merely expresses it in exact source-range coordinates; it is not a second route claimed solved. A complete spectral or Gram representation by itself leaves the original problem intact.

## Dependencies, limits and reproduction

Dependencies: the fixed original source problem; smooth own-wall regularity and connected own exteriors; the full filled-domain entrance proved in I-002; variational compact-resolvent/spectral facts with all multiplicities; complete outgoing sphere uniqueness and continuation. These are the explicit hypotheses of the cited portions of A32/B33; the unused cosine collar is not imported here. Their primary functional-analytic references and unread source-provenance limitations are in the ledger.

Reproduce (1.1) using the weak equation, (1.2) with t and t^2 multipliers, and (2.1) by orthogonal projection in the finite span of the complete b_a. No field in an opponent's solid, no discarded resonance, no finite angular truncation and no extra illumination enters any step. No global CB coverage or final audit is claimed.

Verdict: CHECKPOINT.
