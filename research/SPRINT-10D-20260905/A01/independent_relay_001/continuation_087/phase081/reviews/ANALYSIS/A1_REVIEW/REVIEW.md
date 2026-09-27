# Independent analysis and quantifier review of frozen C087 A1

Terminal verdict: PROVED, limited to the frozen scoped statement identified below, at the level of an independent informal mathematical audit. This is not a verifier-service return, formal proof, root promotion, or resolution of the original problem.

Original problem: UNRESOLVED. Critical errors found: none. Blocking gaps found: none. First unsupported line within the selected scoped statement: none identified.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured gpt-6-astra/ultra; hidden backend UNVERIFIED. The reviewer did not author or edit A1. The earlier reviewer-authored angular countertests remain separately unaccepted and are not premises of this review.

## 1. Exact input binding and actual exposure

The complete current STATEMENT.md and PROOF.md were hashed before reading and copied without alteration into this directory.

| Input | SHA256 |
|---|---|
| phase_081/tasks/A1/STATEMENT.md; copy FROZEN_STATEMENT.md | e94a2e8b12f46ef348aac75080708145451c60234b4c2eeb03d0bb75c88d7f18 |
| phase_081/tasks/A1/PROOF.md; copy FROZEN_PROOF.md | c0e94e877ddea9c3f96791eacb53b6004deb0d4694693e303abedcaafe45f422 |
| phase_080/SUBMITTED_PROOF_REQ1.md | 9f2ecf8a418869d3557cb6a889556ac653d343ea3b19359b02b456565a726f50 |

All six candidate lemmas and its final scoped theorem were read. The exact carrying phase080 lines 658–692 and 719–766 were then read in full, including the arguments for original-wall regularity/zero extension, analyticity, differentiated outgoing expansion, Rellich, and direct uniqueness. No previous verifier verdict was used as a premise. Martin's paper is expressly a comparison in A1, so none of its force identities is imported here; the candidate supplies its own complete stress derivation.

An actual native theorem search returned off-target results, archived as native_search.json; no result is a premise. NIST DLMF 10.49 and 10.60 were read as independent primary formula checks. Their outputs are retained. No verifier call or descendant task was launched.

## 2. Claim-by-claim scope reconstruction

| Frozen claim | Exact hypotheses retained | Assessment |
|---|---|---|
| 1: joint complete-wall stress, force, torque, dilation | Hypothetical unchanged original same-data pair; own-solid zero extensions; hidden common-fluid values retained | Supported |
| 2: strict complete directional pressure sign | One actual nonempty admissible obstacle; exact coefficient-one plane wave; full physical boundary; scattered part outgoing | Supported |
| 3: opposite sign on one component of an actual two-ball obstacle | First fix a background ball and an exterior point z; then take a sufficiently small added ball; subsequently choose downstream z by boundary expansion | Supported with fixed-z remainder; explicitly unmatched data |
| 4: equal force and torque, unequal full data | Translates of one actual ball along the original d; phase correction retains coefficient-one incident field | Supported |

No claim asserts a same-data pair, pair-specific coercivity, componentwise negativity, or a geometry-preserving probe. The proof's changed-obstacle diagnostic is in the original admissible class but is not a candidate for alternative B.

## 3. Independent reconstruction of the complete stress and sign

The material-to-fluid normal convention is internally consistent. In fluid, differentiating

    T_ab=2 Re(partial_a U conjugate(partial_b U))
         -(sum_c |partial_c U|²-k²|U|²)delta_ab

gives div T=2 Re(grad U conjugate((Delta+k²)U))=0. On an original zero wall grad U=q nu, so Tnu=|q|²nu. The exterior-domain normal there is -nu; zero extension therefore gives div T(W)=+|q|²nu dS, as claimed. All this uses the actual exterior derivatives and does not evaluate a physical field through another solid.

Same far fields make the two fields equal only in the unbounded common exterior, which contains the complement of a large ball. Thus the tensor difference is compactly supported; its values on hidden common-fluid components are retained. Distributional pairing against arbitrary smooth multipliers is legal after inserting a cutoff around that compact support. Constant and rotational multipliers give force and torque. The separate Green identities in original truncated exteriors cancel their identical outer Cauchy data and have zero inner value terms; hence the claimed energy difference equals k² times the mass difference. The trace of T is -|grad U|²+3k²|U|², giving exactly the dilation coefficient -2k².

For the global sign, applying conservation to s alone avoids an uncontrolled plane-wave/outgoing cross limit. Its outer stress flux is 2k² integral theta|f|², and its outer current is k integral|f|². On each complete physical wall, s=-p and grad s=qnu-ikpd. Writing Z=conjugate(p)q yields

    T(s)nu=|q|²nu+2k²(d·nu)d-2k Im(Z)d,
    Im(conjugate(s)partial_nu s)=-Im(Z)+k d·nu.

