# B007 — hostile scope tests of the radiation-phase screens

The construct-counterexamples/direct-proving procedures are used locally; known denied memory/search calls are not retried. These tests protect the exact applicability boundary. They do not create a second scattering experiment or change p.

## 1. The phase test cannot be weakened to a zero wall

For an actual field U_A[p] and the exact comparator V=p, the identity Im(U conjugate(V))=0 holds on ALL of partial A merely because U=0 there. Nevertheless U is not V: p never vanishes, so the actual scattered field is nonzero. Therefore the B005 open-fluid-patch hypothesis cannot be replaced by complete wall phase equality. In particular neither B004 nor B005, by itself, classifies the phase of q_B[p] just from its boundary values. Inferring such a classification would be the first false extension.

## 2. The unrestricted weighted complex factor does not meet B005's core hypothesis

The lead's U=H Z with H=(r-a)(b-r) and unrestricted smooth complex Z satisfies

    H(Delta+k^2)Z+2 grad H.grad Z+(Delta H)Z=0.

This is NOT (Delta+k^2)Z=0. Nor is there a proved continuation of Z to the containing-sphere exterior with coefficient-one plane plus outgoing remainder. Thus B005 does not force H=1 for this unrestricted weighted factor. Applying it would silently replace the actual weighted equation by a different free equation.

For A003 the globally defined U_sigma itself already has the right original-plane/outgoing structure. A subsequent real-envelope modification by an exact source correction would be exteriorly trivial by B006. A wholly phase-changing choice of sigma is not excluded. These are different hypotheses, and no successful actual two-wall field has been obtained or ruled out by conflating them.

## 3. The compact smooth source class can realize an actual complete first wall

This is a scope countertest, not a proposed return to sphere research. It prevents a false claim that the very smooth compact-source representation in A003 is impossible for a physical sound-soft response.

Take an actual centered sound-soft sphere of radius a>0 for the SAME original k,d. Its outgoing field has the complete spherical expansion

    s_a(r,omega)=-sum_{l>=0}(2l+1)i^l
          [j_l(ka)/h_l^(1)(ka)]h_l^(1)(kr)P_l(d.omega).

This defines a mathematical continuation on r>0, not a physical field in the original ball. For every compact annulus r0<=r<=R its all-order tail converges normally: the standard defining Bessel series give, for large l and fixed positive radial bounds,

    |j_l(ka)/h_l^(1)(ka) * h_l^(1)(kr)|
       <= C (a/r) (k a^2/r)^l/(2l+1)!!.

The same bound times a fixed polynomial in l controls each fixed derivative. The factorial denominator dominates every fixed geometric factor, so all degrees and derivatives converge there. Each finite low order is regular because h_l^(1)(ka)!=0 on the positive real axis by the real Bessel Wronskian. This is the all-mode continuation already used in the precisely scoped C098 sphere proof, not a new sphere-exclusion claim.

Choose 0<rho0<rho<a and a smooth radial cutoff chi equal zero near r<=rho0 and one near r>=rho. Define the GLOBAL smooth outgoing field s_tilde=chi s_a (zero in its central neighborhood) and the smooth compact source

    sigma=-(Delta+k^2)s_tilde.

Its support is a compact annulus strictly inside B_rho. Since Phi_k*sigma has the same inhomogeneous equation, their difference is an entire outgoing Helmholtz solution and hence zero by the fixed-sphere Green/Rellich argument. Thus

    s_tilde=Phi_k*sigma,

and outside B_rho it equals the exact actual s_a. Put h1=Im(exp(-ik d.x)sigma), h2=-Re(exp(-ik d.x)sigma). They are real smooth compact densities and give A003's source after restoring its normalized coordinates. This retains arbitrary small positive source clearance and the coefficient-one p.

The first sphere wall is EXACT, with all angular tails; no floats, source fitting or approximate realization is used. This countertest provides no second zero wall and is not a CB/SC pair. It only confirms why B006 must leave phase-changing compact sources available.

## 4. First open implication retained

For the jointly unknown unrestricted A003 h1,h2,a,b, neither a rational demodulated phase law nor a phase-preserving correction is necessary. The first open implication remains the existence/exclusion of a phase-changing actual compact-source field with TWO distinct full smooth radial zero walls, positive source clearance, positive wall gap and the original unit plane. The source kernel and phase screens do not settle it.

Classification: B004/B005 are candidate nonlocal source-specific mechanisms; B006–B007 test their actual scope on A003. There is no attained full matching state, new geometric uniqueness family, controlled nearroot or terminal result.
