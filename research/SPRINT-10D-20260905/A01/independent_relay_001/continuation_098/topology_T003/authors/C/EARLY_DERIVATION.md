# Author C first source-specific checkpoint

RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra; fork none; backend UNKNOWN.
Author derivation only. No verifier or other author output consulted.

Write t=kr and K=40. The Legendre coefficients of the dimensionless outer
normal derivative Q(mu)=partial_t U(K,mu) are exactly

    q_l=-(2l+1)i^(l+1)/(K^2 h_l^(1)(K)).

This follows by differentiating the full input series and using
j_l y_l'-j_l' y_l=1/K^2. The derivative convergence on punctured compact
annuli follows from the explicit bounds in the frozen source proof;
no omitted mode is being called zero.

The two explicit functions h0=-i exp(iK)/K and
h1=-exp(iK)(1+i/K)/K give

    q1/q0=-3/(1+i/K)=(-4800+120i)/1601,
    Im(q1 conjugate(q0))=3/[K(K^2+1)]=3/64040 > 0.

Thus the actual K40 field cannot have a constant complex phase on ANY
open subset of punctured space: a real linear relation between Re U and
Im U would propagate analytically to the outer sphere and force q0,q1
to have a common phase, contrary to this exact determinant. The physical
normal derivative has an additional k, so its determinant is k^2 times
the displayed one.

If an inner complete wall exists, the two real components restricted to
B_R minus closure(E) are linearly independent axisymmetric Dirichlet
eigenfunctions at k^2. Multiplicity at least two is therefore necessary.
This is NOT an exclusion because such multiplicity was not ruled out,
and it does not silently assume a simple spectrum. It is an explicit
actual-source check against a fixed-phase or single-real-mode shortcut.

Historical gate at this checkpoint: the native theorem query returned
no relevant sphere-versus-arbitrary-obstacle theorem. The indexed full
PDF route for Liu-Zhang (2017) redirects to the publisher abstract page;
the abstract is about impedance, and cannot be imported into Dirichlet.
Exact statement/proof retrieval is continuing. No statement from an
unread proof has been used.

Physical matching check: if E is a smooth embedded ball interior with
0 in E and closure(E) compact in B_R, its whole exterior avoids 0.
The continued U there has unchanged coefficient-one plane incidence,
outgoing scattered remainder and zero trace on the complete wall.
Outgoing exterior uniqueness identifies it with the actual U_E.
The reverse implication follows from Rellich outside B_R and analytic
continuation in connected exterior(E). This argument does not evaluate
the physical sphere field in sphere material: it uses its separately
constructed mathematical continuation.

First open arrow: exclude or construct a nonspherical complete common
zero wall of this specific complex field. The phase determinant alone
does not accomplish that arrow.
