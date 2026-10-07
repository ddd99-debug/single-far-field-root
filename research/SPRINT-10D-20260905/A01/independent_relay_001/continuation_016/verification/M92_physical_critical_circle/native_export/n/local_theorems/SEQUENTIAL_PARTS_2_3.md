# Independent sequential audit of Parts 2 and 3

RH_MODE: AUDIT_RH. Allowed evidence: the user-supplied complete packet, the three verification skills, fresh reasoning, and primary-source checks delegated to the root verifier. Requested model configuration is gpt-6-astra / ultra; effective backend is unverified. This report does not rely on any earlier verdict and does not certify Part 1 or the floating physical phase diagnostic.

## Extracted hypotheses and exact scope

Part 2 general assertion assumes a smooth one-sided embedded boundary patch, a complex smooth Helmholtz solution up to that side, identically zero boundary trace, a smooth curve on which the normal trace q vanishes, a unit surface direction transverse to that curve, nonzero transverse derivative c at p, and nonzero Im(Delta_Sigma q/c) at p. Its conclusion is local absence of all exterior zeros, except the original boundary. The spherical assertion assumes a>0, k>0, an interior latitude, axisymmetry, q(mu0)=0, q'(mu0) nonzero, and nonzero Im(q''/q'). It also gives the necessary second derivative of any C2 real zero graph. Neither assertion claims a physical critical circle or a same-far-field pair.

Part 3 fixes outgoing h^(1), k=1, common global polar axes, positive source and target radii, and R>a_i+a_j. It asserts the expansion in every target degree for each fixed source degree, its trace normalization, compact convergence and the stated derivative exchanges, parity under source reversal, and exact finite coefficient construction. It deliberately does not exchange an infinite sum over source degrees.

## Part 2, Section 0: general smooth boundary

1. Surface Fermi coordinates exist after shrinking around the regular curve point. Their s-direction at s=0 is the chosen unit transverse direction, up to the explicitly allowed sign. The normal tubular map is a smooth coordinate chart for sufficiently small nonnegative t.
2. In these coordinates the metric is block diagonal with g_tt=1 and g_ti=0. The coordinate divergence formula therefore gives Delta=partial_t^2+H_t partial_t+Delta_(Sigma_t), with H_t=partial_t log J_t. All its tangential coefficients are real and smooth.
3. The zero boundary trace has all tangential derivatives zero. Restricting the PDE gives U_tt=-H_0 q. Differentiating before restricting gives U_ttt=-H'_0 q-H_0 U_tt-Delta_Sigma q-k^2 q. The derivative of the tangential operator acting on the zero trace is zero. Substitution gives exactly (G1).
4. The quotient F=U/t extends smoothly by integrating U_t along the normal segment. The function c(z)=q_s(0,z) stays nonzero on a sufficiently small curve interval. Dividing by c(z) is an algebraic operation on the zero equation and does not alter any illumination assumption.
5. At t=s=0, Re(F/c)=0, its s derivative is 1, and its t derivative is zero because U_tt is proportional to q. The real parameter implicit function theorem applies with parameters (t,z), yielding all nearby zeros of Re(F/c) as s=psi(t,z). Its boundary values and first t derivative are zero for every z in the smaller interval. Smooth extension to negative t, if used, requires no PDE extension.
6. Thus psi=alpha(z)t^2+O(t^3), with real alpha and a uniform remainder after restricting z to a compact smaller interval. q(psi,z)=c(z)alpha(z)t^2+O(t^3). In the F Taylor expansion, the order-t coefficient times q becomes order t^3; the real coefficient multiplying q in U_ttt contributes only higher order. This proves (G2) with the stated sign and factor 1/6.
7. On the real-zero graph, the imaginary coefficient is -Im(Delta_Sigma q/(6c)), independent of alpha. Its nonzero value at p persists uniformly on a smaller z interval. The uniform Taylor remainder is dominated by its t^2 leading term for all sufficiently small t>0. Any complex zero would lie on this graph and is excluded. Shrinking to a coordinate product gives exactly the claimed local absence of all exterior zeros, not merely an exclusion of a class of graphs.
8. Reversing the unit transverse direction sends c to -c, reversing the phase quantity's sign and preserving nonvanishing. No analyticity or symmetry was used. The cases of real phase ratio, vanishing transverse derivative, or an unexposed wall entirely on the other side are not settled.

No critical error or gap found in this section.

## Part 2, Sections 1 and 2: spherical expansion and every possible zero

