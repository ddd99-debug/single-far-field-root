### 1. Precise exterior-scattering inputs and their applicability

The following inputs are the sound-soft specialization of Annalena Albicker
and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on
unbounded domains*, Inverse Problems 36 (2020), 085014, DOI
10.1088/1361-6420/ab98a3, published version (not the March preprint).
They apply to bounded Lipschitz obstacles with connected complete exterior
in dimensions two and three. Our complete smooth obstacles satisfy these
hypotheses. No internal Dirichlet nonresonance is imposed in the parts used.

* Lemma 2.1, pp.3–4, and the exterior solution framework: each f∈H^{1/2}(Γ)
  has a unique radiating exterior Helmholtz solution. Bounded dependence
  in H¹ on bounded exterior subdomains follows from the exterior
  representation and bounded DtN map detailed below; it is not presented here as a separate verbatim clause
  of Lemma 2.1. Interior elliptic regularity gives higher norms away from
  the wall. The paper uses this solution framework and regularity in the
  proof of Theorem 5.3(a), p.13, for separated-boundary compactness.
* Equation (2.4), p.4, uses 1/(4π) in dimension three, exactly FF4.
  Equation (2.5) and the paragraph following it state unitarity of
  I+2ik|C₃|²F=I+ikF/(8π²), with no interior nonresonance restriction.
* Theorem 3.2(a),(b),(d),(e), p.5, gives
  F_j=-G_jΛ_j^†G_j^†; compactness and injectivity of G_j with dense range;
  self-adjoint positivity and coercivity of Λ_{j,i}; and compactness of
  Λ_j-Λ_{j,i}:X_j→Y_j. Theorem 3.2(c), the part concerning a real layer
  inverse, is not used.
* Equation (3.5), pp.6–7, gives H_j=Λ_j^†G_j^†. To check the constant
  directly, the far field of the single-layer potential is
  ∫Γ_j exp(-ikθ·y)q(y)dS_y in FF4. Thus H_j^†=G_jΛ_j by exterior
  uniqueness, and taking dual adjoints gives the stated identity.

The same operators occur in Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1, §§3.1–3.2. Their Lemma 3.3(a),
Lemma 3.4(1),(2), and Lemma 3.5 preserve the interior kernels. Their far
field has coefficient 1/r, so F_here=4πF_there and G_here=4πG_there;
their -4πGΛ^†G^† factorization becomes exactly the factorization above.
Their scattering coefficient ik/(2π) becomes ik/(8π²). Their Theorem 3.7,
Lemma 3.8, and Theorem 3.9 control the spectral tail, not a prescribed
angular point evaluation. They are contextual checks, not additional
black-box steps in this proof.

For clarity about the standard norm identifications: choose any original
Hilbert Riesz map J₀:X₊→Y₊ satisfying ⟨q,J₀r⟩=(q,r)_{X₊}. Then
J₀^{-1}J is bounded positive self-adjoint and bounded below. Its range is
closed; the orthogonal complement of its range is its zero kernel, so
the range is also dense. It is onto. This proves the asserted isomorphism
property of J and equivalence of the J norm, without making a claim about
Λ₊ or Λ₋ at the real wave number.

For later use of exterior continuity, Chandler-Wilde, Graham, Langdon,
and Spence, Acta Numerica 21 (2012), Theorems 2.15, 2.21 and 2.31
supply the bounded exterior DtN map N_ext:H^{1/2}→H^{-1/2}, the
representation w_f=D_k f−S_k N_ext f by volume layer potentials,
and boundedness of these potentials into local H¹. Hence
||w_f||_{H¹(K)}≤C_K||f||_{H^{1/2}} for every fixed bounded exterior
truncation K. The complete definitions, source locations, and applicability
checks, including the absence of an interior eigenvalue restriction, are
in Source Addendum A below. Differentiated kernels away from the wall
or the interior estimates in Addendum B give every fixed higher norm
on separated annuli. This supplies exterior continuity without an
unspecified radiation-condition graph.

### 2. The two-obstacle factorization is a direct identity

Because Γ₊ is a positive distance outside closure(D₋), local regularity
makes P bounded into H^s(Γ₊) for every fixed s. The embedding into
H^{1/2}(Γ₊) is compact. The solution outside D₋ and the solution outside
D₊ with datum Pf coincide outside D₊ by exterior uniqueness. Therefore

    G₋=G₊P,                 G₋^†=P^†G₊^†.

Substitution into the two exact factorizations gives

    Δ=G₊(Λ₊^†-PΛ₋^†P^†)G₊^†.                                   (9)

In particular this is not subtraction of two one-sided inequalities.
From the adjoint definitions,

    (G₊^†g,q)_J=⟨G₊^†g,Jq⟩=(g,G₊Jq)=(g,Tq),

so T*=G₊^† exactly. Equation (9) is Δ=TBT*. The operator
A₊=I+J^{-1}(Λ₊^†-J) is identity plus compact. The term
J^{-1}PΛ₋^†P^† is compact, and hence B=I+compact and Q_b=I+K_b.
T is compact and injective because J is an isomorphism and G₊ has those
properties. None of these arguments divides by Λ₊, Λ₋, or a shell operator.

### 3. Unitarity repairs the adjoint column, with an explicit correction