Since the entire material boundary has integral nu=0, the current fixes Im integral Z=-k integral|f|². Substitution gives precisely P=2k² integral(theta-d)|f|². Strict negativity in direction d follows because equality would make the continuous far field vanish off a single point and hence everywhere; Rellich and connectedness then contradict the nowhere-zero plane wave on a nonempty physical wall. The required normalization |p|=1 is used explicitly.

The independent exact script checks the boundary algebra on nine rational complex-data/direction cases. These checks agree with the direct symbolic reconstruction; they do not replace it.

## 4. Green kernel and absence of an unmentioned resonance restriction

The spherical Green correction has the correct coefficient ik and ratio j_l(kR)/h_l^(1)(kR). Its boundary trace cancels the complete free-space fundamental solution. The Wronskian excludes h_l^(1)(t)=0 for real t>0, so the construction does not assume that k² avoids interior eigenvalues of the background ball.

The finite outgoing radial polynomial used by the author agrees with NIST DLMF 10.49.1 and 10.49.6. In full, for integer l>=0 and z!=0,

    h_l^(1)(z)=exp(iz) sum_(m=0)^l i^(m-l-1)
                 (l+m)!/[2^m m!(l-m)! z^(m+1)].

Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.1 and 10.49.6; arXiv id=none; primary URL https://dlmf.nist.gov/10.49#E6. This exact finite formula, not a large-radius asymptotic truncated at a fixed l, supports the author's uniform outgoing estimate. The source states termination of the half-integer Hankel expansions, and the displayed finite formula can also be checked directly in the radial ODE with its outgoing leading term.

On compact r,rho>R, the author's geometric factor (R²/(r rho))^l is strictly below one. Fixed derivatives introduce polynomial l factors that preserve summability. For the outgoing limit, fixing r0>R before letting r grow bounds every lower inverse-power term by a factorially summable multiple of the highest term at r0; r(partial_r-ik) contributes only a polynomial l factor and 1/r. Thus there is no hidden exchange of the angular-degree limit with an unbounded radius limit. The correction is smooth at every fixed exterior (z,z), as needed.

## 5. Quantified reconstruction of the small-ball inverse and remainder

The sign in the exact representation is correct: L_x G_R=-delta_y and L(V_a-U0)=q_a dS, so V_a=U0-integral G_R q_a. On the original background wall G_R is zero; its correction H_R includes the changed original-wall response. The source cancellation in the uniqueness argument takes place in G0, where all extended fields are defined. It does not delete a physical wall or replace the background by a prescribed illumination unrelated to U0.

After scaling sigma_a=a q_a, the actual trace equation is A_a sigma_a=U0(z+a omega), with

    A_a=S0+a c J+a² B_a,
    c=ik/(4pi)-H_R(z,z),
    ||B_a||_(L²->H¹)<=M

for fixed k,R,z and a in a sufficiently small interval. S0 has spherical-harmonic multiplier (2l+1)^-1, so ||S0^-1||_(H¹->L²)<=2. This is an isomorphism between the stated spaces, not an unjustified bounded inverse of a compact L²-to-L² operator. Also S0^-1J=J and ||J||_(L²->L²)=4pi.

Here is a direct reconstruction of the all-mode kernel bound. The divided free-space remainder is

    b_free(r)= -k² r/(4pi) integral_0^1(1-s)exp(ikasr)ds.

For 0<=r<=2, its absolute value is <=k²/(4pi), and its r derivative is <=k²/(8pi)+k³a/(12pi). The spherical distance function r=|omega-eta| has weak tangential gradient of magnitude <=1. Thus the diagonal does not destroy the first-derivative bound. The divided background remainder is

    -[H_R(z+a omega,z+a eta)-H_R(z,z)]/a.

Its value and first omega derivative are uniformly bounded by fixed first-derivative bounds on H_R in the chosen compact neighborhood. If a kernel has bounds B0 for its value and B1 for its omega gradient, Cauchy–Schwarz gives an L²->H¹ norm at most 4pi sqrt(B0²+B1²). Hence a finite M exists independently of a. No finite harmonic cutoff is used.

Set E_a=a c J+a² S0^-1 B_a. Then

    ||E_a|| <=4pi |c| a+2M a².

Choose a0>0 so this is <=1/2 for 0<a<=a0. The inverse of I+E_a exists and has norm <=2. In particular, this small-ball step introduces no unstated resonance exception.

Taylor's theorem and the chain rule for tangential derivatives give

    S0^-1[U0(z+a omega)]=u+3a g·omega+a² r_a,
    ||r_a||_L²<=N,