1. The vanishing spherical trace gives all mu derivatives zero at r=a. The PDE yields U_rr=-2q/a. Differentiating the coefficients 2/r and r^-2 before restricting gives U_rrr=(6/a^2-k^2)q-L_mu q/a^2. This agrees with the general formula, since H_t=2/(a+t) and Delta_Sigma=a^-2 L_mu on axisymmetric functions.
2. The integral extension of U/t and its Taylor expansion (1) have the correct coefficients 1, -1/a, and 1/6. Smoothness up to the exterior side is enough for uniform local Taylor remainders and for the real implicit function theorem after an arbitrary smooth extension.
3. Division by c=q'(mu0) gives A_mu=1 and A_t=0. The real implicit function theorem represents every possible complex zero inside its neighborhood by mu=psi(t). It gives psi'(0)=0, not an unsupported assumption about a hypothetical zero wall.
4. Substitution of psi=mu0+alpha t^2+O(t^3) into (1) yields (2). Setting the real part to zero gives alpha=Re(L_mu q/(6a^2c)); the imaginary part is the negative of the imaginary phase ratio times t^2, plus O(t^3).
5. The identity Im(L_mu q/c)=(1-mu0^2)Im(q''/q') uses only that mu0 is real and interior, so 1-mu0^2>0 and -2mu0 is real. It transfers the asserted nonvanishing exactly.
6. The nonzero imaginary coefficient excludes every zero in a smaller product neighborhood. Axisymmetry makes the local meridional statement uniform around the latitude.
7. If a merely C2 zero graph is supplied, it must equal the smooth IFT graph for positive t and hence has the same one-sided derivatives at zero. The full complex expansion forces mu''(0)/2=L_mu q/(6a^2q'), which must be real. No unwarranted third derivative of the originally supplied graph is needed.

No critical error or gap found in these sections.

## Part 2, Section 3: auxiliary annular example

1. The radial Wronskian W(j_l,y_l)=r^-2 gives w_l(1)=0 and w_l'(1)=1 with the stated order of the two terms. The radial ODE is preserved by the real linear combination defining w_l.
2. Each w_l(r)P_l(mu) solves the axisymmetric three-dimensional equation at k=1. The finite sum is analytic on r>0 as a spatial function away from the origin, including at the polar axes, and in particular on an annulus about r=1.
3. The displayed Legendre identities give q=mu+i mu^2, so q(0)=0, q'(0)=1, q''(0)=2i. Tangential derivatives vanish with the trace, so the spatial gradient vanishes on the whole equator. The theorem just proved excludes other nearby exterior zeros.
4. The field is an auxiliary annular solution; no outgoing-plus-coefficient-one-plane-wave assertion is made. It is an exact counterexample to the unqualified implication from a critical circle to an additional local zero wall.

No critical error or gap found. Section 4's floating diagnostic and radius continuation are explicitly not certified here; they are not dependencies of any proved conclusion.

## Part 3, Section 1: exact normalizations and elementary identities

1. The finite Hankel coefficient formula gives h_0=-i e^(ir)/r and h_1=-e^(ir)(1+i/r)/r with the outgoing convention. The two displayed factorial recurrences follow by putting their factorial definitions over a common denominator, including endpoints using zero out-of-range coefficients.
2. Substitution gives the ordinary three-term and derivative recurrences with the stated phases. Differentiating r^-m h_m using h_m'=m h_m/r-h_(m+1) cancels the m terms and proves the Rayleigh identity by induction, including m=0.
3. The Wronskian ODE is W'=-2W/r. The real and imaginary leading parts of the finite outgoing Hankel expression give the stated sine and negative-cosine terms, fixing W(j_l,y_l)=r^-2. Thus j_l and y_l cannot vanish simultaneously at a positive radius; h_l(a_j) is nonzero without requiring j_l(a_j) nonzero.

## Part 3, Section 2: all-degree convergence and derivative exchange

1. Taking absolute values in the regular power series bounds each product of increasing odd factors by its first factor and yields (2.1). The subsequent uniform bound uses 2(2l+3)>=6.
2. The exact coefficient ratio in (2.2) follows by canceling factorials. Each factor 2(l-t)/(2l-t)<=1, giving the exponential bound on the reversed finite Hankel polynomial. For the complex disk, |e^(iz)|<=e^|Im z| and |z|>=b>0.
3. The factor (2l+1)(2l-1)!!/(2l+1)!! is exactly 1. Therefore (2.3) has no hidden degree factor; a/b<1 supplies absolute uniform convergence jointly in r, mu and the complex separation parameter.
4. Each term is holomorphic on a neighborhood of the disk. Cauchy's estimate gives (2.4) for every fixed p. Local holomorphic uniform convergence permits every finite R derivative used by a fixed L_m. Constants need not be uniform as m tends to infinity, and the statement does not require that.
5. On positive-r compact intervals, j_l'=l j_l/r-j_(l+1) introduces at most a constant times l+1 into the same geometric majorant. This proves radial and mixed radial/R exchanges. The assertion makes no radial differentiation claim at r=0.

## Part 3, Section 3: independently normalized monopole addition

1. The distributional singular coefficient of -i e^(i|x|)/|x| is +4pi i delta. The projection coefficient (2l+1)/(4pi) on S^2 and the north-pole value P_l(1)=1 give exactly +i(2l+1) delta_R in (3.3), after multiplying the radial equation by r^2.
2. Smoothness at the target origin eliminates the singular radial solution inside R. The outgoing condition eliminates the incoming radial solution outside R. The projected kernel is locally integrable at R, and its homogeneous forms have finite one-sided limits. A jump in f_l would introduce a delta derivative, absent from (3.3); continuity and the stated derivative flux jump follow.
3. The nonzero Wronskian uniquely solves the two matching conditions. The proposed (2l+1)j_l(r_<)h_l(r_>) has derivative jump (2l+1)W(j_l,h_l)(R), hence the required +i(2l+1) flux jump. All signs and angular normalization factors agree.
4. For r<R the uniformly convergent series has the same Legendre coefficients as the continuous kernel. Legendre completeness gives equality in L2, then pointwise. The r=0 extension follows from the power series. The DLMF reference is a separate normalization check, not an unproved jump needed to determine coefficients.

## Part 3, Sections 4 and 5: source-degree raising and trace normalization

1. Rodrigues' formula gives the displayed c_mj. The polar-coordinate Laplacian plus the Legendre ODE proves H_m harmonic. The polynomial is homogeneous and extends at zero.
2. A harmonic homogeneous polynomial has a symmetric trace-free coefficient tensor. In m derivatives of F(y dot y), every term except the one with m derivatives on F contains a contracted pair of derivative indices. Contracting with the tensor kills exactly those terms. The surviving 2^m F^(m) equals [(1/r)d/dr]^m f. This proves (4.2), including its normalization.
3. In the center variable y=c-x, the Rayleigh sign (-1)^m is canceled by H_m(c-x)=(-1)^m H_m(x-c). Thus (4.3) produces the source mode with polar axis in the global +e_z direction.
4. Expanding H_m(partial_c) gives partial_cz powers times Delta_c powers. Off the source singularity, Delta_c h_0=-h_0; the commuting derivatives may therefore replace Delta_c^j by (-1)^j before restricting to c=R e_z. This proves (4.5). The proof explicitly avoids the false unrestricted operator identification.
5. Apply the finite L_m to the established monopole series; Section 2 supplies all interchanges. Divide by the nonzero fixed source denominator. This proves T1 for every fixed m and r<R.
6. Uniform convergence allows target Legendre projection. Its norm 2/(2l+1) cancels the projection factor exactly, giving T2 with no extra source multiplicity or 4pi. The target radius is positive and strictly separated from the source sphere, so the requested radial trace is covered. The derivative formula uses j_l' and nowhere divides by target j_l, allowing its zeros.

## Part 3, Sections 6 through 8: parity, finite algebra and scope

1. Direct reflection gives f_m^-(x)=(-1)^m f_m^+(-x). Target reflection changes P_l by (-1)^l and leaves r unchanged. This proves both trace and radial-derivative parity (-1)^(l+m) for the stated common axes.
2. The two (-1)^j factors in L_m cancel, giving the displayed positive rational differential coefficients. The product rule maps Q to iQ+Q', so repeated differentiation stays within finite Laurent polynomials with exact Gaussian-rational coefficients. This proves the finite evaluation assertion; floating evaluation is not an interval certificate.
3. At r=0, T1 gives L_m h_0=(-1)^m h_m, the correct source south-pole value. The m=1 and m=2 checks agree. All are consistent with the general derivation.
4. The proof uses no infinite source-degree interchange, matrix boundedness, full inversion, truncation-error estimate, physical root, or equal-far-field consequence. Section 8 accurately preserves this boundary.

No critical error or gap found in Part 3's analytic proof. Actual external-reference matches are reported separately by the root; no unavailable diagnostic.py execution is asserted by this report.

## Independent adversarial checks

For the critical implication in Part 2, I attempted to retain a simple critical curve and a second exterior zero wall. The exact k=1 flat-wall field U=sin(s/sqrt(2))sin(t/sqrt(2)), independent of the curve coordinate, has both zero walls t=0 and s=0. Its q=(1/sqrt(2))sin(s/sqrt(2)) has nonzero transverse derivative at s=0, but Delta_Sigma q/c=0 there. It therefore fails exactly the nonzero-phase hypothesis and does not contradict the theorem.

Conversely the exact k=1 field U=s sin(t)+i[s^2 sin(t)+t cos(t)-sin(t)] solves Helmholtz, has q=s+i s^2, and satisfies Im(Delta_Sigma q/c)=2. For small positive t the real-zero equation forces s=0, where the imaginary part is t cos(t)-sin(t)=-t^3/3+O(t^5), nonzero. This fresh calculation independently confirms the cubic mechanism and its sign without relying on the spherical example.

For translation I separately tested the target-origin normalization and source degree one: the target sees the upper source's south pole, requiring (-1)^m h_m(R)/h_m(a_j), and h_0'(R)=-h_1(R) has precisely that sign. The proof's general center-variable calculation, not these checks, covers all degrees.

## Findings and first unsupported implication

Critical errors found: none. Mathematical gaps found in Parts 2 and 3: none. These conclusions are an independent analytic audit, not a formal proof or the final root verdict.

The first open arrow toward conclusively applying the obstruction to the particular physical critical circle is: certified existence of that circle plus floating phase diagnostics => a certified nonzero exact physical Im(q''/q') at its exact parameters. The packet explicitly does not claim that arrow. No original A/B endpoint follows from the checked local lemmas.
