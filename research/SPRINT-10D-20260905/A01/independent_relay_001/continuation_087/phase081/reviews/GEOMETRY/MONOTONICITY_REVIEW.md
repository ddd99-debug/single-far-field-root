# Independent review: finite exceptions, the original Dirac input, and physical ball tests

Terminal verdict: CHECKPOINT.

Original target: UNRESOLVED. This is a nonauthor mathematical review, not a native independent-verifier return or a formal proof. No new incident field, actual matched pair, or full-class uniqueness conclusion is accepted by this review.

## 1. Exact frozen inputs

| Input | SHA256 |
|---|---|
| SEMANTIC/RESULT.md | 34655a6c080925d8d9f9272233d19754445fedb30e641ac031c180e23aa68bf0 |
| D2/STATEMENT.md | 756b124e3c039aee595a5e05b4c113e334fd0cb7db0b934eb223f141c5c9959a |
| D2/PROOF.md | ebe097cb452f15bda2ac95e8cc30957ae08c59ceabf8a376942bae3a13e26abf |
| Albicker–Griesmaier extracted primary text | 1e493c41fadc7ac5b64557d96f05d61dc5c0bf652d3d4aac88526e761e052535 |

Byte copies are in MONOTONICITY_FROZEN. All mathematical arguments in SEMANTIC's complete packet and D2's complete selected statement/proof were read. The primary paper's definitions, normalization, Theorem 3.2, Lemma 5.2, Theorem 4.1 and its complete proof, and Theorem 5.3 and its complete proof were read independently. No earlier acceptance verdict was used as a premise.

Both scripts were read and rerun solely in MONOTONICITY_RERUN using the permitted installed interpreter. The SEMANTIC output hash reproduced exactly as a0acae19f30c5eb1a8e2d88fa7aab693f4ef36494f92b66598359e839ac525f5. D2's output hash reproduced exactly as 75a47dbbaa895bd731713f19f419da89d7d025cdb43ab7f8d9b74b76defd4c78. The former has floating-point display fields only; its sign checks use Fraction. The latter uses rational interval arithmetic throughout its claimed certificate.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured model requirement gpt-6-astra/ultra, backend UNVERIFIED. No child, model session, verifier, formalization, installation, Git, or control operation. Only MONOTONICITY_* outputs were written for this assignment, plus authorized native memory records.

## 2. Review decision by claim

| Claim | Independent result | Limitation retained |
|---|---|---|
| SEMANTIC Lemma 1 projected cap limit | Supported | The limiting incident field is generally p_d-Hh_d, not p_d |
| Lemma 2 raw same-column limit | Supported | A delta_d=0 does not supply A* delta_d=0 |
| Lemma 3 scattering-adjusted identity | Supported, including normalization | No adjusted two-obstacle energy inequality follows from unitarity alone |
| Lemma 4 positive-energy correction | Supported as a conditional lemma | Its physical pair-level monotonicity hypothesis is not constructed |
| Lemma 5 local physical approximation bound | Supported | Applies to the specified smooth comparison eigenfunction and boundary compact set |
| SEMANTIC actual-ball constant-channel lower bound | Supported | One unmatched ball or a diagonal pair; not a distinct same-data pair |
| D2 strict-interior arbitrary-coefficient finite-exception factorization | Supported | Positive separation is essential in its compact propagation proof |
| D2 complete-series positive forward quadratic | Supported; rational output reproduced | Certifies one scalar obstruction, not full physical matching |
| General original-pair uniqueness | Not supplied or inferred | Same-pair correction control remains missing |

No critical error was found in these scoped claims. This is stronger than checking their summaries: the domains, operator adjoints, constants, tail estimates, and proof applicability were reconstructed below.

## 3. Cap projection and incidence preservation

Use the packet's inner product linear in its first argument. For an orthonormal basis v_j of a finite smooth space V,

    P_V g_e = sum_j <g_e,v_j> v_j
            -> sum_j conjugate(v_j(d)) v_j = h_d.

The error estimate follows from the geodesic Lipschitz modulus of each fixed v_j and the probability-cap support. Since the range is finite-dimensional and smooth, coefficient convergence gives convergence in every C^r norm. Kernel differentiation then gives local convergence of H(g_e-P_Vg_e) to p_d-Hh_d with every spatial derivative. The normalization ||g_e||_2 >= area(cap_e)^(-1/2) diverges; the projection stays bounded. Dividing by the divergent angular norm gives zero physical incidence locally, so it cannot restore the coefficient-one original plane wave.