where u=U0(z), g=grad U0(z), and N is controlled by fixed C² bounds for U0. Let h=3g·omega-4pi c u, U=||u||_L², and H=||h||_L². Directly substitute sigma*=u+a h into the exact equation. The residual and inverse bound give

    ||sigma_a-sigma*||_L² <= C_sigma a²,
    C_sigma=2[N+4pi|c|H+2M(U+a0 H)].

This explicitly reconstructs the author's O_L²(a²) claim without assuming a formal Neumann truncation is exact. Dividing by a gives the asserted q_a expansion and its O_L²(a) remainder.

For pressure, write r=sigma_a-u-a h. Since |omega|=1, the remainder after the linear-in-a term has norm at most

    a²[2U C_sigma+H²+2a0 H C_sigma+a0² C_sigma²].

This follows by Cauchy–Schwarz on the terms 2Re(conjugate(u)r), a²|h|², 2aRe(conjugate(h)r), and |r|². Thus an L² density remainder is sufficient; a pointwise or L-infinity density estimate is not required. The constant part -4pi c u of h contributes zero at linear order because integral omega=0. The dipole part gives 8pi a Re(conjugate(u)g)=4pi a grad|U0(z)|². The background reaction remains in c and in the controlled remainder.

These constants are finite for fixed z. They are not claimed uniform as z approaches the background wall, and the proof never needs such uniformity.

## 6. Placement, topology, and the exact unmatched-data conclusion

The candidate orders its choices correctly: first select y on a downstream cap with q0(y)!=0; next choose a fixed sufficiently small positive t and z=y+t nu(y); only then shrink a. If q0 vanished on the whole cap, the zero extension would be locally source-free there and analytic continuation would annihilate the actual exterior field, contradicting its plane-wave asymptotic. Hence such a y exists without an unproved numerical assertion about a ball coefficient.

At that fixed point, d·grad|U0(z)|²=2t|q0(y)|² d·nu(y)+O(t²)>0 and U0(z)!=0. Choose a small enough that the added ball lies in a nonzero-U0 neighborhood and the explicit pressure remainder is less than half the leading term. This gives a strict positive entire-component pressure for an actual solution with the original plane wave.

Two separated balls have complete analytic one-sided boundaries and connected exterior. The local-shell detour argument suffices here and does not alter the geometry. Applying the complete-obstacle sign to the actual two-ball field makes its total pressure negative, so the background component compensates the positive small-ball force. The result does not assign any false sign to a difference source or defect.

The different-data proof is exact: equality of full data would identify U_a and U0 throughout the connected exterior of the union; the small-wall trace would then force U0=0 on that entire new wall, contradicting the nonzero neighborhood. No approximate data or equal-data repair is claimed.

For translated balls, multiplication by exp(ikt) exactly restores the original incident coefficient after translation by td. The far-field phase is exp(ikt(1-theta·d)); it changes for every nonzero translation on an open set where f0!=0. The pressure vector is translation-invariant and parallel to d, and torque stays zero. This verifies item 4 without extrapolating moment equality to full data equality.

## 7. Independent hostile calculation

The exact free-sphere radial formulas provide a useful normalization/sign check independent of the author's moment script. Put x=ka and mu=d·omega. From the exact l=0,1,2 radial Dirichlet coefficients,

    a q = 1+i x(3mu-1)+x²(1/3-5mu²/2)+higher terms.

The factor 3 in the dipole and the outgoing constant -ik therefore agree with the proposed expansion when H_R is absent. The corresponding quadratic coefficient is

    |a q|² = 1+x²(4mu²-6mu+5/3)+higher terms,

and its directional pressure contribution is -8pi x² d, consistent with the complete negative-force formula. The script independent_exact_check.py derives those low-order coefficients by exact Gaussian rational series algebra, verifies the pressure integral, and checks the boundary tensor algebra in nine rational cases. It passed; raw output is independent_exact_output.json. This is an algebraic countercheck, not a replacement for the whole operator/remainder argument and not a finite-mode physical construction.

## 8. Findings and terminal limitation

No critical error or blocking gap was found in the frozen selected statement. No author edit is required by this analysis review. The complete small-ball reaction, both whole physical walls, fixed coefficient-one incidence, exact topology, order of limits, and different-data status are retained.

There is no first unsupported line inside the selected scoped theorem. The first open arrow toward the original problem is the one the candidate itself names: derive a coercive relation for an unchanged actual same-data pair from its complete signed pressure/source data that forces the material difference to vanish. The actual unmatched two-ball diagnostic rules out a universal componentwise-sign shortcut; it does not settle that pair-specific arrow.

This assessment is limited to the bound bytes and declared foundation modules. It must not be reported as a fresh verifier-service acceptance or a solution of the original fixed-incidence problem. No formalization was performed. Root alone may adjudicate promotion and submission after the other independent reviews.
