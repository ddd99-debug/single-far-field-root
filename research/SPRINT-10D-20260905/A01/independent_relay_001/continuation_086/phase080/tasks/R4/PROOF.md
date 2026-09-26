# C086 R4: exact finite-incidence rank and static symmetry exclusion

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author role: gpt-6-astra / ultra; effective backend identity UNVERIFIED. This is an author proof of a scoped static result, not an independent-verifier verdict. The original unrestricted fixed-plane problem remains UNRESOLVED.

## 1. Hypotheses and exact objects

Fix the original k>0. For a bounded, nonempty, admissible sound-soft obstacle D in R^3, its exterior G_D is connected and its complete boundary is one-sided C-infinity. For every real unit direction e write

    p_e(x)=exp(ik e dot x),   U_e=p_e+s_e,

where s_e is the unique outgoing physical scattered solution and U_e has zero trace on the WHOLE boundary of D. All amplitudes are one. Write f_e for the full complex far field in the common normalization. No incident field is changed when the original one-plane consequence is invoked below.

For a finite set S of N distinct directions define

    I=S intersect (-S),
    P_a=sum_(e in I) a_e p_e,
    N_D(I)={a in C^I : P_a|boundary(D)=0},
    r_D(I)=dim_C N_D(I).

The empty set gives r_D(empty)=0. The finite-dimensional space N_D(I) is a space of entire incident polynomials; it is not a space of freely chosen layer densities. Its zero-wall condition is imposed on every actual component, including any retained common background C.

For the static pair consequence, take an actual hypothetical matched pair in the one-active class of the carrying C084 reduction:

    D_j=A_j union C;   K=the unique connected filled component where they differ,
    G_j=R^3 minus closure(D_j),   Omega_j=int(K) intersect G_j.

The complete retained C and all common material inside K remain present. The actual U_(j,e) are solved in their own full G_j, including every hidden fluid region in that connected physical exterior. Fields on hidden common fluid are not identified from exterior data. Each nonempty Omega_j has the complete complex eigenspace

    E_j={v in H_0^1(Omega_j): (Delta+k^2)v=0 weakly},
    m_j=dim_C E_j<infinity.

No smoothness of intersections or of boundary(Omega_j) is assumed.

## 2. Precisely used dependencies

D1. Exterior Dirichlet scattering for a smooth bounded sound-soft obstacle with connected exterior has a unique outgoing solution. An outgoing homogeneous Helmholtz solution whose full far field is zero is zero in that connected exterior (Rellich plus unique continuation). Its far-field expansion is

    s(r theta)=exp(ikr) f(theta)/r+O(r^-2),

uniformly in theta. Its conjugate has the corresponding incoming expansion. Helmholtz solutions are real analytic in their open physical domains. These are the same physical foundations used in the carrying C085 proof, Module B4.

D2. The carrying C084 single-active reduction and C085 rough-defect lemma, contained in staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md, Module0a and the rough-defect proof, give: if the actual full far fields match for an incident field, then each actual total field restricted to its nonempty Omega_j lies in E_j. This applies separately to every actual unit-plane direction for which equality is established. K is a geometric filled component and does not depend on the incident direction.

For clarity, the boundary argument behind D2 is as follows. On the own physical wall, the actual total field is zero. On a foreign wall bounding the filled K and approached from the unbounded common exterior E, Rellich gives equality of the two actual fields in E, so the foreign zero trace transfers to the actual field being restricted. A point strictly inside the other obstacle cannot be a boundary point of K; hence these possibilities cover the outer boundary of the defect. Near intersection points the smooth actual field has a local Lipschitz zero extension across its own smooth wall. Thus |U(x)| is bounded by a constant times distance(x,boundary(Omega_j)). Distance cutoffs, followed by mollification inside the open defect, give U|Omega_j in H_0^1 even for rough intersections. Weak Helmholtz holds on its true fluid domain. Zero extension into a containing cube and compact H_0^1-to-L2 embedding give finite eigenspace dimension. This uses the individual actual field, not the compact source-bearing difference.

The unique-active reduction itself is inherited, not reproved or promoted here. The new rank and symmetry arguments below are elementary and proved in full. No external paper theorem is a black-box dependency.

## 3. Elementary separation lemmas

### Lemma 1: decaying finite plane sums vanish

Let P(x)=sum_(e in T)c_e exp(ik e dot x), with T finite and its directions distinct. If P(x)=O(|x|^-1) outside a ball, then every c_e=0.