The equivalence Hh_d=0 iff h_d=0 is valid. Every polynomial moment of h_d is recovered by differentiating the entire Herglotz field at x=0; polynomial restrictions are dense on the sphere. Furthermore ||h_d||_2^2=sum_j|v_j(d)|^2. Thus a finite exception preserves the prescribed plane wave in this cap limit precisely when evaluation at d annihilates that whole exception.

For an arbitrary sequence already in V-perp, distributional convergence to delta_d would force all v_j(d)=0 by testing against the fixed smooth basis. The packet correctly treats convergence of physical fields only near the walls as a different potential repair, subsequently addressed by Lemma 5 and the ball bound rather than silently identifying the topologies.

For an actual same-column difference A=F_2-F_1, A delta_d=0 implies A q_e -> -A h_d. Since the kernels are smooth, the cap/projection double-integral limits are justified. Taking real parts with the prescribed convention gives exactly

    <Re A(delta_d-h_d),delta_d-h_d>
      = -Re[(Ah_d)(d)] + Re<Ah_d,h_d>.

Nothing in one-column equality cancels those terms without an additional coincidence statement for h_d.

## 4. Scattering normalization and the adjusted same-column identity

The whole-space Herglotz wave has leading outgoing coefficient -2pi i g(theta)/k and incoming coefficient 2pi i g(-theta)/k. This follows by averaging over the azimuth and integrating the remaining exp(ikr t) integral twice by parts; the averaged smooth density is smooth at both poles. Adding a scattered far field normalized as exp(ikr)Fg/(4pi r) yields outgoing coefficient

    (-2pi i/k)(I+i k F/(8pi^2))g.

Thus the packet's c=k/(8pi^2) is correct. The complete physical Dirichlet wall contributes zero to the imaginary Green flux. The flux limit is (4pi^2/k)(||Sg||_2^2-||g||_2^2), giving an isometry for smooth g and then for all L^2 densities. Since S=I+icF is identity plus a compact operator, its index is zero; injectivity plus index zero gives surjectivity. This establishes unitarity for the actual complete obstacle, including all components.

This proof does not claim extra measured data: it establishes an operator identity by linear testing of the direct problem. After cancellation of the identity operator, the unitarity equations involve only smooth kernels and therefore extend to the Dirac distribution without assigning it an L^2 norm.

From A delta_d=0 obtain S_2 delta_d=S_1 delta_d. Applying S_2* and subtracting S_1*S_1 delta_d gives

    A* S_1 delta_d=0,
    A* delta_d=-ic A*F_1 delta_d.

For K=S_1*A, both K delta_d=0 and K*delta_d=0 now follow. Therefore C=Re K satisfies C delta_d=0, and

    <C(delta_d-h_d),delta_d-h_d>=<Ch_d,h_d>.

If Cv=lambda v with nonzero real lambda, then lambda conjugate(v(d))=<C delta_d,v>=0. All the nonzero spectral modes of this particular C vanish at d. These adjoint identities are correct. By contrast the raw A* column need not vanish; the packet explicitly records its earlier raw-column inference as rejected.

For a common probe P, the two comparisons N_1=-Re(S_1*F_1)-P and N_2=-Re(S_1*F_2)-P have the same column. The identity Re(S_1*F_1)=Re F_1 holds because F_1*F_1 is self-adjoint. But the cited source theorem controls the ordinary first comparison, not the scattering-adjusted second one. Multiplication by S_1* does not preserve the needed real-part order without proof. Moreover equality of N_1 delta_d and N_2 delta_d does not imply either common value is zero or orthogonal to their negative spectral spaces.

## 5. The energy term and the local physical approximation test

Lemma 4 is explicitly conditional. Given an actual smooth self-adjoint C with C delta_d=0 and a genuine inequality <Cq,q>>=||Tq||^2 on V-perp, the cap limit gives

    <Ch_d,h_d> >= ||T(delta_d-h_d)||^2.

If Tdelta_d is nonzero and h_d were zero, this would be impossible. Therefore an energy-bearing comparison can force an exceptional space that is not annihilated by delta_d, even though the nonzero spectral modes of C alone are annihilated. Confusing the spectral space of C with that of C-T*T is exactly the unsupported deletion detected here. The packet does not claim to have established the required pair-level physical inequality.