Both S₊ and S₋ are unitary. As a useful check on normalization, a smooth
Herglotz wave has outgoing and incoming radial coefficients
2πg(θ)/(ik) and -2πg(-θ)/(ik), respectively. Its outgoing coefficient
after scattering is (2π/(ik))(I+ikF/(8π²))g. Conservation of flux gives
the stated unitary normalization.

Since F₊=-T A₊T*,

    C=(I-iαF₊*)Δ
      =(I+iαT A₊*T*)TBT*=T(B+iαA₊*T*T B)T*=TB_cT*.               (10)

T*T is compact, so B_c=I+compact and Q_c=I+K_c. In particular the
exceptional middle operators of the bare and corrected comparisons have
been defined separately; their spectral spaces are not identified.

Set U=S₊*S₋, which is unitary. Then

    C=(U-I)/(iα),
    C*=S₋*Δ=Δ*S₊,                  C=Δ*S₋.                         (11)

Thus C is normal and has the usual optical identity C-C*=iαC*C.
All far-field kernels are smooth in both angular arguments. Identity plus
such an operator acts continuously on angular distributions. Identities
(9)–(11) extend to δ_d by distributional continuity (or by smooth cap
approximations). If Δδ_d=0, (11) gives Cδ_d=C*δ_d=0 without any claim
about another measured incidence.

More explicitly, with f=F₋δ_d=F₊δ_d, the lawful adjoint relation is

    Δ*(δ_d+iαf)=0,
    Δ*δ_d=-iαΔ*f,                (Re Δ)δ_d=-(iα/2)Δ*f.             (12)

The bare adjoint column Δ*δ_d=0 does not follow from this calculation.
Neither equality of other columns nor equality of Green kernels was used.

For completeness, actual sound-soft reciprocity adds a different adjoint
column. The identity F_j(θ;η,k)=F_j(-η;-θ,k) is stated and applied in
Xu–Zhang–Zhang, arXiv:1709.07878v1, p.14, immediately before (4.8).
It is unchanged by the common FF4 rescaling. Under Δδ_d=0 it gives

    (Δ*δ_{-d})(θ)=conjugate(Δ(-d;θ))
                 =conjugate(Δ(-θ;d))=0.                           (12a)

This is an adjoint row consequence, not Δδ_{-d}=0. It is not needed for
the proposition. In particular it does not replace either of the distinct
middle operators Q_b,Q_c by the other.

### 4. An actual finite-dimensional exception, with the correct projection

We record the small spectral argument used here. If Q=I+K with K compact
self-adjoint on a Hilbert space and 0<c<1, the eigenspaces of Q below c
have finite total dimension. Otherwise choose infinitely many orthonormal
eigenvectors; their K eigenvalues have absolute value greater than 1-c,
contradicting compactness. On the orthogonal complement of their span,
(Qx,x)≥c||x||². To see that no negative direction below c is omitted,
compress K to that complement. If its Rayleigh infimum is below c-1<0,
a minimizing unit sequence has a weak limit x and K converges strongly
along the sequence. The infimum is (Kx,x); its negativity forces ||x||=1,
since normalization of a shorter x would give a smaller quotient. Varying
x gives an eigenvector below c-1, a contradiction. This also covers a
negative eigenvalue of infinite multiplicity, which compactness excludes.

Apply this argument to Q_b and Q_c. Splitting q=T*g orthogonally into
E_a and E_a^⊥ yields

    (Q_aq,q)_J
      ≥ c||q||_J²-Σ_l(c-λ_{a,l})|(q,e_{a,l})_J|².

But (q,e_{a,l})_J=(g,T e_{a,l})=(g,v_{a,l}), which proves (1).
In particular g⊥T E_a means exactly T*g⊥E_a in the J inner product.
The correct angular exception is the image T E_a. Taking arbitrary
preimages of middle eigenvectors under G₊^† would not prove this implication.

### 5. A bounded volume-source representation of T

Choose radii r₀<r₁<R with closure(D₊)⊂B_{r₀}. Let η be a smooth radial
cutoff equal to zero on B_{r₀} and one outside B_{r₁}. For e∈X, let w_e
be the radiating exterior solution with datum Je on Γ₊. The function
ηw_e extends by zero to all of R³. Define

    W e=-(Δ_x+k²)(ηw_e)
        =-2∇η·∇w_e-(Δ_xη)w_e.                                    (13)

It is supported in r₀<|x|<r₁. Exterior continuous dependence and local
regularity show ||We||_{L²}≤C||e||_J; W is linear and bounded.
Since (Δ_x+k²)Φ_k=-δ, both ηw_e and Φ_k*(We) solve the same global
inhomogeneous equation and are outgoing. Their difference is an entire
outgoing homogeneous solution and is zero by the exterior uniqueness
and continuation underlying the cited scattering framework. Thus

    T e(θ)=G₊Je(θ)=∫_{B_R} exp(-ikθ·x)We(x)dx.

This is (2). It also proves smoothness of T e and boundedness of every
fixed angular derivative. If I:H¹(B_R)→L²(B_R) is the bounded embedding,
H_{R,0}=I H_R and T=H_R* I* W. Thus range(T)⊂range(H_R*), with the
Sobolev/Riesz identification I* explicitly accounted for. I* is determined
by (h,I*f)_{H¹}=(Ih,f)_{L²} for all h∈H¹; equivalently it is the weak
Neumann solution operator for 1-Δ_x on B_R.

