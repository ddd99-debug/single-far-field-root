# Higher-order follow-through: complete flux closure and the surviving repair terms

AUTHOR_RESEARCH, independently unverified. C087 A2 bounded follow-through assigned by the lead at 10:35Z, due 11:20Z. Same exact original obstacles, k,d and coefficient-one plane as in PROOF.md. No new actual incident fields or modified geometries are introduced. Original problem UNRESOLVED.

## 1. Exact higher-order mixed-flux closure

Let L=Delta+k^2. Let P,Q be any finite complex polynomials in three variables such that P(ikd)=Q(ikd)=0. On the TRUE exterior of an original obstacle define

    v_P=P(partial)U,  v_Q=Q(partial)U,
    A_P=v_P|Gamma,  B_P=partial_n v_P|Gamma.

Both v_P and v_Q are outgoing homogeneous Helmholtz fields, with far fields

    f_P(theta)=P(iktheta)f(theta),
    f_Q(theta)=Q(iktheta)f(theta).                          (H1)

Indeed every constant-coefficient P commutes with L and P(partial)p=P(ikd)p=0. The expansion (H1), including the radial derivative, follows by differentiating the fixed-sphere outgoing Green representation a finite number of times. No estimate uniform in degree(P) is asserted.

The COMPLETE physical boundary identities are

    H_D(P,Q):=(1/(2i)) integral_Gamma
                  [conj(A_P) B_Q-A_Q conj(B_P)]
             =k integral_S^2 conj(P(iktheta))Q(iktheta)|f(theta)|^2,  (H2)

    integral_Gamma [A_P B_Q-A_Q B_P]=0.                    (H3)

To prove (H2), the current

    J_PQ=(conj(v_P) grad(v_Q)-v_Q grad(conj(v_P)))/(2i)

has zero divergence in G. Integrate on B_R minus closure(D), whose inner outward normal is -n. The outer flux tends to k integral conj(f_P)f_Q. The error is O(R^-1) after integration because both fields are outgoing and each is O(R^-1). This proves (H2), including complex off-diagonal entries; replacing this expression with the scalar imaginary part of just one off-diagonal pairing would be incorrect. For (H3), use the bilinear current v_P grad(v_Q)-v_Q grad(v_P). Its leading outgoing radial terms cancel, and its outer integral is O(R^-1), hence zero. These arguments involve only original smooth physical boundaries, not artificial rough defect walls.

The family H_D is positive semidefinite, and H_D(P,P)>0 whenever P(iktheta) is not identically zero on S^2. The proof is the same nonzero-open-patch argument used in PROOF.md: f is not identically zero for any nonempty original obstacle, and the zero set of a nonzero polynomial restricted to S^2 has empty interior unless that restriction is identically zero. Polynomials divisible by the Helmholtz symbol can of course give zero derived fields; strictness is not asserted for them.

For an actual matched pair, all the quantities (H2) coincide. This is a data-map factorization through |f|^2 for THIS flux family. It is not a theorem that this family contains no useful inverse information, that actual same-intensity obstacles exist, or that every inverse argument based on it must fail. Its boundary expressions still depend on the actual geometry and full jets. What is absent from (H2) alone is a spatially localized sign or an identification of the reactive real boundary work below.

## 2. Exact boundary-jet recursion, including all curvature terms

Set L_a=a dot grad-ik(a dot d) for a constant real vector a, a_n=a dot n, a_T=a-a_n n, and D_aT=a_T dot grad_Gamma. Let S(t)=partial_t n be the shape operator, so H=trace S. For ANY smooth homogeneous Helmholtz field v on the true exterior, write A=v|Gamma, B=partial_n v|Gamma. Then the complete Cauchy traces of L_a v are

    A_new=D_aT A+a_n B-ik(a dot d)A,

    B_new=D_aT B-[H a_n+ik(a dot d)]B
            -a_n(Delta_Gamma+k^2)A
            -(S a_T) dot grad_Gamma A.                  (H4)

Proof: the first line is the decomposition of grad v into normal and tangential parts. Extend n by signed distance in an original collar. Then

    partial_n(a dot grad v)
       =a dot grad(partial_n v)-(partial_a n) dot grad v,
    partial_a n=S a_T,
    partial_n^2 v=-H B-Delta_Gamma A-k^2 A.

Substitute these identities and subtract ik(a dot d)B. This proves (H4); the shape-operator term cannot be omitted.