Proof. Divide the integral of |P|^2 over B_R by |B_R|. The diagonal terms give sum|c_e|^2. For distinct e,e', the mean of exp(ik(e-e') dot x) over B_R tends to zero; this follows by aligning the polar axis with e-e' and integrating, or by integration by parts, giving O(R^-1). Hence the mean tends to sum|c_e|^2. The assumed decay makes the same mean tend to zero: the bounded interior contribution is O(R^-3), and the exterior integral of O(r^-2) is O(R), divided by O(R^3). Therefore every coefficient is zero. This also proves linear independence of finite distinct plane exponentials without any decay assumption on their derivatives.

### Lemma 2: outgoing and incoming parts separate

Let A be outgoing and B incoming homogeneous Helmholtz fields in a connected exterior of a bounded set, with A+B=0 there. Suppose both are finite combinations of physical scattered fields or their conjugates. Then A=B=0.

Proof. Write their far-field expansions as

    r(A+B)(r theta)=exp(ikr)a(theta)+exp(-ikr)b(theta)+O(r^-1)=0.

Along r=2 pi n/k the limiting equality is a+b=0. Along r=(2 pi n+pi/2)/k it is i a-i b=0. Thus a=b=0 pointwise. Apply outgoing Rellich to A and to conjugate(B), and then unique continuation in the relevant connected exterior. No incident plane is incorrectly subjected to a radiation condition.

### Lemma 3: no whole zero wall for an affine-plane direction polynomial

Let T be a finite nonempty set of distinct real unit directions contained in an affine plane in direction space. Equivalently, there are a nonzero real vector t and a real beta such that t dot e=beta for all e in T. For every nonempty bounded open D, a finite polynomial P=sum c_e p_e which vanishes on the complete boundary of D is zero.

Proof. If a coefficient is nonzero then Lemma 1, or the same spatial-mean calculation, shows that the entire analytic P is not identically zero. Since D is nonempty and open, P cannot vanish everywhere in D. Choose x0 in D with P(x0) nonzero. The exact translation identity is

    P(x0+s t)=exp(ik beta s)P(x0),   s real.

Let s*>0 be the first exit time of the ray from the connected interval of D containing x0. Openness and boundedness of D make 0<s*<infinity and x0+s*t a boundary point. The displayed expression is still nonzero there, contradicting the whole-wall trace. Notice that no actual total field is evaluated inside its own solid: only the specified entire incident polynomial is used on this ray. No topological or smooth-boundary assumption is needed for this lemma.

A consequence is that for an affine-plane set T the physical scattered far fields {f_e:e in T} of any nonempty admissible D are linearly independent. Indeed a zero far-field combination gives a zero outgoing scattered combination by Rellich; the boundary condition then gives P=0 on the whole physical wall, and the lemma kills its coefficients.

## 4. Exact rank theorem

For every nonempty open O contained in G_D,

    dim_C span{U_e|O, conjugate(U_e)|O : e in S}
       = 2N-r_D(I).                                           (RANK)

Proof. Consider the relation

    sum_(e in S) a_e U_e + sum_(e in S) b_e conjugate(U_e)=0 on O.   (1)

Analytic unique continuation extends it throughout the connected true exterior G_D. Its incident part is a finite plane sum; its scattered remainder is O(|x|^-1). Lemma 1 applied after combining equal direction frequencies gives

    a_e=0 for e in S minus I,
    b_e=0 for e in S minus I,
    b_e=-a_(-e) for e in I.                                  (2)

The remaining relation is the sum of an outgoing part A=sum_(e in I)a_e s_e and an incoming part B=sum_(e in I)b_e conjugate(s_e). Lemma 2 implies A=B=0. The boundary condition yields P_a=0 on the whole boundary, that is, a in N_D(I).

Conversely, suppose a in N_D(I), extend a by zero on S minus I and put b_e=-a_(-e). The entire incident field P_a already has zero whole-wall trace. Consequently its outgoing scattered solution is zero, by exterior uniqueness and linearity, so A=0. As I=-I,

    conjugate(P_a)=sum_(e in I) conjugate(a_(-e))p_e.

This incident polynomial also vanishes on the whole real wall. Its scattered field is zero. Taking its conjugate shows

    sum_(e in I) a_(-e) conjugate(s_e)=0,

so B=0. The plane parts cancel by (2), proving (1). The relation space is therefore linearly and bijectively parametrized by N_D(I). Rank-nullity proves RANK. The dimension is over C throughout; it is not obtained by accidentally treating complex dimension as real dimension.

In particular, all 2N fields are independent whenever I is empty, or whenever I is contained in an affine plane. The latter includes every affine-plane direction set S. The condition on I is weaker than requiring all of S to be coplanar.

## 5. Static finite-incidence consequence on the actual defects

Suppose the same two original complete obstacles have matching full complex far fields at every e in S. Then

    N_(D1)(I)=N_(D2)(I)=:N(I),   r=dim_C N(I),                 (COMMON)
    m_j >= 2N-r for every nonempty Omega_j.                   (COUNT)