For Lemma 5 set r=delta_d-q and e=Hr. The eigenvalue relation for M=-Re F_D-beta(H_B^0)*H_B^0 gives

    lambda<r,v>=-1/2<Fr,v>-1/2<r,Fv>-beta<H_B^0r,H_B^0v>.

The first term is a bounded functional of e's Dirichlet trace on the complete physical wall. The third is bounded by e on the probe wall. To verify the adjoint term, use the outgoing Green representation of the fixed scattered field generated by Hv. Its far field is a boundary integral of exp(-ik omega·y) and its normal derivative, paired with fixed Cauchy traces on boundary(D). Conjugation in <r,Fv> changes exp(-ik omega·y) to the Herglotz kernel exp(ik omega·y), giving a fixed boundary functional of e and its normal derivative. Hence the C^1(K) bound is valid with a finite geometry-dependent constant. Orthogonality q perp v leaves <r,v>=conjugate(v(d)). No total field is evaluated inside material or through another obstacle.

## 6. Exact source theorem and the strict-interior adaptation

The primary source is Annalena Albicker and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, Inverse Problems 36 (2020) 085014, DOI 10.1088/1361-6420/ab98a3; paper_id=Albicker-Griesmaier-2020-IP-085014; arXiv id not identified.

Its Theorem 5.3, in the pure Dirichlet case, states that for bounded open Lipschitz B,D in dimension 2 or 3 with connected exterior of D, B contained in D gives Re F_D <=_fin -H_B*H_B, while noncontainment makes that order fail. H_B takes L^2 angular densities to H^(1/2)(boundary(B)). Lemma 5.2 defines the order equivalently by nonnegativity on the orthogonal complement of a finite-dimensional subspace. This is a full-operator comparison, not a theorem about the prescribed Dirac column.

The source's Theorem 4.1 and proof choose a sequence of different L^2 densities after arbitrary finitely many constraints, using separation of adjoint ranges. It proves large/small responses for those chosen densities. It neither selects a sequence converging to delta_d nor derives equality of their responses from equality at one incident direction. The paper's Theorem 3.2 identifies the single-layer factorization, the Yukawa coercive reference, and the compact difference; its proof cites a monograph. D2 correctly supplies the needed factorization and coercivity argument instead of falsely claiming the cited monograph was read.

For D2's actual balls closure(B) is strictly inside D. The outgoing trace propagation map P from boundary(B) to boundary(D) is compact by positive separation and elliptic regularity. Consequently the identities

    H_O*=G_O S_O,
    F_O=-G_O S_O*G_O*,
    H_B^0=E S_B*P*G_D*

give

    Re F_D+c(H_B^0)*H_B^0
      =-G_D[Re S_D-c P S_B E*E S_B*P*]G_D*.

Here S_O is the single-layer operator, distinct from the scattering operator used earlier. No inverse single-layer operator is taken, so interior Dirichlet eigenvalues do not invalidate these identities. The bracket is the coercive Yukawa form plus a compact self-adjoint perturbation. The Yukawa energy identity and a bounded trace extension bound the H^(-1/2) norm of its density below by its positive energy. Cancellation of the kernel's leading 1/r singularity gives compactness of the Helmholtz-minus-Yukawa difference on the stated smooth boundary spaces. The probe term is compact because P is compact.

Only finitely many boundary negative directions remain. Pulling their boundary linear functionals back through G_D* gives finitely many smooth angular representatives. This is the correct finite-codimensional construction; it does not rely on the problematic literal description as preimages of eigenvectors. On their common kernel, the far-field quadratic is nonpositive. The argument works for every fixed c>0, including c=k. Thus D2's L^2 probe and coefficient change are proved under strict containment, not attributed verbatim to the source.

For SEMANTIC's smaller beta variant, taking 0<beta<=||E||^(-2) directly compares the L^2 probe norm to the source's H^(1/2) norm. Both uses are therefore legitimate for the strictly interior concentric balls. This review does not rely on extending the compact propagation argument to a boundary-contact B=D situation; strict separation is retained throughout the actual tests.

## 7. Actual ball, complete modes, and exact lower bounds

Both physical tests use D=B_(3/k), a complete smooth ball with connected exterior. The probe B lies in its material, but receives only the entire incident Herglotz wave. No exterior total field is extended through the sphere. Radii are expressed directly in terms of the original k, and the direction d and coefficient one are unchanged.