Start the recursion at A=0, B=q for v=U. Every P with P(ikd)=0 is a finite linear combination of products of the L_ej, because its polynomial Taylor expansion at ikd has zero constant term. Thus (H4) gives ALL the required original-wall jets of v_P with no artificial extension through either solid. In particular, for the concrete second-order choice P=L_a^2,

    A_1=a_n q,
    B_1=D_aT q-[H a_n+ik(a dot d)]q,

    A_2=2a_n D_aT q+
       [<S a_T,a_T>-H a_n^2-2ik(a dot d)a_n]q,

    B_2=D_aT B_1-[H a_n+ik(a dot d)]B_1
            -a_n(Delta_Gamma+k^2)A_1
            -(S a_T) dot grad_Gamma A_1.                 (H5)

Already A_2 is generally nonzero, and B_2 contains tangential second derivatives and full shape derivatives. Higher order does not preserve the physical zero wall or the defect Dirichlet eigenspace. A limiting differential series would additionally need convergence and boundary estimates uniform in its order; none follows from these finite-order identities alone.

## 3. Full distributional source after zero extension

Let V_P equal v_P in its OWN exterior and zero in its own solid. Since A_P is generally nonzero, V_P need not be continuous. Its complete source is defined without ambiguous normal-delta conventions by

    <L V_P,phi>=integral_Gamma [B_P phi-A_P partial_n phi]. (H6)

Equivalently L V_P=B_P delta_Gamma+div(A_P n delta_Gamma), with the latter divergence interpreted through its action on test functions. Formula (H6) follows directly from Green's identity with inner normal -n. Both the monopole and value-jump/double-layer term remain on every original wall.

For a matched pair, V_2P-V_1P is compactly supported and its source is the SIGNED DIFFERENCE of the two COMPLETE expressions (H6). Zero far field does not make it a homogeneous compact cavity mode. Nor may one silently replace V_P by P(partial)W, where W is the original continuous zero extension. For example,

    L_a W=1_G L_a U,
    L_a^2 W=1_G L_a^2 U+(a dot n)^2 q delta_Gamma.          (H7)

The second line is distributional differentiation of the first; it displays the additional source explicitly. Higher differentiation generates further surface distributions.

## 4. Concrete nonconstant repair I: spatial cutoff and its exact source work

Take a real smooth compactly supported cutoff chi and a derived outgoing v=v_P. Set w=chi v in the same TRUE G. Then

    Lw=[L,chi]v=2 grad chi dot grad v+(Delta chi)v.         (H8)

It is not a homogeneous outgoing test. Its current satisfies

    Im(conj(w)grad w)=chi^2 Im(conj(v)grad v),
    div Im(conj(w)grad w)=Im(conj(w)[L,chi]v).

Hence

    integral_Gamma chi^2 Im(conj(A_P)B_P)
       =-integral_G Im(conj(chi v)[L,chi]v).               (H9)

There is no sign supplied for the bulk integrand. More strongly, choose chi=1 on a neighborhood of the ENTIRE original wall and zero outside a large ball. For every nonzero angular symbol P(iktheta), (H2) and (H9) give the exact physical hostile test

    integral_G Im(conj(chi v)[L,chi]v)
       =-k integral_S^2 |P(iktheta)|^2 |f(theta)|^2 <0.    (H10)

This is true for ANY actual original obstacle and any such cutoff, including arbitrarily distant outer cutoffs. Thus the source work does not tend to zero merely because the cutoff is moved outward. A pointwise or unweighted source residual may become small while this exact paired source work stays fixed. No numerical residual has been used.

For a cutoff retaining only selected wall pieces, the mixed version is

    integral_Gamma chi J_PQ dot n=-integral_G grad chi dot J_PQ. (H11)

For a matched pair subtract the two equations on their own domains:

    Delta integral_Gamma chi J_PQ dot n
       =-integral_R3 grad chi dot
                   [1_G2 J_2PQ-1_G1 J_1PQ].             (H12)

The bracket is compactly supported, but it contains each actual current on strict material-fluid regions and BOTH currents in every bounded common-fluid pocket. None is an omitted outer-data term. Equation (H12) names precisely the missing term in a localized positivity argument. It does not rule out a future pair-specific choice of chi with a proved useful joint sign.

## 5. Concrete nonconstant repair II: a radial multiplier has positive bulk, but no pair sign