The same cutoff construction for G₊ alone shows that G₊^†δ_d is defined
as an element of X, and (2) identifies this element as W*p. Passing to
the limit in H₊=Λ₊^†G₊^† gives

    Λ₊^†q_d=p|Γ₊.

Since the smooth function p has modulus one, this trace is not zero and
q_d≠0. No injectivity of Λ₊^† has been asserted or needed.

### 6. The exact source-approximation criterion and the mass normalization

For z∈H¹(B_R), the angular function H_R*z has the smooth representative

    (H_R*z)(θ)=(z,exp(ikx·θ))_{H¹(B_R)}.

Differentiating this expression in θ is legitimate because the domain is
bounded and all derivatives of the plane are bounded there. In particular

    (p,z)_{H¹}=conjugate((H_R*z)(d)).                               (14)

The orthogonal complement of closure H_R(V^⊥) consists exactly of the
z for which H_R*z∈V: this follows by writing
(H_Rg,z)=(g,H_R*z) for every g∈V^⊥. Orthogonal projection onto a closed
Hilbert subspace then proves (3) from (14). This criterion retains the
entire dual nullspace; if H_R*z=0, (14) already gives (p,z)=0.

For an arbitrary finite V satisfying (3), take any sequence h_n∈V^⊥
whose Herglotz fields converge to p in H¹. The difference of those fields
and p solves Helmholtz on B_R. The interior point estimate at the center
therefore gives ∫h_n=H_Rh_n(0)→p(0)=1. Dividing h_n by its nonzero
mass for sufficiently large n preserves V^⊥ and the H¹ limit and gives
mass exactly one. This also proves the mass assertion for a finite V
whose members themselves need not have smooth representatives.

For the constructive sufficiency used in this candidate, assume V is
finite dimensional, smooth, and each v∈V vanishes at d. Let ρ_ε be
smooth, nonnegative densities of mass one supported in shrinking spherical
caps about d. Then H_Rρ_ε→p uniformly with each fixed spatial derivative,
and hence in H¹(B_R). For an angular orthonormal basis u₁,...,u_m of V,

    (ρ_ε,u_l)→conjugate(u_l(d))=0.

It follows that h_ε=(I-projection_V)ρ_ε still has H_Rh_ε→p, and its
mass m_ε=∫h_ε tends to one. For all sufficiently small ε put
g_ε=h_ε/m_ε. These densities belong to V^⊥, have mass exactly one,
and give H_Rg_ε→p. The normalization is by mass, never by L² norm.
The cap L² norms diverge; subtraction of terms tending to zero and
division by m_ε→1 do not change that fact.

Conversely, for e∈X with v=Te∈V, (2) implies

    (H_Rg,We)_{L²}=(g,v)=0              for g∈V^⊥,
    (p,We)_{L²}=(q_d,e)_J=conjugate(v(d)).                          (15)

Thus a nonzero v(d) is an obstruction to every possible sequence in
V^⊥, not merely to the naive projection of one chosen cap sequence.

### 7. Matching forces the strict-coercivity obstruction

Suppose Δδ_d=0. Equation (9), or cap limits and (2), gives T Bq_d=0;
injectivity of T implies Bq_d=0. Equations (10)–(11) similarly give
B_cq_d=B_c*q_d=0, so Q_cq_d=0. Since c>0, q_d∈E_c. Taking e=q_d in
(15) proves (5). For g∈V_c^⊥, the Cauchy–Schwarz inequality gives

    ||p-H_Rg||_{H¹} ||Wq_d||_{L²}
       ≥ |(p-H_Rg,Wq_d)_{L²}|=||q_d||_J².

The denominator is positive: Wq_d=0 would give Tq_d=0 by (2), then
q_d=0. This proves (6).

For the bare comparison, (Q_bq_d,q_d)_J=Re(Bq_d,q_d)_J=0. If
projection_{E_b}q_d were zero, the coercive estimate on E_b^⊥ would
give 0≥c||q_d||_J², impossible. Thus e_b≠0 and
(q_d,e_b)_J=||e_b||_J². Equations (15) and Cauchy–Schwarz prove the
claimed bare obstruction and lower bound.

The finite correction terms can also be seen without a closure argument.
At the prescribed point the limit of (1) is

    Re C(d,d) ≥ c||q_d||_J²
                     -Σ_l(c-λ_{c,l})|v_{c,l}(d)|².                (16)

Under matching, q_d is entirely in the zero eigenspace of Q_c. For every
eigenbasis above, v_{c,l}(d)=0 when λ_{c,l}≠0, and

    Σ_{λ_{c,l}=0}|v_{c,l}(d)|²=||q_d||_J².

Thus the retained zero-mode correction in (16) cancels the coercive term
exactly. It cannot be dropped as a harmless finite-dimensional error.