Proof. For a in C^I, the condition a in N_(Dj)(I) is equivalent, by exterior uniqueness and the whole-wall boundary condition, to sum a_e f_(j,e)=0. Equality of every actual far-field column on I proves COMMON.

For every e in S, D2 implies U_(j,e)|Omega_j in E_j; because the equation and Dirichlet form are real, its conjugate is also in E_j. The rank of their restrictions is 2N-r by RANK, taking any nonempty open subset of Omega_j and continuing only through the actual G_j. Thus their span inside the complete E_j has that dimension, proving COUNT.

The original arbitrary retained C is used both in N_(Dj)(I) and in every actual field. No deletion of C, identification of hidden fields, shape path, perturbation, repair, added measurement, or fictitious exterior operator equality occurs.

For S={d}, I is empty and COUNT gives the inherited two-phase bound m_j>=2. For S={d,-d}, Lemma 3 gives r=0, so simultaneous actual matching at the two opposite planes forces m_j>=4. Therefore a fixed original same-data pair with a genuine defect of dimension at most three must be distinguished by the opposite plane. This assertion does not claim that the opposite-plane data were given in the original problem.

## 6. Exact return to the single supplied plane through an actual pair symmetry

Let H be a finite group of Euclidean isometries g(x)=Q_g x+b_g which permutes the two COMPLETE obstacles as an unordered pair. They may either preserve or exchange the labels, and the permutation may depend on g. Let

    S={Q_g d:g in H}

be the orbit of the original supplied real direction. Assume only the ORIGINAL equality at d.

Then equality of the physical far fields holds at every e in S.

Proof. For any individual actual obstacle D, physical covariance and the unit incident amplitude give

    U_(gD)(x;Qd)=exp(ik (Qd) dot b) U_D(g^-1 x;d),
    f_(gD)(theta;Qd)
       =exp(ik (Qd-theta) dot b) f_D(Q^T theta;d).              (COV)

The first expression has exactly the incident wave exp(ik(Qd) dot x), zero on the complete transformed wall, and an outgoing scattered part; uniqueness identifies it as the actual physical solution. For the second expression, |x-b|=|x|-theta dot b+O(|x|^-1) and the observation direction tends to Q^T theta. This proves both formulas including the amplitude and translation phase.

Apply COV to both original obstacles. Whether g preserves or exchanges their labels, the same nonzero factor multiplies equal far-field functions, proving equality at Q_g d. This is an implication of actual geometry and the original equality; it assumes no additional measured data.

A finite isometry group has a fixed point o: average any finite orbit. In centered coordinates all its elements act orthogonally. The common union and its filled components are permuted. The property of being a differing filled component is invariant under the unordered pair action. In the one-active class, uniqueness of that differing K therefore makes K invariant. If a group element exchanges the obstacles it exchanges the individual defects; it does not define an action on either one separately.

Applying COUNT gives the STATIC original-pair restriction m_j>=2|S|-r. In particular, if S lies in an affine direction plane, or if S has no antipodal overlaps, then

    m_j>=2|S|.                                                (ORBIT)

Concrete case: one reflection or central inversion preserves or exchanges the COMPLETE obstacles and sends d to a different direction. Then S has two distinct directions, automatically in an affine plane, and every genuine defect must satisfy m_j>=4. Thus such an original same-data pair is impossible whenever one genuine defect has m_j<=3. No smooth-mouth geometry is assumed.

Fixed-direction exception: if Qd=d, the orbit has only one direction and the argument gives only m_j>=2. A geometric reflection by itself never supplies a distinct incident wave.

## 7. Cyclic character refinement for individually invariant complete obstacles

Suppose now that both COMPLETE obstacles are individually invariant under the SAME rotation R of order N about an axis through o, and d is not on that axis, so its orbit d_l=R^l d, l=0,...,N-1, has N distinct directions. Original equality at d is still the only data hypothesis. The full C and the common material are retained; invariance of A_j alone is insufficient.

The orbit lies in the affine direction plane a dot e=a dot d, where a is the axis unit vector. Thus all 2N actual fields and their conjugates are independent by RANK and Lemma 3. The unique active K is invariant as above, and now each Omega_j is individually invariant.

Center the domain by subtracting o. For each j define the centered physical fields

    W_(j,l)(y)=exp(-ik d_l dot o) U_(j,d_l)(o+y).

The phases merely normalize their actual unit-plane incident parts to exp(ik d_l dot y). By COV,

    W_(j,l)(y)=exp(-ik d dot o) U_(j,d)(o+R^-l y).