For v_0=1/sqrt(4pi), Hv_0=sqrt(4pi)j_0(kr). Imposing the whole sphere Dirichlet trace with outgoing h_0^(1)(kr) yields

    F_D v_0=-(16pi^2/k)sin(3)exp(-3i) v_0.

The real eigenvalue is positive because sin3>0 and cos3<0; the rational Taylor certificate confirms those signs independently. Rotation invariance and a direct norm computation give

    (H_B^0)*H_B^0 v_0=16pi^2 b^2 j_0(kb)^2 v_0.

Thus v_0 is a negative eigenvector of SEMANTIC's M for every beta>0. For a beta for which the finite-exception theorem applies, it belongs to the complete canonical negative spectral space V_-. Every q in V_-perp has zero angular integral. Averaging Hq over the actual radius-3/k wall gives zero; the original p_d has mean sin3/3 there. Cauchy–Schwarz therefore gives exactly

    ||Hq-p_d||_L2(boundary(D)) >= 2sqrt(pi)sin3/k > 0.

This excludes even unbounded-angular-norm approximation inside that canonical complement. It is not merely a failure of the elementary cap sequence. The word canonical matters: this lower bound is proved for that spectral exception, whereas D2's separate argument concerns evaluation on every smooth valid exceptional space.

D2 uses the full actual sphere far field, not just the constant channel. The outgoing expansion gives

    Re f_D(d,d)=(4pi/k) sum_(l>=0)(2l+1)j_l(3)y_l(3)/|h_l(3)|^2.

All factors and signs agree with the source normalization. In particular the operator's constant-channel eigenvalue above is consistent with the l=0 contribution after angular integration. For B=B_(12/(5k)), the probe contribution is (4pi/k)(144/25), since |p_d|=1 on the probe wall.

The infinite-tail proof is valid. For w=z^2|h_l(z)|^2, the third-order ODE and finite outgoing polynomial give

    c_(l,m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))] c_(l,m),

so all c_(l,m) are positive and c_(l,l)=((2l-1)!!)^2. This establishes the stated lower bound on |h_l|. The absolute power series bound on j_l gives the termwise tail estimate. Its successive algebraic ratio is a^2/(2l+1)^2, and the exponential factor decreases with l. The geometric-series and exp(x)<=1/(1-x) bounds therefore control every omitted mode, not a sampled tail.

The interval code encloses sin/cos by an alternating tail whose magnitudes decrease from the first omitted term onward. Its recurrence operations and reciprocal intervals are correctly outward, with every divisor checked away from zero. The complete R_21 tail is added before outward decimal-fraction rounding. The selected exact result is

    13852697115051319/10^16
      <= S(3)+144/25 <=
    13852697115051320/10^16.

Both endpoints are positive. Thus T=Re F_D+k(H_B^0)*H_B^0 has a positive prescribed-Dirac quadratic despite being nonpositive off a finite-dimensional exception. Smooth-kernel continuity of the cap/projection sequence proves that every smooth valid exceptional space has some member not vanishing at d. This is an exact physical countertest to exception-free extension, not to original uniqueness.

## 8. Auxiliary kernel and same-pair limits

SEMANTIC's final kernel a(xi)exp(xi·omega)a(omega), with a=1-(omega·d)^2, is correctly positive and injective on L^2 while annihilating delta_d. The multi-index expansion gives a sum of squared polynomial moments; density and a>0 almost everywhere prove injectivity. Its constant correction has quadratic at least 4/9. It is explicitly an abstract angular countertest and supplies no sound-soft realization or scattering unitarity premise.

The physical sphere is an unmatched object. Using the same sphere twice gives only a diagonal same-column test. This can disprove a claimed implication quantified over all same-column pairs, including equal pairs. It cannot disprove a stronger claim restricted to distinct same-data obstacles. Both packets retain that distinction.

## 9. Exact remaining original arrow

The first open arrow for the monotonicity route is:

    An arbitrary actual distinct original same-data pair
    -> a physical estimate controlling a nonzero original defect response at delta_d,
       with its finite-dimensional correction removed or quantitatively controlled.

The adjusted algebra eliminates the raw adjoint-column error, but does not establish that estimate or eliminate the energy comparison's exceptional modes. Neither localized-wave existence nor the ball computations close this arrow. Missing evidence for it is distinct from the explicitly false one-object implication T<=_fin0 => <Tdelta_d,delta_d><=0.

The useful outcome is an exact, physical and incidence-sensitive obstruction to discarding finite exceptions, together with the correct same-column unitary algebra. Original alternatives A and B remain unresolved.
