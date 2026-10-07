# Downstream actual-field and geometry transfer tests

AUTHOR_ONLY. This file is outside req1 and the proposed req2b. It is not covered by either report, and no separate consequential acceptance is claimed for its additional assertions. It records executed tests and exact unsupported transfers.

## 1. Actual target motions do not preserve the finite separated head

Fix ANY one of the actual positive-epsilon fields U for E_a union C_epsilon, or the more general common background of S(A). Its artificial target xi=b is strictly in the fluid. Put G(omega)=partial_xi U(X(b,omega)). This G is not identically zero. Indeed if it were, the full angular coefficients would satisfy r_j(a)=0,r'_j(b)=0. The same integration in A section3 has zero boundary term with these mixed endpoint data, so all Lambda_j>q^2 b^2 vanish. A sections4's finite radial continuation and physical plane contradiction then apply unchanged. This argument uses the actual full field and a genuine whole derivative trace, not a freely prescribed load.

For any finite set I of angular indices let V_I be their complex span, with cardinality n. The functions eta^j G, j=0,...,2n, are linearly independent over the real numbers. For if a real polynomial in eta times G vanished, on an open sphere patch where G is nonzero the polynomial would vanish. Eta takes an interval of values on an open patch; a real polynomial zero on that interval is identically zero. The real equations projecting fG onto V_I impose at most2n real constraints on the2n+1 coefficients of a real polynomial f of degree<=2n. There is therefore a nonzero real polynomial f with the ENTIRE projected head zero while fG is nonzero. For small real t the graph xi=b+t f(omega) is a real analytic embedded target, still separated from both the actual inner obstacle and C. Taylor differentiation of the ACTUAL trace gives

 d/dt U(X(b+t f(omega),omega)) at0=f(omega)G(omega).

Thus genuine real target motions have nonzero derivative content outside any chosen finite angular head, even with the head identically zero. This does not make their traces zero: the original residual is already positive, the field was held fixed, and no second-wall correction was solved. It specifically defeats exporting the separate conditions r_j(b)=0 to a moving nonconfocal wall. No arbitrary-load obstruction or actual source singularity is being inferred.

The analogous auxiliary test is immediate for the excited v_0=R(xi)Y_0: its target-motion derivative is R'(b)fY_0, with R'(b) nonzero, and has the same unrestricted high-mode phenomenon. That auxiliary calculation alone would not have tested an original plane field; the preceding actual-field argument supplies that distinction.

## 2. The resonant estimate depends on the REAL full collar

The proposed G proof exploits a complete geometric inclusion, not positivity of an eigenvalue's imaginary part. Its inner spectral shift is a full Hermitian boundary-normal Gram form on the entire resonant eigenspace. All entries are actual normal derivatives on the whole outer cavity boundary. If a combination has zero Gram norm, both its value and normal derivative vanish there and Cauchy continuation makes the combination zero. No pointwise division at an axis or selected-mode nonvanishing is used.

Test a genuine geometry change: replace the fixed h by h_epsilon=h-a_0 epsilon^2, retaining ell and the same formula for the solid with h_epsilon. Choose a_0>1/[2(ell-h)]. These positive-epsilon sets are still analytic shielding obstacles for all sufficiently small epsilon and remain separated from a fixed inner K strictly inside E_h. But at the SOUTH-axis point xi=h, eta=-1, their defining function is

 2(h-h_epsilon)(ell-h)=2a_0(ell-h)epsilon^2>epsilon^2.

That point, formerly on the fixed cavity boundary, is now in the actual solid. Thus the fixed cavity Omega=E_h minus closure(K) is not even included in the fluid, and G1's constant-recovery/full-collar step cannot be used with the old Omega. In coordinates based on h_epsilon there is a collar, but the limiting cavity eigenvalue itself is now epsilon-dependent; the uniform sign of the total order-epsilon^2 detuning from the ORIGINAL fixed k has not been established. No amplitude or stationary point is concluded from this countertest.

For the exact fixed confocal target walls of S(A), changing the common outside obstacle in this way still cannot give an attained endpoint: S(A)'s proof allows arbitrary such common C. A substantive attempted repair therefore needs a nonconfocal wall change as well as any resonance tuning. A scalar eigenvalue match, even if obtained, would still not impose the whole complex target trace.

## 3. Sources and first unresolved physical implication

For each actual positive-epsilon zero extension u, distributionally (Delta+k^2)u=partial_(nu_D) U delta_(partial D), with nu_D directed from the solid into the fluid; the plane has not been subtracted in this identity. In G the inner and outer cutoff equations are posed on Dirichlet spaces with test functions zero on those original walls. Their volume commutators are retained. They are not assertions that this original surface distribution vanishes. Artificial cutoffs are constant near their artificial end surfaces, so no omitted cut-interface distribution is present in those variational products.

The construction remains local in the design variables but global in the actual physical field. Neither exact nonconfocal normal trace compatibility nor an attained whole second zero wall has been supplied. The first open original construction arrow is a distinct admissible second WHOLE zero boundary for a complete outgoing original-plane field beyond the excluded fixed-confocal design. It is not a conditional limiting sequence, arbitrary residual, or disappearance of signed sources.