For the assertion about any other strict-coercivity exception V, suppose
H_Rg_n→p with g_n∈V^⊥. Equation (2) gives T*g_n→q_d≠0. For a=b the
limiting quadratic form is Re(Bq_d,q_d)_J=0; for a=c it is
(Q_cq_d,q_d)_J=0. The presumed lower bound would give
0≥c₀||q_d||_J², a contradiction. This comparison does not require
identifying V with T E_a or assuming that its members are smooth.

### 8. The nonnegative angular space permits approximation but keeps the kernel

By (1), A is positive on V_c^⊥. Its negative eigenspace is therefore
finite dimensional: more than dim(V_c) mutually orthogonal negative
eigenvectors would have a nonzero linear combination in V_c^⊥, where
their strictly negative form contradicts (1). Compact self-adjointness
and the negative-Rayleigh-quotient minimization argument of Section 4
show that A is nonnegative on V_ang^⊥.

If Aψ=λψ with λ<0, then

    ψ=λ^{-1}T Q_cT*ψ ∈ range(T).

This proves V_ang⊂range(T), including its smoothness and the range
condition in (3). Under matching Aδ_d=0 by (11), and self-adjointness
gives λ conjugate(ψ(d))=(δ_d,Aψ)=(Aδ_d,ψ)=0. Hence ψ(d)=0.
Section 6 supplies mass-one g_n∈V_ang^⊥ with H_Rg_n→p.

Equation (2) gives T*g_n→W*p=q_d in X. The exact middle factorization
gives, even though ||g_n||_{L²} is unbounded,

    (A g_n,g_n)=(Q_cT*g_n,T*g_n)_J→(Q_cq_d,q_d)_J=0.

This proves (7) and rules out a positive coercive lower bound on
V_ang^⊥ in the matching case. Since every function in V_ang vanishes
at d but Tq_d does not, V_c is not contained in V_ang. No assertion
that either angular space is the full shell eigenspace has been made.

### 9. Continuity of the quantities actually used; scoped source consequence

If H_Rg_n→p in H¹(B_R), the incident trace on either original wall
converges in H^{1/2}. Since the difference of incident fields solves the
homogeneous Helmholtz equation on B_R, interior estimates improve this
to convergence in every fixed higher norm on a neighborhood of the walls.
The corresponding exterior scattered fields converge in local H¹ by
the exterior solution estimate; their far fields converge because
F_jg_n=-G_j H_jg_n. Normal traces converge in H^{-1/2} by the weak
Green formula for Helmholtz solutions, and in higher norms when the
higher incident trace regularity is used. P and all bounded layer maps
in (9) are continuous in their stated spaces.

Most importantly, T*g_n converges by the bounded map W* in (2).
Consequently both diagonal quadratic forms in (1) converge via their
middle factorizations. Convergence of Δg_n alone would not justify a
diagonal pairing with unbounded g_n, so it has not been used that way.

Apply (1) for the bare comparison to smooth caps about d and use the
middle factorization to pass to the limit. The left side tends to
Re Δ(d,d). If all v_{b,l}(d) vanish, the finite correction terms vanish,
giving (8). The corrected version uses C(d,d) in the same calculation.
These conclusions require the stated evaluations of the actual spaces;
finite dimensionality alone does not establish those evaluations.

This completes the proof of the proposition.

## Coverage and the remaining N arrow

The operators above use both complete original obstacles and only the
known zero column as data. They keep all real-frequency kernels. The
conditional obstruction is specific to these physical boundary and
scattering maps; it is not an abstract Hilbert-space example offered as
a realization of a shell. In particular (5), (6), and the exact
zero-mode payment in (16) are additional mathematical content beyond
rewriting a source as a member of a finite-dimensional range.

The remaining uniqueness issue is still to exclude Bq_d=0 for the actual
fixed unit source by further geometric or source information. In the
matching case this is exactly the original zero-column condition because
T is injective. The present construction supplies no new reason that a
general nonsymmetric CB pair cannot have that condition. Requiring the
strict-coercivity exception to vanish at d would exclude it, but that is
a new hypothesis, and the matching hypothesis instead produces the
explicit nonvanishing vector (5). Removing only negative angular modes
does not remove q_d. The probe therefore identifies a concrete limitation
of the proposed transfer and leaves general N/CB/SC open.


## Inspected scattering-source register and scope audit

## Load-bearing source register

**AG2020-published.** Annalena Albicker and Roland Griesmaier,
*Monotonicity in inverse obstacle scattering on unbounded domains*,
Inverse Problems 36 (2020), 085014 (27 pages),
DOI 10.1088/1361-6420/ab98a3.

The original inspected files are
../../literature/papers/Albicker_Griesmaier_2020_published.pdf and the
already extracted sibling .txt. Read directly the 17:08Z author round: setup §2;
Lemma 2.1 and its proof; (2.4)–(2.5) and the scattering-operator paragraph;
Theorem 3.2(a–e) and its proof reference; (3.5); Theorem 4.1 and its full
proof with Lemmas 4.2–4.3; Lemma 5.2; Theorem 5.3 and its full proof;
Theorem 5.5, Remark 5.6, and the opening proof showing the extra spectral
hypotheses. The paper header records received 11 March, revised 17 May,
accepted 2 June, and published 20 August 2020.

The complete relevant imports and applicability checks are:

1. Lemma 2.1, printed pp.3–4: on the exterior of the indicated bounded
   Lipschitz obstacle with connected complement, H^{1/2} Dirichlet data
   (and H^{-1/2} Neumann data for the paper's other component) have a
   unique radiating weak Helmholtz solution. Only the pure Dirichlet case
   is used. Our full smooth obstacles satisfy these hypotheses. Bounded
   dependence and separated-boundary regularity are derived/used as
   explained in candidate proof §§1–2, not misquoted as verbatim extra
   clauses in Lemma 2.1.
2. Equation (2.4) and the paragraph after (2.5), p.4: in dimension three
   the coefficient is 1/(4π), and I+2ik|1/(4π)|²F is unitary. Hence the
   exact coefficient in this project's angular L² normalization is
   α=k/(8π²). All angular measures here are ordinary surface measure.
   Neither unitarity nor exterior solvability imposes interior
   Dirichlet nonresonance.
3. Theorem 3.2(a),(b),(d),(e), p.5: F=-GΛ^†G^†; G is compact, injective,
   and has dense range; Λ_i is self-adjoint and coercive as a map
   H^{-1/2}→H^{1/2}; Λ-Λ_i is compact in those spaces. Candidate §1
   expands the operators and all adjoints. The proof in the original
   paper points to its reference [31], Lemmas 1.13–1.14 and Theorem 1.15.
   That reference is recorded as the paper's proof source, not falsely
   reported as a book independently read the 17:08Z author round. The real-frequency
   inverse in 3.2(c) is deliberately not an import.
4. Equation (3.5), pp.6–7: H^†=GΛ, equivalently H=Λ^†G^†, with the
   sesquilinear Sobolev duality used by the paper. The candidate also
   derives this identity directly from the single-layer far field and
   exterior uniqueness. It is not inverted at the real wave number.
5. Theorem 5.3(a) proof, p.13: the separated-boundary trace of an exterior
   solution is compact and intertwines the two boundary-to-far-field
   maps. The candidate uses this mechanism for the actual strict nesting
   and derives the nested difference directly. It does not subtract
   same-direction inequalities for two obstacles.

The source's Theorem 4.1 concerns localized sequences avoiding an arbitrary
finite angular space; it does not prescribe their Herglotz limit as p.
Theorem 5.3 concerns the form Re F+H_B*H_B for an interior test domain,
not the bare two-obstacle difference. Both were inspected for their
mechanism, and neither is silently substituted for the candidate's
two-obstacle calculation. Theorem 5.5 has explicit internal nonresonance
assumptions even in its pure Dirichlet specialization; it is not used.

The p.13 preimage description of the finite angular exception does not
by itself prove the needed orthogonality implication. Candidate §4 fixes
the issue with the actual image V=T E and the exact equality
(T*g,e)_J=(g,Te), after using J=Λ_{+,i} as the trace-space Riesz map.
This is an audit of that proof interface, not a claim that the published
shape characterization is false.

**AG2020-preprint (comparison only).** The inspected local files are
../../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.pdf and .txt.
The cover says March 2020 and the mathematical title page says
11 March 2020. Theorem 3.2 and the complete relevant Theorem 5.3(a)
argument were compared the 17:08Z author round. The finite-preimage wording is also
present there. No preprint statement replaces the published version.

**XXZ2017v1.** Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1 (22 September 2017).
Original files: ../../literature/papers/1709.07878v1.pdf and .txt.
Read directly the 17:08Z author round: §3 including Lemma 3.1, Remark 3.2, Lemmas
3.3–3.5 and proofs, Theorem 3.7 and full proof, Lemma 3.8, Theorem 3.9
and proof; also the reciprocity formula on p.14 immediately before (4.8).

Its sound-soft setting is a bounded C² obstacle with connected complete
exterior, covered by the original smooth pair. The data-to-pattern G maps
H^{1/2} boundary data to the coefficient of exp(ikr)/r. Lemma 3.3(a)
states F_old=-4πG_old Λ^†G_old^†; Lemma 3.4(1),(2) states imaginary-layer
coercivity and compact real-minus-imaginary difference; Lemma 3.5 keeps a
finite far-field kernel. Since F=4πF_old and G=4πG_old,

    4π(-4πG_oldΛ^†G_old^†)=-GΛ^†G^†.

The old scattering coefficient ik/(2π) likewise becomes ik/(8π²).
Theorem 3.7 assumes a compact normal operator with a coercive-plus-compact
middle factor and finite kernel of the exterior adjoint; it obtains only
a finite number of bad-sign eigenvalues. Lemma 3.8 and Theorem 3.9 give
the sound-soft real-part and normalized spectral-tail consequences.
None of those results controls evaluation at the fixed d, so they are
comparison/context, not black boxes for source separation.

The exact reciprocity statement used only in candidate (12a) is
F(θ;η,k)=F(-η;-θ,k) for all θ,η∈S². Multiplying both sides by 4π leaves
it unchanged. This gives Δ*δ_{-d}=0 from the one zero incidence column;
it does not give an additional zero incident column.

The arXiv theorem search was run with the complete sound-soft
factorization/coercivity statement. It returned 1709.07878 with a
theorem labelled 'Theorem 9' by the search index, about the complete
eigensystem, plus irrelevant results. That index label is not substituted
for the paper's own numbering. The exact factorization, definitions, and
proofs were taken from the inspected local text. A fresh primary-page
read at https://arxiv.org/abs/1709.07878 showed only v1 in the submission
history. The DOI web-open for AG2020 returned an access error; the local
published text was available and used. The access error says nothing
about correctness or the existence of later literature. The helper's
earlier no-corrigendum search remains advice, not a new exhaustive audit
by this author.

## Standard analytic steps and what is actually derived

The candidate states the trace spaces and the adjoint conventions before
using them. Its imaginary-layer Riesz isomorphism is justified by a
bounded-below positive operator with closed dense range. The required
finite spectral cutoff is proved with compactness and a negative
Rayleigh-quotient minimization; no unnamed full spectral theorem is
needed as an extra carrying import. The general dual closure criterion
uses the equality between the annihilator of a range and the kernel of
the adjoint, which is derived from the defining inner product, followed
by projection onto a closed Hilbert subspace. The constructive direction
for the actual smooth finite spaces is proved separately with cap
densities and an exact mass-one correction.

The cutoff identity T=H_{R,0}*W is derived in candidate §5, with
W e=-(Δ_x+k²)(ηw_e). Its sign uses (Δ_x+k²)Φ_k=-δ. The outgoing
homogeneous uniqueness step is the same standard Green/Rellich step
explicitly used in AG2020 Lemma 4.2, p.8: an entire outgoing homogeneous
solution is zero. This is distinct from interior Dirichlet uniqueness,
which can fail at the retained real-frequency resonances.

The H¹→boundary and normal-trace continuity in candidate §9 uses the
usual Sobolev trace H¹→H^{1/2} on a smooth hypersurface, and the weak
normal trace estimate H¹ plus Δu∈L²→H^{-1/2}. For a Helmholtz solution,
Δu=-k²u; the normal estimate follows directly by testing Green's formula
against a bounded H¹ lift of each H^{1/2} trace. Local smoothness of
incident-field limits near an interior wall follows from interior
elliptic estimates. These hypotheses hold on collars of the full
original walls because B_R contains closure(D₊) with a positive gap.

## Narrow logical test of the bare adjoint inference

This is a two-dimensional matrix test of an algebraic lemma, not an
obstacle, a shell, or a counterexample to the uniqueness target.
For any α>0 let

    S₊ = [[0,1],[1,0]],       S₋ = [[0,-1],[1,0]],
    F_j=(S_j-I)/(iα),         Δ=F₋-F₊.

Both S_j are unitary, and therefore each F_j is normal with the required
unitary-scattering circle normalization. Explicitly,

    Δ = [[0,2i/α],[0,0]],
    Δ e₁=0,                  Δ*e₁=(0,-2i/α)≠0,
    C=S₊*Δ=diag(0,2i/α),    C e₁=C*e₁=0.

If the two directions are exchanged by R=S₊, the reciprocal algebra
S_j^T=R S_j R also holds. The allowed opposite-row identity is
Δ*e₂=0. Thus unitarity (even with this reciprocal matrix symmetry) does
not imply the bare same-direction adjoint column vanishes. This test is
used solely to reject that inference. The candidate's finite-codimension
limitation is independently derived from the actual physical maps.



# Analytic and functional-analytic source addendum

This addendum forms part of the submitted proof. Its notation agrees with
the statement, except that the auxiliary volume domains and layer potentials
introduced here are explicitly local to this addendum. No internal project
fact is used. References to other audit reports are source-discovery records,
not mathematical dependencies.

## A. Exact additional primary source and exterior continuity

Source CWGLS2012: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
and Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. The inspected original is the full published
author/repository PDF archived as
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf, with its
existing text extraction. The author-hosted original is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.
The archived copy includes a repository cover: printed page p is its
one-based PDF page p−87.

Here are the precise imported specializations, with their definitions and
locations. In this paragraph only, let O be a bounded Lipschitz open set
with connected exterior, Γ=∂O, and let n point out of O. Let
S_k q(x)=∫Γ Φ_k(x−y)q(y)dS_y and
D_k f(x)=∫Γ ∂_{n(y)}Φ_k(x−y)f(y)dS_y be the volume single- and
double-layer potentials. They are distinct from the scattering operators
S_j in the proposition. Their kernel is Φ_k=e^{ik|x−y|}/(4π|x−y|).

1. Theorem 2.10, printed p.106, together with the exterior problem (2.12)
   on p.105: for every k>0 and f∈H^{1/2}(Γ), there is a unique radiating
   Helmholtz solution w_f∈H¹ locally up to the full exterior boundary,
   smooth in the open exterior, with trace f. Its normal trace is defined
   by the weak Green formula described below. The existence proof refers
   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
   were inspected on pp.126–127. They use a combined-potential argument,
   with no exclusion of interior Dirichlet eigenvalues.
2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
   map N_ext:H^{1/2}(Γ)→H^{-1/2}(Γ), N_ext f=∂_n w_f. Its definition and
   derivation are on pp.128–129, equations (2.84)–(2.85). The proof uses
   combined-potential invertibility from Theorem 2.27, not invertibility
   of the real single-layer boundary operator. The boundedness assertion
   holds for every real k>0.
3. Theorem 2.21 and equation (2.48), printed p.117, give
   w_f=D_k f−S_k N_ext f in the exterior. The surrounding proof derives
   it from Green representation on a truncated exterior and the radiation
   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
   χS_k:H^{-1/2}(Γ)→H¹(R³) and
   χD_k:H^{1/2}(Γ)→H¹(O) and H¹(R³\closure(O)), for a smooth compact
   cutoff χ equal to one near closure(O). Consequently for every bounded
   truncation K of the exterior, with its boundary collar included,

       ||w_f||_{H¹(K)} ≤ C_K ||f||_{H^{1/2}(Γ)}.

   This last inequality is a consequence of the displayed representation
   and the two bounded potential maps, not a quotation of an unstated
   clause of AG2020 Lemma 2.1. It supplies all exterior continuous dependence
   used in proof §§1,2,5,9 and avoids needing to assert closure of a
   radiation-condition graph without specifying its topology.
4. On sets a positive distance from Γ the differentiated potential kernels
   are smooth, with uniformly bounded Sobolev norms as functions of y.
   Differentiation of the duality integrals therefore gives bounded maps
   f↦w_f into every fixed C^m norm on such sets. In particular P is
   bounded into H^s(Γ₊) for every fixed s. Compactness into H^{1/2}(Γ₊)
   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
   for H^t(Γ)→H^r(Γ), −1≤r<t≤1; taking t=1,r=1/2 is sufficient.
5. Lemmas 2.5–2.8, printed pp.105–106, state the radiating far-field
   expansion and Rellich's zero-flux/zero-far-field uniqueness on the
   connected exterior. An entire radiating homogeneous Helmholtz solution
   is zero: its interior Green identity on a ball makes the imaginary
   outgoing flux zero, Lemma 2.8 makes it zero outside the ball, and
   interior continuation makes it zero everywhere. Interior analyticity
   and continuation are explicitly used in the proof of Theorem 2.4,
   p.104. Only the connected-domain conclusion is used here. The far-field
   normalization in CWGLS is e^{ikr}/r; thus its far field equals our
   FF4 far field divided by 4π. Vanishing is invariant under that factor.

Every geometry used here is a full original smooth bounded obstacle with
connected exterior. The exterior estimates do not require a nontrapping,
star-shaped, simply connected, or nonresonant interior. They are estimates
at the fixed k, with constants allowed to depend on that k and the domain.
The source refers to McLean, Costabel, and Colton–Kress for some foundational
potential and trace theorems. Their uninspected book/paper proofs are not
claimed as directly read; the exact published statements actually used
above were read in CWGLS itself.

## B. Trace, duality, weak normal traces, and local regularity

CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
following it: on a Lipschitz boundary Γ, H^{-s}(Γ) realizes the continuous
sesquilinear dual of H^s(Γ), |s|≤1, via the extension of
∫Γ q conjugate(f). The map γ:H¹(O)→H^{1/2}(Γ) is bounded and has a
bounded linear right inverse L:H^{1/2}(Γ)→H¹(O). These are exactly the
spaces and the linear-first pairing used in the statement. Norms from
different local charts are equivalent; equality of such auxiliary norms
is never used. The H¹(B_R) norm for the numerical lower bound (6) is
the specified usual norm, so ||h||_{L²}≤||h||_{H¹} has constant one.

CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
and Δu∈L²(O), the weak normal trace is in H^{-1/2}(Γ) and is defined by

    ⟨∂_n u,φ⟩ = ∫_O [∇u·∇conjugate(Lφ)+(Δu)conjugate(Lφ)] dx.

The value is independent of L because two lifts differ by an H¹_0
function, which may be approximated by compactly supported smooth tests.
Cauchy–Schwarz gives

    ||∂_n u||_{H^{-1/2}} ≤ C (||u||_{H¹}+||Δu||_{L²}).

For Δu=−k²u this proves the normal-trace continuity in §9. The same
trace and lift statements apply to bounded collars of either side of
each smooth original wall. No cross-wall H² extension is inferred.

For interior regularity the needed constant-coefficient conclusion can
be derived directly. If z∈H¹(O) and (Δ+k²)z=0, choose χ∈C_c^∞(O).
As an identity on R³ after extension by zero,

    (1−Δ)(χz)=(1+k²)χz−2∇χ·∇z−(Δχ)z.

The right side is in L² and has norm at most C||z||_{H¹(O)}. The Fourier
multiplier (1+|ξ|²)^{-1} shows χz∈H². Repeating on successively smaller
cutoff supports proves ||z||_{H^m(K)}≤C_{m,K,O}||z||_{H¹(O)} for every
integer m and compactly contained smooth subdomain K. The elementary
Fourier Cauchy–Schwarz estimate

    ||∂^β h||_∞ ≤ C ||h||_{H^s(R³)},    s>|β|+3/2,

follows since ∫ |ξ|^{2|β|}(1+|ξ|²)^{-s}dξ<∞. Thus each fixed derivative
and, in particular, the value z(0) are continuously controlled on inner
subdomains. This proves the mass normalization step of §6 and incident
field convergence of §9 without assuming H¹ embeds into pointwise
continuous functions for arbitrary fields.

For the ancillary assertion about higher boundary norms in §9, the
consulted author source is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, §4.12, Theorems 4.30–4.31, printed pp.114–116,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf. The required
specialization is: on a bounded C^{m+2} domain, a zero-Dirichlet weak
solution of −Δz=f∈H^m is in H^{m+2}, with norm bounded by
C(||f||_{H^m}+||z||_{L²}). All m are nonnegative integers. Localize an
exterior difference on a bounded smooth truncation, subtract its smooth
incident lift near the obstacle and a smooth lift near the artificial
sphere, and apply this estimate successively to f=k²z plus the smooth
lift/cutoff terms. Interior estimates control the artificial-sphere data.
No inverse of −Δ−k² is invoked. The source's lower-order estimate and
proof and its higher-order statement were inspected online; its deeper
textbook proof reference was not independently read. No local full-PDF
archive of this Hunter chapter is claimed. The quantitative conclusion
needed for (1)–(8) already follows from the preceding explicit interior
and weak-trace arguments.

## C. Hilbert-space foundations actually used

Here the basic Hilbert tools can be derived within the proof instead of
being unexamined spectral or duality imports. A closed subspace M of a
Hilbert space has an orthogonal projection: for a point x, a sequence
whose distances to x tend to the infimum is Cauchy by the parallelogram
identity. Its limit m∈M minimizes the distance. Varying by real and
imaginary multiples of each vector of M gives x−m⊥M. This proves the
projection and the equality (M^⊥)^⊥=M used in §6.

The same argument proves Riesz representation. For a nonzero bounded
linear functional ℓ, its kernel M is closed. If a∉M, the nonzero vector
u=a−projection_M a spans M^⊥, because
x−ℓ(x)u/ℓ(u) belongs to M. Hence
ℓ(x)=(x,conjugate(ℓ(u))u/||u||²), with inner products linear first.
The zero functional has representing vector zero. This proves existence
and uniqueness of all Hilbert adjoints used here; in combination with
the preceding Sobolev dual identification it supplies the map J₀ used
in proof §1. It also gives ||L*||=||L|| for bounded Hilbert operators.

A compact operator between Hilbert spaces is a norm limit of finite-rank
operators: cover the image of its unit ball by finitely many ε-balls,
project onto the span of their centers, and obtain approximation error
at most ε. Taking adjoints preserves that estimate, so adjoints of
compact operators are compact. This justifies, in particular, compactness
of Λ₊^†−J after the Sobolev Riesz identifications, and of every compact
adjoint occurring in the middle operators. Products with bounded maps
are compact by direct images of convergent subsequences.

The weakly convergent subsequence used in §4 requires only the following
elementary Hilbert argument. The closed span of a given bounded sequence
is separable and has a countable orthonormal basis, obtained from a
countable dense set by Gram–Schmidt. Diagonal extraction makes every
coordinate converge. Bessel's inequality bounds the squared sum of
the limits, defining a Hilbert vector, and approximation by finite basis
sums proves weak convergence. A compact operator sends that subsequence
to a strongly convergent subsequence with limit equal to its value at
the weak limit. This gives the minimizing-sequence step written in §4.
Stationarity of the minimum under real and imaginary variations gives
the eigenvector equation. Compactness rules out infinitely many mutually
orthogonal eigenvectors whose eigenvalues have magnitude bounded below.
Thus the finite cutoff and nonnegative complement arguments in §§4,8
need no separate full spectral theorem. Diagonalization of the finite
dimensional self-adjoint restriction gives the displayed finite bases.

## D. Smooth distributions and scope of the imports

The incident map θ↦e^{ikx·θ}|Γ is smooth into H^{1/2}(Γ) with every
fixed angular derivative. The exterior estimates above and the cutoff
construction show smoothness in both variables of the far-field kernels.
The formula T=H_{R,0}*W makes evaluation of Te a bounded functional of
e, uniformly together with every fixed angular derivative. Its adjoint
extension at δ_d is therefore exactly W*p. Every distributional identity
used in §3 can alternatively be obtained by the mass-one smooth cap
sequence and these bounded maps; no delta is an L² vector and no bound
on the caps' L² norm is required.

The AG2020 source register and the XXZ2017v1 normalization/reciprocity
check accompany this addendum in the submitted proof. The latter's
reciprocity identity is supplementary only. Its single-wave uniqueness
claim for other data models is not imported. The arXiv theorem search
was repeated using complete sound-soft factorization/coercivity and
exterior-DtN statements: the former returned 1709.07878 with an index
number different from the printed numbering; the latter returned unrelated
theorems. Exact theorem numbers used here come from the inspected texts.
The arXiv primary page still lists only v1 for 1709.07878. An AG2020 DOI
open failed; its archived published original remains the mathematical
source. A targeted corrigendum search returned a correction to the distinct
2018 Griesmaier–Harrach *medium* paper, not a correction identified for
the AG2020 obstacle result. This is a targeted check, not an exhaustive
claim about the literature.

No import supplies source separation at the prescribed d. In particular,
no trace theorem, spectral tail result, or auxiliary mathematical Herglotz
test changes the single measured column or discards a real-frequency zero
mode. The proposition remains conditional on a hypothetical matching pair
where it says so, and contains no realization or general uniqueness claim.

