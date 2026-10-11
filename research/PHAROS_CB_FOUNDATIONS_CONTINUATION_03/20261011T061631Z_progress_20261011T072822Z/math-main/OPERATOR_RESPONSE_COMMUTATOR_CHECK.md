# Operator check: incidence derivative closure does not transfer an annihilator to a physical total field

STATUS: UNVERIFIED_DERIVATION / NO_NEW_FACT / no novelty claim.
This supplements MAIN_01, preserving its correctly displayed boundary correction. It is a scope check, not a proposal to repeat MATH003.

Let G be the actual connected exterior of a nonempty bounded smooth obstacle D, and let U_f=f+u_f^s be the sound-soft response to an entire Helmholtz incident field f. Write R(f)=U_f for this linear response map. For a nonzero real constant vector b, define the commutator
    C_b f = partial_b R(f) - R(partial_b f).
Its incident parts cancel, so C_b f is outgoing. On the complete original wall,
    C_b f|Gamma = (b.nu) partial_nu U_f.                       (1)
Thus even if a finite incident space I is invariant under all Cartesian derivatives, and a polynomial Q annihilates I, this supplies Q(partial)f=0 only. It does not supply Q(partial)U_f=0. The latter also contains the iterated commutators C_b. In MAIN_01 notation C_b f=-r_b.

For a nonzero actual U_f, C_b f cannot vanish identically. Indeed a linear height b.x reaches its maximum on the compact smooth boundary, where its tangential derivative is zero and hence |b.nu|=|b|. Continuity gives an open wall patch where b.nu is nonzero. If C_b f=0, (1) gives both U_f=0 and partial_nu U_f=0 on that patch. Local boundary Cauchy uniqueness for the constant-coefficient Helmholtz equation (zero extension and interior unique continuation) gives U_f=0 on connected G, a contradiction. This uses the original exterior, not hidden-fluid equality and not a shell inverse.

For the actual single plane f=p_d, its one-dimensional span already is invariant under every partial_b, and
    partial_b R(p_d) - i k(b.d)R(p_d)=C_b p_d
is a nonzero outgoing solution. No incidence-space finite-dimensional argument by itself can suppress this correction. General CB uniqueness is not refuted by this diagnostic: a single-obstacle response is a valid logical test of the proposed transfer implication, not a target counterpair construction.

Accordingly a candidate using the constant-coefficient source consumer must prove a differential relation on the actual total field in an actual open fluid box, or prove cancellation of ALL response commutators. Merely producing an annihilator of I=P(E_ent) is insufficient even after incidence derivative closure has been paid.

Dependencies if promoted: physical exterior existence/uniqueness and boundary Cauchy uniqueness at an arbitrary smooth open patch, retaining exact scope. This advice does not have a native fact_id and is not an independent formal review.