Define T v(y)=v(R^-1 y), omega=exp(2 pi i/N), and

    V_(j,q)=(1/N) sum_(l=0)^(N-1) omega^(-q l) W_(j,l),
    E_(j,q)={v in E_j centered at o:T v=omega^q v},

where q is taken modulo N. Rotation preserves H_0^1 and the weak Helmholtz equation, even for a rough invariant defect. The displayed covariance gives T W_(j,l)=W_(j,l+1), so

    T V_(j,q)=omega^q V_(j,q),
    T conjugate(V_(j,-q))=omega^q conjugate(V_(j,-q)).

The discrete Fourier matrix is invertible. Consequently the 2N fields

    {V_(j,q), conjugate(V_(j,-q)):q=0,...,N-1}

remain linearly independent on the defect. For each q the indicated pair consists of two independent members of the SAME complete character sector E_(j,q). Therefore

    dim_C E_(j,q)>=2 for EVERY q.                             (SECTOR)

This is stronger than the total count m_j>=2N: a defect whose total multiplicity is at least 2N is still excluded if even one character sector has dimension zero or one. The field independence is physical and exterior; an arbitrary choice of cavity eigenvectors is not substituted.

Character sectors are NOT asserted for a symmetry that only exchanges the two domains. Such a map sends E_1 to E_2 and cannot be used as T on one fixed defect without an additional individually invariant subgroup.

## 8. Hostile tests, scope, and first open arrow

1. Dropping the nullity correction r in the single-obstacle RANK theorem for arbitrary direction sets is false for actual obstacles. The independent R2 construction in phase_080/tasks/R2/STATIC_SPECTRAL_COUNTERTEST.md gives two whole analytic nodal walls of a finite positive cosine sum and a genuine nonempty separated common background C. For its symmetric finite direction support S=-S, the nonzero incident coefficient vector belongs separately to both N_(D1)(S) and N_(D2)(S), so each nullity is at least one. Equality of those two nullspaces is NOT asserted. Its entire actual total field for the finite sum is real; the corresponding total-field/conjugate relation is exact by linearity of the constituent actual physical solutions. The example does NOT supply separate matching of every constituent plane and therefore is not a counterexample to COUNT with its full matching hypotheses. The finite sum is an AUXILIARY incidence and is not the original unit single plane. The R2 artifact is a diagnostic dependency only, not used to prove RANK, COUNT, ORBIT, or SECTOR. An independent preliminary cosine-quadrature construction was derived here before reading R2, then deliberately not duplicated after coordination.

2. Symmetry of only the active body cannot propagate the actual far field through an arbitrary nonsymmetric retained C. COV transforms the complete D. The proof therefore imposes complete-pair symmetry when invoking ORBIT, and complete individual symmetry when invoking SECTOR.

3. A reflection exchanging two off-center equal-radius balls while fixing d does not produce a second direction. To make the diagnostic concrete, take d=e3 and ball centers +/-a e1. The reflection x1 -> -x1 swaps the balls but fixes d. Translation covariance gives

       f_+(theta;d)=exp(-ik a theta_1)f_0(theta;d),
       f_-(theta;d)=exp(+ik a theta_1)f_0(theta;d).

   These full far fields are unequal when a>0: otherwise the nonzero continuous f_0 would be supported on the finite union of latitude circles where sin(ka theta_1)=0, which has empty interior. A single incident plane cannot have zero scattered far field for a nonempty sound-soft ball, since its nonzero boundary value contradicts Rellich. This tests the false inference that exchange symmetry itself gives matching data or a new direction. It is NOT a same-data counterpair.

4. Finite-eigenspace reasoning is classical Schiffer methodology. The source review described separately confirms that general pedigree. No global novelty priority is claimed for a finite-incidence spectral count or cyclic characters. The exact new-stage argument being exposed for independent checking is the physical relation-kernel identity and its use with an actual symmetry orbit while retaining every wall.

The first unproved original arrow is: for an arbitrary matched one-plane pair, derive another independent physical direction or a restrictive property of its complete defect eigenspace without assuming a geometry symmetry or changing the original input. The unrestricted original hypotheses provide neither the finite group nor a spectral-sector deficiency. For S={d}, the exact rank formula returns two actual phases and does not yield an original contradiction by itself.

## 9. Reproduction and review boundary

The argument is symbolic and self-contained relative to D1-D2. Inspect the physical covariance normalization, the full-wall translation-line argument, and the bijection between relation coefficients and N_D(I); then apply the exact rough-defect dependency to the unchanged original pair. The R2 whole-wall construction is separately reproducible from its exact rational script. No numerical residual, finite-mode equality, model consensus, author-side verifier, or new data collection is used as proof of the original target.

All output files are confined to phase_080/tasks/R4. No verifier was called by this role; only root may submit the frozen complete scoped statement. The original problem remains UNRESOLVED.