The first-order-symmetry classification does not forbid multipliers which do NOT preserve homogeneous Helmholtz solutions. We therefore tested a genuine radial Morawetz-Ludwig multiplier. Fix any center x_0 off the physical walls; X=x-x_0, r=|X|, e_r=X/r. For a derived outgoing v define

    Mv=X dot grad v-ikr v+v,
    Q(v)=2 Re(conj(Mv)grad v)+(k^2|v|^2-|grad v|^2)X.

Direct differentiation using Lv=0 gives

    div Q(v)=|grad v|^2+k^2|v|^2-2k Im(conj(v)partial_r v)
            =|grad v|^2-|partial_r v|^2
                         +|partial_r v-ikv|^2=:E_M(v)>=0. (H13)

For completeness: differentiating conj(Mv) yields

    grad(conj(Mv))=(2+ikr)grad(conj v)
                   +(Hess conj v)X+ik conj(v)e_r.

In div Q, the Hessian terms cancel X dot grad|grad v|^2, and the X dot grad|v|^2 terms cancel as well. The remaining expression is the first line of (H13), which completes the square as displayed. If x_0 belongs to the fluid, excise a radius-epsilon ball and let epsilon tend to zero; smoothness of v makes its added flux vanish. No radial regularity assumption at an original wall is needed.

The outgoing expansion gives Mv=O(r^-2), Q dot e_r=O(r^-3), and integrable E_M=O(r^-4) at infinity. Thus

    integral_Gamma Q(v) dot n=-integral_G E_M(v)<=0.       (H14)

Its COMPLETE physical boundary integrand is

    Q(v) dot n
     =(X dot n)[|B|^2-|grad_Gamma A|^2+k^2|A|^2]
      +2 Re([X_T dot grad_Gamma(conj A)+(1+ikr)conj A]B).  (H15)

Here A=A_P and B=B_P from (H4), generally nonzero. Setting A=0 would erase precisely the lost-wall terms of the plane-annihilating derivative.

For the unchanged matched pair, v_1P=v_2P on E, so all corresponding fields, currents and E_M agree there. Subtracting (H14) yields

    Delta integral_Gamma Q(v_P) dot n
       =-integral_R3 [1_G2 E_M(v_2P)-1_G1 E_M(v_1P)].    (H16)

The right side is a SIGNED hidden-domain difference of positive densities. It includes both actual fields in every common-fluid pocket; no general sign follows from E_M>=0 separately. Equation (H15) has no independent sign for arbitrary complete obstacles and the derived nonzero wall data. No common star center, convexity, equality-preserving deformation or new illumination was assumed. This repair produces genuine outgoing positive bulk, but the tested route still stops at the same physical cancellation question.

Primary-source grounding: S. N. Chandler-Wilde, E. A. Spence, A. Gibbs and V. P. Smyshlyaev, “High-frequency bounds for the Helmholtz equation under parabolic trapping and applications in numerical analysis,” arXiv:1708.08415, Lemmas 2.1-2.5, especially Lemma 2.3. Its complete relevant definitions, identities and proofs were downloaded, extracted and read in HelmholtzBounds1708.08415.txt. Its Lemma 2.3 states the Morawetz-Ludwig identity for C^2 fields on open D in dimension d>=2 with M_alpha v=r(partial_r v-ikv+alpha v/r). The choice d=3, alpha=1 gives (H13). The direct calculation above supplies the entire proof needed here. None of that paper's trapping/nontrapping obstacle classes are imported into the original problem.

## 6. Higher-order dilation also retains a real wall-work term

For any complex Helmholtz field v write

    T(v)=Re(grad v tensor grad conj(v))
            -( |grad v|^2-k^2|v|^2 )I/2.

Its physical traction for arbitrary Cauchy data A,B is

    t(v)=T(v)n
        =n[|B|^2-|grad_Gamma A|^2+k^2|A|^2]/2
            +Re(B grad_Gamma conj(A)).                  (H17)

Let v_j=P(partial)U_j for the actual matched pair. Define the compact differences

    Delta M_P=integral [1_G2 |v_2|^2-1_G1 |v_1|^2],
    Delta C_P=Re integral_Gamma2 conj(A_2)B_2
                  -Re integral_Gamma1 conj(A_1)B_1.

Then the exact dilation identity is

    2 Delta integral_Gamma x dot t(v)
       =-2k^2 Delta M_P-Delta C_P.                       (H18)

Proof: the compact stress difference gives Delta integral x dot t=-integral trace Delta T. The real Green energy identity on the separate actual exteriors, subtracting the identical outer-sphere term, gives

    Delta integral (|grad v|^2-k^2|v|^2)=-Delta C_P.

Since trace T=-|grad v|^2/2+3k^2|v|^2/2, substitution proves (H18). This differs from the original zero-wall identity by the nonzero wall work Delta C_P. The mixed Hermitian flux (H2) controls the anti-Hermitian part of the Cauchy-pairing matrix, not by itself this real part. This statement is not a claim that no further PDE identity could ever determine it.

## 7. Exact actual-sphere hostile test for the omitted real wall work

Take the ACTUAL original coefficient-one-plane response of any sound-soft ball B_a, at the original fixed k,d. Let P=L_d^2, or any annihilator with nonzero restriction P(iktheta). Its v=P(partial)U is a nonzero outgoing field. For EVERY nonzero smooth outgoing Helmholtz field outside B_a,

    C(v):=Re integral_(r=a) conj(v)partial_r v
           <=-(1/a) integral_(r=a)|v|^2 <0.              (H19)

Thus the concrete second-order physical field has genuinely nonzero wall work, with no finite-mode approximation.

Here is the complete all-mode proof. Expand the trace in normalized spherical harmonics, A=sum A_lm Y_lm. Outgoingness gives radial factor h_l^(1)(kr)/h_l^(1)(ka). For t>0,

    |h_l^(1)(t)|^2=sum_(m=0)^l c_lm t^(-2m-2),
    c_lm=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!]>0.             (H20)

The complete carrying proof of (H20) was read in phase_080/SUBMITTED_PROOF_REQ1.md, Module II section 2, and is reproduced here to keep the boundary complete: h_l(t)=exp(it) sum_(m=0)^l i^(m-l-1)(l+m)!/[2^m m!(l-m)!t^(m+1)] follows by the h_0,h_1 initial values and the three-term spherical recurrence. Let V=t h_l and m(t)=|V|^2. The radial ODE gives m'''+4(1-l(l+1)/t^2)m'+4l(l+1)t^-3 m=0. The finite formula makes m an even polynomial in 1/t with constant term 1. Comparing coefficients gives c_(m+1)=(2m+1)[l(l+1)-m(m+1)]c_m/[2(m+1)], yielding (H20). The full statement is also NIST DLMF 10.49.17-18, paper_id=NIST_DLMF, theorem_ids=10.49.17,10.49.18, arXiv_id=not applicable; the surrounding explicit formulas were inspected.

Differentiating the positive polynomial gives

    Re[h_l'(t)/h_l(t)]
       =(1/2) d/dt log |h_l(t)|^2 <=-1/t.

Consequently the real part of each sphere DtN eigenvalue k h_l'(ka)/h_l(ka) is at most -1/a. Parseval and smooth trace convergence yield (H19). The trace A cannot be zero for nonzero outgoing v by exterior Dirichlet uniqueness, so the last inequality is strict. This is an actual single-obstacle countertest to dropping C_j, not a same-data pair and not a proof that Delta C_P must be nonzero for a hypothetical matched pair.

Native search also returned the relevant weaker statement: arXiv:1708.08415, Lemma 2.5, says that for d=2 or3, a homogeneous outgoing Helmholtz solution outside B_R0 satisfies Re integral_(r=R) conj(u)partial_r u<=0 for R>R0. Its proof uses spherical/circular outgoing expansions; that proof paragraph and its context were read. Formula (H19) is proved above directly in dimension three, including the limiting physical sphere trace, so no unstated scope extension of that reference is needed.

## 8. Researched boundary and terminal implication

The higher-order constant-coefficient family is now fully closed, and all wall jets, monopole/double-layer sources, cutoff source work, radial positive-bulk terms and dilation wall work are retained. The concrete second-order choice L_d^2 supplies the actual-sphere test; the cutoff and radial multiplier are executed mathematical repairs, not proposed future calculations.

No coercive changing-wall relation has emerged. The FIRST UNSUPPORTED ARROW remains:

    the complete original matched-pair conditions force a useful sign/noncancellation
    of the hidden bulk plus real wall-work terms in (H12), (H16) or (H18).

Only the specific deletions tested above are refuted. The work does not prove that all higher-order or inverse deductions are impossible. No independent verifier was called. The original terminal problem stays UNRESOLVED.
