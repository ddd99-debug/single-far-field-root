started_at_utc: 2026-10-10T17:26:23.303444+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a126da-0324-7c10-9e76-7f5207ffb2d4
--------
user
Run_id: 20261010T172623Z_a86f8bd5cf92. Statement: Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
p(x)=exp(ik d·x). Let D₋ and D₊ be an original legal strictly nested CB pair:
each is a nonempty bounded open subset of R³ with smooth complete embedded
one-sided boundary Γ₋ or Γ₊; material, complete boundary, and own exterior
are connected; and closure(D₋) is compactly contained in D₊. No assumption is
made on a real-frequency interior eigenvalue or its multiplicity. Choose a
ball B_R centered at the origin with closure(D₊) compactly contained in B_R.
Translation of the center is unnecessary.

All angular integrals use ordinary surface area. All Hilbert inner products
are linear in their first slot. For each sign j, put
X_j=H^{-1/2}(Γ_j), Y_j=H^{1/2}(Γ_j), with sesquilinear dual pairing
⟨q,f⟩_j, linear in q, extending ∫Γ_j q conjugate(f).

Let Λ_j:X_j→Y_j be the real-frequency boundary single-layer operator with
kernel Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). Its dual adjoint Λ_j^†:X_j→Y_j is
characterized by

    ⟨q,Λ_j r⟩_j = conjugate(⟨r,Λ_j^† q⟩_j).

Let Λ_{j,i} be the analogous operator with kernel exp(-|x-y|)/(4π|x-y|).
Let G_j:Y_j→L²(S²) send an exterior Dirichlet datum f to the FF4 far field
of its unique radiating solution w, namely

    w(rθ)=exp(ikr) (G_j f)(θ)/(4πr)+O(r^{-2}).

Define G_j^†:L²(S²)→X_j by

    ⟨G_j^† g,f⟩_j=(g,G_j f)_{L²(S²)}.

For θ∈S² let s_j(·;θ) be the radiating exterior Helmholtz solution
with boundary value −exp(ik x·θ) on Γ_j, and let F_j(·;θ,k) be its
FF4 far field. The far-field operator is
F_j g(ξ)=∫S² F_j(ξ;θ,k)g(θ)dθ. Define
H_j g=(∫S² exp(ik x·θ)g(θ)dθ)|Γ_j.

For f in Y₋, let w_f be its radiating exterior Dirichlet solution outside D₋,
and set P f=w_f|Γ₊. Thus P:Y₋→Y₊. Its dual adjoint P^†:X₊→X₋ is defined by
⟨P^†q,f⟩₋=⟨q,Pf⟩₊. The positive gap between the two original walls is used
in this definition and in its compactness; neither wall is replaced.

Set J=Λ_{+,i}, and give X=X₊ the Hilbert inner product

    (q,r)_J=⟨q,Jr⟩₊.

The positivity and coercivity of J make this an equivalent Hilbert norm;
J:X→Y₊ is an isomorphism. This imaginary-frequency map is the only layer
operator inverted below. Write * for ordinary Hilbert adjoints in this
normalized space and angular L², and define

    T=G₊J : X→L²(S²),                A₊=J^{-1}Λ₊^† : X→X,
    B=J^{-1}(Λ₊^†-PΛ₋^†P^†) : X→X,
    Δ=F₋-F₊,                         α=k/(8π²),
    S_j=I+iα F_j,                     C=S₊*Δ,
    B_c=B+iα A₊*T*T B,
    Q_b=(B+B*)/2,                     Q_c=(B_c+B_c*)/2.

Here S_j is the scattering operator, not a single-layer operator. Every
occurrence of T*, A₊*, B*, and B_c* uses the specified J inner product.

Fix any c with 0<c<1. For a=b,c, let E_a be the sum of all eigenspaces of
the bounded self-adjoint operator Q_a with eigenvalue strictly below c,
and let V_a=T E_a⊂L²(S²). The proof shows these spaces are finite dimensional.
Choose a J-orthonormal eigenbasis e_{a,1},...,e_{a,m_a} for E_a, with
eigenvalues λ_{a,l}<c, and put v_{a,l}=T e_{a,l}. The v_{a,l} need not be
orthonormal in angular L². In particular E_a includes the entire kernel
of Q_a, as well as its negative and sufficiently small positive eigenspaces.

Put A=Re C. Let V_ang be the angular span of all negative-eigenvalue
eigenvectors of the compact self-adjoint operator A. This is a different
construction from V_b and V_c.

Finally, define H_R:L²(S²)→H¹(B_R) and H_{R,0}:L²(S²)→L²(B_R) by
H_R g(x)=H_{R,0}g(x)=∫S² exp(ikx·θ)g(θ)dθ, with the indicated different
target norms. Here (h,z)_{H¹(B_R)}=∫_{B_R}(h conjugate(z)+∇h·∇conjugate(z))dx,
so the H¹ norm dominates the L² norm with constant one. The symbol δ_d means evaluation at d in the distributional
extension of smooth-kernel operators; it is never treated as an L² vector.
Write q_d=T*δ_d for the extension constructed in the proof, independently
of whether the two columns agree. Assertion 2 identifies it as W*p.

## Proposition

For every pair and every c specified above, the following assertions hold.

1. The actual operator differences factor as

       Δ=T B T*,              C=T B_c T*,

   and Q_b=I+K_b, Q_c=I+K_c with compact self-adjoint K_b,K_c on X.
   T is compact and injective. For A_b=Re Δ and A_c=Re C,

       (A_a g,g) ≥ c||T*g||_J²
          - Σ_{l=1}^{m_a}(c-λ_{a,l}) |(g,v_{a,l})|².                 (1)

   Thus the estimate is coercive on V_a^⊥. No real-frequency layer
   inverse or removal of a real-frequency kernel is used.

2. There is an explicitly constructed bounded operator W:X→L²(B_R),
   supported in an annulus outside closure(D₊), such that

       T=H_{R,0}* W,            T*=W* H_{R,0}.                       (2)

   Consequently V_b,V_c, and V_ang are contained in range(H_R*) and
   consist of smooth angular functions. For any finite-dimensional
   V⊂L²(S²), the exact closure criterion is

       p ∈ closure_{H¹(B_R)} H_R(V^⊥)
       ⇔ v(d)=0 for every v∈V∩range(H_R*).                           (3)

   Point evaluation in (3) refers to the smooth representative supplied
   by range(H_R*). For any of the three actual spaces above, the
   intersection in (3) is the whole space. If this condition holds,
   approximating densities can be chosen with integral exactly one.
   No bound or unit normalization of their L² norms is asserted.

3. Suppose the prescribed columns agree: Δδ_d=0. Put

       q_d=T*δ_d=W*p ∈ X.

   Then

       Λ₊^†q_d=p|Γ₊,       q_d≠0,
       Bq_d=0,             B_cq_d=B_c*q_d=Q_cq_d=0.                 (4)

   In particular q_d belongs to E_c. The angular function v_d=Tq_d
   belongs to V_c and satisfies

       v_d(d)=||q_d||_J²>0.                                        (5)

   It is a concrete obstruction to source-preserving approximation:

       inf_{g∈V_c^⊥} ||p-H_Rg||_{H¹(B_R)}
           ≥ ||q_d||_J² / ||Wq_d||_{L²(B_R)} > 0.                   (6)

   For the bare comparison, e_b=projection_{E_b}q_d is nonzero and
   v_b=T e_b has v_b(d)=||e_b||_J²>0; the analogous lower bound holds
   with e_b in place of q_d and numerator ||e_b||_J². Thus switching
   back to the bare strict-coercivity estimate does not restore the
   prescribed source.

   This failure is not an artifact of an overlarge choice T E_a: for
   any finite-dimensional V supporting a lower bound
   (A_a g,g)≥c₀||T*g||_J² on V^⊥ with c₀>0, the matching hypothesis
   implies p∉closure_{H¹}H_R(V^⊥).

4. Under the same matching hypothesis, every member of V_ang vanishes
   at d. There are therefore mass-one densities g_n∈V_ang^⊥ with
   H_Rg_n→p in H¹(B_R). They satisfy

       T*g_n→q_d≠0,          (A g_n,g_n)→0.                         (7)

   On V_ang^⊥ the form of A is nonnegative. It cannot satisfy a positive
   lower bound c₀||T*g||_J² there for any c₀>0 in the matching case.
   In particular V_c is not contained in V_ang under that hypothesis:
   (5) separates the two spaces. All kernels are still present.

5. Source restrictions supplied by (1) can be stated without a closure
   shorthand. In particular, if v_{b,l}(d)=0 for all l, then

       Re(F₋(d;d,k)-F₊(d;d,k)) ≥ c||q_d||_J²>0.                    (8)

   Hence such a pair is distinguished by the prescribed wave. The
   corresponding condition for V_c also excludes equal columns.
   These are explicitly scoped spectral-evaluation conditions on the
   actual pair. No assertion is made that general CB geometry forces
   either condition.

The proposition limits this specific finite-codimension transfer: strict
coercivity blocks the hypothetical matching source, while the weaker
nonnegative angular estimate admits it with a surviving zero mode. It
neither realizes a matching pair nor rules out a different source-sensitive
estimate. The general uniqueness target remains unresolved.. Proof:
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

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json.
codex
I’ll use the required verification skills to check the proof in order, verify its external references, and write the verdict JSON to the specified path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md -g glossary.json . .. /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md
../materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 本阶段持久指导

用户明确执行 materials/task_packet/TASK.md。必须先完整读取该文件及 RESEARCH_REVIEW.md、SOURCE_MAP.json；这些具体指令优先于默认无期限探索/反例搜索/自动补满 helper 的建议。

2026-10-10T15:43:52Z 主会话再次明确收到 “Read AGENTS.md and begin.”，现已开始本项目既定阶段，不重置 T0。

- UNIQUENESS_ONLY：固定单位平面波、原完整 CB 对、全部相位/源/壁/隐藏流体/共振重数。一般 CB 与 SC 未解决，不能用特殊几何替换。
- 只用本项目材料；材料不足时写 ops 的补充请求到 OPS_REQUEST.md，含基线原路径。不要扫描其他项目/归档/host 私有目录。完整已载入清单在 materials/INDEX.md。
- 两位作者 max、max2 分别推进 N/X，正式任务由 main 依据执行包第 6 节派发；ops 不代替 main 分配数学。至多 main + 两位作者 + 一次 verifier，合计 4 个 Pharos 模型任务。main 活跃期间开 helper/reviewer 前先核验空槽。
- 同一时刻至多一个 fact_submit。main 明确分配提交时段；其他作者保存候选排队。提交者等待 verifier 时仍占作者槽。没有 Pharos permit API。把此约定写入每份 TASK。
- 模型按已配置 gpt-6-astra 运行：main ultra，两位作者 max，verifier/helper 继承 max。只报告配置名，不声称知道未验证的后台身份。
- T0=2026-10-10T15:39:33+00:00；作者探索截止=2026-10-11T00:39:33+00:00；硬截止=2026-10-11T03:39:33+00:00；停止开新长轮时间=2026-10-10T23:39:33+00:00。使用真实 clock，恢复不重置。约 30 分钟控制节拍、4 小时宏观审查。无最低耗时；有证据表明无有价值下一箭头可提前进入收尾。
- 在真实 create_goal 中建立本项目唯一 Goal；不建立第二项目 Goal。阶段终点是用户预先暂停指令：用真实 update_goal paused，读回状态；主目标未解决时不标 complete。不得自动续开 epoch。
- 旧引理按真正承重需要作实际 fact_submit；accepted=true、非空真实 fact_id、无 write_error，再 fact_get(with_proof=true) 回读；保存 submit 响应 verify_log、trace 和递归前件。来源/报告/意见不自动成为 fact。
- 冻结实际承重候选后，两位新会话非作者分别重建，互不先读另一份 verdict 或作者有利评语。必须保留新命题准确范围与第一未证箭头。内部 text acceptance、独立审查、形式化、专家终审分开登记。
- 最终在项目 delivery/ 保存 TASK 第 9 节的完整产物（RESULT、STATEMENT、PROOF、STATE_DELTA、DEPENDENCY_GRAPH、INPUT_SNAPSHOT、ENVIRONMENT、ROUTES、报告、审查与 checkpoint）。一般 CB/SC 未闭合用 CHECKPOINT / UNRESOLVED，未形式化写 NOT_FORMALIZED；不得伪造 fact_id 或专家审核。
- 当成果与审查收尾完成，保存 FINAL_READY.json（实际结果与文件路径），暂停本轮 Goal。ops 会执行完整停止、Git 归档、推送新分支和远端逐文件回读。main 不自行操作 Git 远端，不自行访问归档 worktree，不覆盖 protected control/canonical/C064/原分叉/PR91。

## human-closed

2026-10-10T16:32Z ops enforcement: native /root/standard_source_audit must be cancelled with the actual cancellation tool and the exception recorded. Its notes, if any, are advice only. All replacement helpers use pharos sub with project actor/log ownership and a real four-model-cap check; native built-in helpers are outside the required OS actor accounting. This changes operations, not the mathematics.

2026-10-10T16:35Z ops follow-up: save actual targeted agent-list/status readback including descendants and the start/interrupt exception. The interrupted helper cannot be either required fresh final reviewer. Do not inspect or stop unrelated external conversations; all continuing helper work uses project-owned pharos sub.

2026-10-10T16:39Z ops full audit: record BOTH built-in exceptions, /root/material_audit (spawn 15:44:23Z, completed in the real 16:33:05Z list readback) and /root/standard_source_audit (interrupted). Both are advice/source work only and neither counts toward either fresh final review. Do not recreate either with built-ins. Ops will archive sanitized control-event evidence.

2026-10-10T16:22Z ops evidence instruction: fact 4438cebb4584682f has an acceptance/binding check but empty external_refs. Its frozen review/dependency packet must add exact standard statements, primary-source locations and hypothesis checks for the joint spectral theorem, Radon–Nikodym theorem and polynomial density (TASK §8.2). Do not alter the accepted fact silently. Ops inspection is not an independent mathematical verdict, novelty judgment or CB coverage result.

原固定族、二阶匹配、新半径/模态/供体、环面/材料管改造、近根与目标反例构造全部 human-closed（TASK 第 0 节）。候选引理的最小逻辑反检验只能服务证明审查。

## Papers the expert named

用户未在聊天中指定新论文。执行包提到的文献仅为线索；实际承重引用要读取指定版本全文并核对量词。已有历史材料不阻碍开始新数学工作，不要重验全部 133 轮作为先决条件。

## Do not cite / superseded

T038 review_packet001 的半径绑定已被 packet002 修正；不能用旧版本支持原固定族结论。历史 workflow/CHATBOX_HANDOFF 只作为旧状态，不能恢复旧任务或改变本轮 UNIQUENESS_ONLY。

文献版本核对（main，2026-10-10）：Genqian Liu arXiv:1610.03237 当前 v8 已撤回，作者注明主定理证明有缺口。旧 v7 不能作为一般唯一性的前件，仅供审查错误机制。当前页面保存在 literature/papers/1610.03237v8-withdrawal.html。

exec
/bin/bash -lc 'rg --files ../../literature/papers ../fact_graph /home/ddd/src/Pharos/agents/contracts /home/ddd/src/Pharos/.agents/skills/verify-sequential-statements 2>/dev/null' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
/home/ddd/src/Pharos/agents/contracts/main_agent.md
/home/ddd/src/Pharos/agents/contracts/paper_verifier.md
/home/ddd/src/Pharos/agents/contracts/chat.md
/home/ddd/src/Pharos/agents/contracts/section_writer.md
/home/ddd/src/Pharos/agents/contracts/worker.md
/home/ddd/src/Pharos/agents/contracts/verifier.md
/home/ddd/src/Pharos/agents/contracts/reporter.md
../fact_graph/facts/b94bf5a4f5a56f58.md
../fact_graph/facts/e134fee5ad2d6fa8.md
../fact_graph/facts/4438cebb4584682f.md
../fact_graph/facts/9f9202935386ed39.md

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'rg --files ../literature/papers' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../literature/papers/Albicker_Griesmaier_2020_published.pdf
../literature/papers/1506.08041.abs.html
../literature/papers/1902.05798v4.txt
../literature/papers/Albicker_Griesmaier_2020_published_p7.png
../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png
../literature/papers/1902.03836v2.txt
../literature/papers/math_0307004v2.abs.html
../literature/papers/N_sources.tsv
../literature/papers/1709.07878v1.txt
../literature/papers/1610.03237v7-SUPERSEDED.txt
../literature/papers/ramm-2016-aml-661j.pdf
../literature/papers/1604.01601v3.txt
../literature/papers/2209.09829v2.txt
../literature/papers/Honda_Nakamura_Sini_2013.txt
../literature/papers/math_0307004v2.pdf
../literature/papers/Albicker_Griesmaier_2020_published.txt
../literature/papers/1902.05798v4.pdf
../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
../literature/papers/1909.10174.abs.html
../literature/papers/1909.10174v1.txt
../literature/papers/STANDARD_SOURCE_AUDIT_ARCHIVE_20261010T1633Z.md
../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
../literature/papers/Albicker_Griesmaier_2020_published_p13.png
../literature/papers/1912.05139v1-page3.png
../literature/papers/2610.12206v1.abs.html
../literature/papers/math_0601406v1.abs.html
../literature/papers/2610.12206v1.pdf
../literature/papers/ramm-2018-gjma.pdf
../literature/papers/1109.5215.pdf
../literature/papers/1610.03237v8-withdrawal.html
../literature/papers/ramm-2016-aml-661j.txt
../literature/papers/1912.05139v1.pdf
../literature/papers/kress-sapporo1.txt
../literature/papers/N_downloads.sha256
../literature/papers/Etingof_etal_0901.0827.pdf
../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.txt
../literature/papers/Honda_Nakamura_Sini_2013.pdf
../literature/papers/2209.09829v2.pdf
../literature/papers/1709.07878_monotonicity_version_check.html
../literature/papers/1711.05520v2.pdf
../literature/papers/1902.03836v2.pdf
../literature/papers/STANDARD_SOURCE_AUDIT_INPUTS_20261010T1633Z.sha256
../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.pdf
../literature/papers/2408.10132v2.abs.html
../literature/papers/Eckmann_Pillet_chao-dyn_9405001v1.txt
../literature/papers/1009.1262v1.txt
../literature/papers/math_0601406v1.pdf
../literature/papers/Kaltenbaeck_Skrepek_2020.txt
../literature/papers/1506.08041v3.pdf
../literature/papers/2408.10132-publisher.html
../literature/papers/1009.1262v1.pdf
../literature/papers/1506.08041v3.txt
../literature/papers/2610.12206v1.txt
../literature/papers/1912.05139v1.txt
../literature/papers/stefanov-uhlmann-2004-obst.txt
../literature/papers/1709.07878v1.pdf
../literature/papers/1610.03237v7-SUPERSEDED.pdf
../literature/papers/2408.10132v2.txt
../literature/papers/kress-sapporo1.pdf
../literature/papers/1009.1262.abs.html
../literature/papers/Kaltenbaeck_Skrepek_2020.pdf
../literature/papers/Kaltenbaeck_Skrepek_2020_page4.png
../literature/papers/1711.05520.abs.html
../literature/papers/Albicker_Griesmaier_2020_preprint_record.html
../literature/papers/liu-2024-cac.txt
../literature/papers/1711.05520v2.txt
../literature/papers/ramm-2018-gjma.txt
../literature/papers/stefanov-uhlmann-2004-obst.pdf
../literature/papers/math_0307004v2.txt
../literature/papers/math_0601406v1.txt
../literature/papers/liu-2024-cac.pdf
../literature/papers/1902.05798.abs.html
../literature/papers/Eckmann_Pillet_chao-dyn_9405001v1.pdf
../literature/papers/Etingof_etal_0901.0827.txt
../literature/papers/1909.10174v1.pdf
../literature/papers/1109.5215.txt
../literature/papers/2408.10132v2.pdf
../literature/papers/Albicker_Griesmaier_2020_published_record.html
../literature/papers/1604.01601v3.pdf

 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

codex
I’ve identified the hypotheses and operator conventions. I’m checking the scattering constants and the use of exterior solvability at real frequencies, since the proof must remain valid at interior resonances.
web search: 
exec
/bin/bash -lc "rg -n 'Theorem 3\\.2|Lemma 2\\.1|\\(2\\.4\\)|\\(2\\.5\\)|\\(3\\.5\\)|Theorem 5\\.3|Lemma 4\\.2|Received|Published|unitary' ../literature/papers/Albicker_Griesmaier_2020_published.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
36:                    Received 11 March 2020, revised 17 May 2020
38:                    Published 20 August 2020
73:1361-6420/20/085014+27$33.00 © 2020 The Author(s). Published by IOP Publishing Ltd   Printed in the UK                 1
179:Lemma 2.1. Let f ∈ H 2 (∂D1 ) and g ∈ H − 2 (∂D2 ). Then the exterior mixed boundary value
205:               Cd = eiπ/4 / 8πk if d = 2                    and      Cd = 1/(4π) if d = 3,               (2.4)
219:                                                                       u∞ (x ; θ)g(θ) ds(θ), (2.5)
227:where Cd is again the constant from (2.4). The operator SDmix is unitary, and consequently the
269:Theorem 3.2.
418:                                                                           B                                 (3.5)
470:Lemma 4.2. Let D2 = ∅, and let B, D1 ⊆ Rd be open and Lipschitz bounded. Suppose that
871:Theorem 5.3 (shape characterization for Dirichlet obstacles). Let D2 = ∅, and let B, D1 ⊆
887:    Recalling (3.5), this shows that
1132:far field operator FDdir1 : L2 (S1 ) → L2 (S1) from (2.5) satisfies
1281:1 ⩽ l, m ⩽ N. Accordingly, applying the trapezoid rule to (2.5), we find that the matrix

exec
/bin/bash -lc "rg -n 'Theorem 2\\.10|Theorem 2\\.15|Theorem 2\\.21|Theorem 2\\.27|Theorem 2\\.31|Corollary 2\\.28|Lemma 2\\.[4-8]|\\(A\\.24\\)|\\(A\\.27\\)|\\(A\\.28\\)|\\(A\\.29\\)' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
661:mal derivative operator deﬁned in equation (A.28). (Of course – see (A.18) –
678:in view of the deﬁnition of the normal derivative operator ∂n in (A.28) and
679:(A.29), nothing more or less than the requirement that
761:Lemma 2.5. If, for some R > 0, u satisﬁes (1.1) in Rd \ BR and the Som-
768:   A consequence of Lemma 2.5 is the following lemma, derived by applying
769:Green’s ﬁrst identity (A.29) to u in the domain BR ∩ Ω+ and then letting
771:Theorem 2.10, we suppose that Ω− is a bounded Lipschitz open set such
777:Lemma 2.6. If u ∈ C 2 (Ω+ ) ∩ Hloc  1 (Ω ) and u satisﬁes the Helmholtz
811:consequence of Lemma 2.8 below, which in turn follows from the following
815:Lemma 2.7. (Rellich) If u ∈ C 2 (Ω+ ) satisﬁes (1.1) in Ω+ and the ra-
819:Lemma 2.8. If u ∈ C 2 (Ω+ ) ∩ Hloc
827:Proof.   The conditions of the lemma imply, by Lemma 2.6, that
834:so that F = 0 in L2 (Sd−1 ). It follows from Lemma 2.6 that
840:  An immediate consequence of Lemma 2.8 is the following uniqueness re-
845:Theorem 2.10. The exterior Dirichlet BVP and the exterior impedance
847:Proof. Existence follows from Corollary 2.28 below, which uses results
892:Further, in the case that Ω+ is Lipschitz, it is a corollary of Theorem 2.10
929:Analogously to Theorem 2.12, an immediate corollary of Theorem 2.10 and
957:pairing ·, ·Γ deﬁned by (A.24), to the case that φ ∈ H s (Γ) for −1 ≤ s < 0.
997:  The above theorem, coupled with Lemma 2.5, implies that, for k > 0,
1020:of Theorem 2.15 is that Sk φ ∈ Hloc1 (Rd ) and that D φ ∈ H 1 (Ω ). (From
1024:Theorem 2.15.       For − 12 ≤ s ≤ 12 and k ≥ 0, the following mappings are
1037:   To establish the mapping properties of Theorem 2.15 for s = ±1/2 (which,
1040:with the standard interpolation results, imply that Theorem 2.15 is equiv-
1084:domain Ω+ . Applying Theorem 2.15 with s = 0 and Theorem 2.14, we
1088:deﬁned as elements of H 1/2 (Γ), and that (see (A.28)) the normal derivatives
1224:duality pairing (A.24), as
1295:consequence of (A.29).
1325:Theorem 2.21. If u ∈ Hloc 1 (Ω ) ∩ C 2 (Ω ) and, for some k > 0, ∆u +
1429:focus on in this article: see Theorem 2.10), the natural BIE formulations of
1612:ity pairing (A.24), and |Γ| = 1, 1Γ = Γ ds. Then, for |s| ≤ 1, P is a
1651:Proof. If u satisﬁes (2.12) then Theorem 2.21 implies that (2.66) holds,
1675:Burton and Miller (1971). We will see in Theorem 2.27 that both Ak,η and
1742:Theorem 2.27.         For k ≥ 0, η ∈ C, |s| ≤ 12 , and η̂ ∈ L∞ (Γ), the mappings
1777:further the promised proof of the existence part of Theorem 2.10.
1780:Corollary 2.28. Suppose that k > 0 and η ∈ C with Re η = 0. Then
1809:invertibility statements about Ak,η and Bk,η   in Theorem 2.27 as a special
1810:case. Its proof is a straightforward variation on the proof of Theorem 2.27.
1848:uniqueness parts of Theorem 2.10, u = 0 in Ω+ so that γ+ u = ∂n+ u = 0 and
1857:   We noted in Theorem 2.10 that the exterior Dirichlet problem (2.12) is
1888:We can deduce a further representation for PDtN       from Corollary 2.28(i)
1900:Theorem 2.31. It holds that
1939:from Theorem 2.10 that this is a well-deﬁned mapping from H −1/2 (Γ) to
1953:Theorem 2.10, the unique solution of the exterior impedance problem (2.13)
2062:   It is clear from Theorem 2.31, (2.86), and Theorem 2.33, that A−1   k,η and
2130:∂n+ u, ∂n+ v ∈ L2 (Γ). But for u, this follows from Corollary 2.28(i), while for v
2131:this follows from the impedance boundary condition and Corollary 2.28(ii).
2219:by Theorem 2.27. Further, the interior impedance problem is the special
2358:sion of the Green’s representation theorem (Theorem 2.21), which applies
2379:and γ+ u ∈ H 1 (Γ). From Theorem 2.21,
2464:from Theorem 2.27, and that (2.115) is uniquely solvable from Theorem 2.37.
2482:the unique solution of this equation follows from Theorem 2.27.
2535:where ·, ·Γ is deﬁned in (A.24). For the integral equation (2.113), which
2567:Lemma 2.48. (Céa’s lemma) If the sesquilinear form a is bounded and
2608:is compact), and is also injective for all k > 0 if Re η = 0 (see Theorem 2.27).
2620:is injective, indeed invertible, for all k > 0 (Theorem 2.27). However, for
6441:the single-layer potential of ∂vm /∂n (the analogue of Theorem 2.21 for the
6816:Lipschitz; see Theorem 2.27. Moreover, the bounds on A−1 k,η  presented in
7236:lemma; this was stated in a rather general form as Lemma 2.48, and we
9247:                       φ, ψΓ :=    φ ψ̄ ds = (φ, ψ)L2 (Γ) .           (A.24)
9312:        ∇u · ∇v̄ dx = −   v̄ ∆u dx, u ∈ H 1 (D; ∆), v ∈ H01 (D).    (A.27)
9323:     φ, ψΓ = φ (ψ) :=       ∇u · ∇v̄ + v̄ ∆u dx, ψ ∈ H 1/2 (Γ),       (A.28)
9326:where v := γ † ψ ∈ H 1 (D) satisﬁes γv = ψ. We will use the deﬁnition (A.28)
9331:w − γ † γw ∈ H01 (D) so that it follows from the deﬁnition (A.28) and (A.27)
9337:                                                                       (A.29)
9339:it follows, comparing (A.26) and (A.29), that the two deﬁnitions we have
9623:is deﬁned by (A.28). We ﬁrst prove that ∂n u ∈ L2 (Γ) and that
9633:Recalling the deﬁnition (A.28), we see that, if we can show the following
9678:i = 0, since γχ0 = 0 so that χ ∈ H01 (D), this follows from (A.29). For

exec
/bin/bash -lc "rg -n 'Lemma 3\\.[3-5]|Theorem 3\\.[79]|Lemma 3\\.8|reciprocity|\\(4\\.8\\)|unitary' ../literature/papers/1709.07878v1.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
220:the far-field operators (Theorem 3.9) which is established in this paper by using a
344:Hence S is unitary. From the fact that the eigenvalues of a unitary operator lie on
352:in the upper-half complex plane. We later show (Theorem 3.9) that the eigenvalues
396:    Lemma 3.3. (a) For a sound-soft obstacle, we have the factorization
435:the factorization of the far-field operator in Lemma 3.3.
436:     Lemma 3.4. Let Si , Ti be defined similarly as S, T , respectively with k = i and
468:     Lemma 3.5. For a sound-soft obstacle or an impedance obstacle with real-valued
490:kernel space of T + K ′ η + ηK + ηSη. Now, by Lemma 3.4 we know that
548:compactness of F implies that λn = 0. But this is impossible by Lemma 3.5. From
571:     Theorem 3.7. Let H and X be Hilbert spaces with inner products (·, ·), let X ∗ be
651:     Making use of Theorem 3.7 in conjunction with Lemmas 3.3 and 3.4 and Theorem
653:     Lemma 3.8. Suppose {(λn , gn )}∞  n=1 is the eigensystem of the far field operator F
667:      We now apply Theorem 3.7 to prove (c). To do this, let H = L2 (S2 ), X = L2 (D),
669:GM ∗ G∗ . Now, by Lemma 3.4 (6) and (7) and Lemma 3.3 (c) it is known that M
670:satisfies the assumption in Theorem 3.7 for the case m(x) ≥ c1 in D. Further, by
673:Lemma 3.1) and has finite dimensional null space (by Lemma 3.5) and G is injective,
675:3.7 are satisfied so, by Theorem 3.7 we have that the far-field operator F has at most
679:Thus, by Theorem 3.7, −F has at most only a finite number of eigenvalues −λn with
683:      Theorem 3.9. Let {λn }∞  n=1 be the eigenvalues of the far-field operator F . Then
693:of the normalized non-zero eigenvalues of F can only be ±1. Theorem 3.9 then follows
694:easily from Theorem 3.6 and Lemma 3.8. The proof is complete.
780:The reciprocity relation u∞            ∞                            2
786:                                                  u2 (x̂, d),       ∀x̂, −d ∈ U1 .               (4.8)
787:Since r(x̂, d) 6≡ 0 for x̂, d ∈ S2 , it follows from (4.8) and the analyticity of u∞
819:to the obstacle D2 or the refraction of index n2 . Theorem 3.9 implies that
857:to the obstacle D2 or the refraction of index n2 . By Theorem 3.9, we have

web search: Albicker Griesmaier Monotonicity inverse obstacle scattering unbounded domains Theorem 3.2 far field operator F = -G S* G* compact injective coercive ...
exec
/bin/bash -lc "sed -n '1,315p' ../literature/papers/Albicker_Griesmaier_2020_published.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Inverse Problems




PAPER • OPEN ACCESS


Monotonicity in inverse obstacle scattering on unbounded domains
To cite this article: Annalena Albicker and Roland Griesmaier 2020 Inverse Problems 36 085014




View the article online for updates and enhancements.




                             This content was downloaded from IP address 129.13.72.197 on 17/09/2020 at 08:56
                                                                                                         Inverse Problems
Inverse Problems 36 (2020) 085014 (27pp)                                      https://doi.org/10.1088/1361-6420/ab98a3




Monotonicity in inverse obstacle scattering
on unbounded domains
                    Annalena Albicker and Roland Griesmaier1,2
                    1
                      Institut für Angewandte und Numerische Mathematik, Karlsruher Institut für
                    Technologie, Englerstr. 2, 76131 Karlsruhe, Germany

                    E-mail: annalena.albicker@kit.edu and roland.griesmaier@kit.edu

                    Received 11 March 2020, revised 17 May 2020
                    Accepted for publication 2 June 2020
                    Published 20 August 2020

                    Abstract
                    We consider an inverse obstacle scattering problem for the Helmholtz equation
                    with obstacles that carry mixed Dirichlet and Neumann boundary conditions.
                    We discuss far field operators that map superpositions of plane wave incident
                    fields to far field patterns of scattered waves, and we derive monotonicity rela-
                    tions for the eigenvalues of suitable modifications of these operators. These
                    monotonicity relations are then used to establish a novel characterization of
                    the support of mixed obstacles in terms of the corresponding far field opera-
                    tors. We apply this characterization in reconstruction schemes for shape detec-
                    tion and object classification, and we present numerical results to illustrate our
                    theoretical findings.

                    Keywords: inverse scattering, Helmholtz equation, monotonicity, far field oper-
                    ator, obstacles

                    (Some figures may appear in colour only in the online journal)

1. Introduction

We discuss an inverse obstacle scattering problem for time-harmonic scalar waves governed
by the Helmholtz equation. The goal is to recover the position and the shape of a collection
of compactly supported scattering objects from far field observations of scattered waves. We
consider impenetrable obstacles with mixed Dirichlet and Neumann boundary conditions, i.e.,
we assume that the scatterers D = D1 ∪ D2 consist of two components such that D1 ∩ D2 = ∅,
where ∂D1 carries a Dirichlet boundary condition while ∂D2 carries a Neumann boundary con-
dition. The Dirichlet part D1 and the Neumann part D2 of the scattering objects might consist of

2
    Author to whom any correspondence should be addressed.
                    Original content from this work may be used under the terms of the Creative Commons
                    Attribution 4.0 licence. Any further distribution of this work must maintain attribution
                    to the author(s) and the title of the work, journal citation and DOI.

1361-6420/20/085014+27$33.00 © 2020 The Author(s). Published by IOP Publishing Ltd   Printed in the UK                 1
Inverse Problems 36 (2020) 085014                                          A Albicker and R Griesmaier



several connected components, and we do neither assume that the number of connected com-
ponents nor whether they carry Dirichlet or Neumann boundary conditions are known a priori.
Accordingly, qualitative reconstruction schemes (see, e.g., [3, 6, 8, 9, 30, 31, 35]), which do not
make use of topological or physical properties of the scattering objects, are a natural choice.
In addition to shape reconstruction, we will also show that the type of boundary condition on
each connected component of the obstacle can be classified from scattering data, i.e., we show
that the Dirichlet part D1 and the Neumann part D2 can be recovered separately.
    Among qualitative methods for shape reconstruction, the linear sampling method has been
successfully applied to inverse mixed obstacle scattering problems (see, e.g., [3–5]). The fac-
torization method has been justified under the additional assumption that the Dirichlet part D1
and the Neumann part D2 of the scattering object can be separated a priori (see [18, 19, 31]).
We build on and extend ideas from these works to develop a monotonicity based qualitative
shape reconstruction technique. This monotonicity method is formulated in terms of far field
operators that map superpositions of incident plane waves, which are being scattered at the
unknown scattering objects, to the far field patterns of the corresponding scattered waves. It
exploits monotonicity properties of the eigenvalues of suitable modifications of these oper-
ators. The main result of this work is a rigorous characterization of the support of mixed
scattering obstacles in terms of the corresponding far field operators without any additional
a priori information. This is a significant extension of the results in [18, 19, 31].
    The monotonicity based approach to shape reconstruction has originally been developed for
the inverse conductivity problem in [14, 26], extending an earlier monotonicity based recon-
struction scheme developed in [37]. The method is related to monotonicity principles for the
Laplace equation established in [28, 29]. It has been further developed in [22, 23, 27], its numer-
ical implementation has been studied in [11–13], and recently an extension to impenetrable
conductivity inclusions has been established in [7].
    The analysis in [26] has been extended to inverse coefficient problems for the Helmholtz
equation on bounded domains in [24, 25], and in [16] the approach has been generalized to the
inverse medium scattering problem on unbounded domains with plane wave incident fields
and far field observations of scattered waves. An application of the monotonicity method
to an inverse crack detection problem for the Helmholtz equation has recently been consid-
ered in [10]. For further recent contributions on monotonicity based reconstruction methods
for various inverse problems for partial differential equations we refer to [1, 2, 20, 21, 32, 36,
38].
    The main idea of the monotonicity method for inverse mixed obstacle scattering that we
discuss in this work, is to compare the real part of the given (or observed) far field operator
corresponding to the unknown scattering obstacles to various virtual (or simulated) probing
operators corresponding to certain probing domains B. We show that suitable linear combina-
tions of these operators are positive definite up to a finite dimensional subspace if and only if
the probing domains are contained inside the support of the scattering objects (i.e., B ⊆ D),
or if and only if the probing domains contain the unknown scattering object (i.e., D ⊆ B).
Sampling the region of interest using sufficiently many suitable probing domains these observa-
tions can be translated into criteria and algorithms for shape reconstruction. A major difference
to the linear sampling method or the factorization method is that the sampling strategy involves
probing domains instead of test points, and that the shape characterization is formulated in
terms of probing operators instead of test functions.
    This article is organized as follows. In section 2 we briefly recall the mathematical formu-
lation of the mixed obstacle scattering problem, and in section 3 we discuss a factorization of
the corresponding far field operator from [18, 19, 31]. In section 4 we establish the existence
of localized wave functions for the mixed obstacle scattering problem, and in section 5 we use
                                                2
Inverse Problems 36 (2020) 085014                                                     A Albicker and R Griesmaier



these localized wave functions to prove a rigorous characterization of the support of scattering
obstacles in terms of the far field operator. We discuss numerical algorithms based on these
theoretical results in section 6, and we close with some concluding remarks.


2. Scattering by impenetrable obstacles

We consider the scattering of time-harmonic scalar waves in an unbounded homogeneous
background medium by a collection of impenetrable obstacles carrying Dirichlet and Neu-
mann boundary conditions. Suppose that D = D1 ∪ D2 ⊆ Rd , d = 2, 3, is open and Lipschitz
bounded with connected complement Rd \D such that D1 ∩ D2 = ∅. The subsets D1 and D2
may consist of finitely many connected components. Below we will impose Dirichlet bound-
ary conditions on D1 and Neumann boundary conditions on D2 , and thus we refer to D1 and
D2 as the Dirichlet and Neumann obstacles, respectively.
   We assume that the wave motion is caused by an incident field ui ∈ Hloc
                                                                       1
                                                                           (Rd ) satisfying the
Helmholtz equation

                  Δui + k2 ui = 0            in Rd                                                         (2.1)

with wave number k > 0 that is being scattered at the obstacle D. The scattered field us ∈
 1
Hloc (Rd ) satisfies

                  Δus + k2 us = 0        in Rd \D                                                        (2.2a)

and the boundary conditions

                                                           ∂us     ∂ui
                  us = −ui          on ∂D1       and           = −               on ∂D2                  (2.2b)
                                                           ∂ν      ∂ν
together with the Sommerfeld radiation condition
                           s              
                      d−1  ∂u
                lim r  2      (x) − iku (x) = 0 ,
                                       s
                                                                      r = |x|,                           (2.2c)
               r→∞         ∂r

uniformly with respect to all directions     x : = x/|x| ∈ Sd−1. Throughout, the Helmholtz
equation is to be understood in weak sense, but standard interior regularity results yield smooth-
ness of us in Rd \D. In particular the Sommerfeld radiation condition (2.2c) is well defined. As
usual, we call a (weak) solution to the Helmholtz equation on an unbounded domain that sat-
isfies the Sommerfeld radiation condition uniformly with respect to all directions a radiating
solution.
                               1                       1
Lemma 2.1. Let f ∈ H 2 (∂D1 ) and g ∈ H − 2 (∂D2 ). Then the exterior mixed boundary value
problem

                  Δw + k2 w = 0                            in Rd \(D1 ∪ D2 ),                            (2.3a)
                             w = f                         on ∂D1 ,                                      (2.3b)
                          ∂w
                             = g                           on ∂D2 ,                                      (2.3c)
                          ∂ν

has a unique radiating solution w ∈ Hloc
                                     1
                                         (Rd ).
                                                       3
Inverse Problems 36 (2020) 085014                                                   A Albicker and R Griesmaier



   Furthermore, the solution has the asymptotic behavior

                                eik|x|                      d +1
                  w(x) = Cd          d−1   w∞ (x) + O(|x|− 2 ) ,    |x| → ∞,
                               |x|    2


uniformly in all directions x ∈ Sd−1, where
                              √
               Cd = eiπ/4 / 8πk if d = 2                    and      Cd = 1/(4π) if d = 3,               (2.4)

and w ∞ ∈ L2 (Sd−1 ) is called the far field pattern of w.
Proof. The unique solvability follows, e.g., immediately from [31, theorem 3.1] (see also
[33, p 288]), and the far field asymptotics are, e.g., shown in [9, theorem 2.6].      
    Choosing f = −ui |∂D1 and g = −∂ui /∂ν|∂D2 in lemma 2.1 proves the existence and unique-
ness of solutions to the scattering problem (2.2). For the special case of a plane wave incident
field ui (x; θ) := eikx·θ , x ∈ Rd , we explicitly indicate the dependence on the incident direc-
tion θ ∈ Sd−1 by a second argument, and accordingly we write us (·; θ), and u∞ (·; θ) for the
corresponding scattered field and its far field pattern, respectively.
    We define the far field operator
                                                                  
                  FD : L (S ) → L (S ), (FD g)(x) :=
                    mix      2 d−1      2 d−1         mix
                                                                       u∞ (x ; θ)g(θ) ds(θ), (2.5)
                                                                          Sd−1

and we note that FDmix is compact and normal (see, e.g., [31, theorem 3.3]). Moreover, the
scattering operator is defined by

                  SDmix : L2 (Sd−1) → L2 (Sd−1) ,       SDmix g := (I + 2ik|Cd |2 FDmix )g,

where Cd is again the constant from (2.4). The operator SDmix is unitary, and consequently the
eigenvalues of FDmix lie on the circle of radius 1/(2k|Cd |2 ) centered in i/(2k|Cd |2 ) in the complex
plane (cf, e.g., [31, theorem 3.3]).
Remark 2.2. In the special case when D2 = ∅, i.e., when only Dirichlet obstacles are
present, (2.3) reduces to the exterior Dirichlet boundary value problem, and we denote the
corresponding far field operator by FDdir1 . Similarly, if D1 = ∅, i.e., when only Neumann obsta-
cles are present, then (2.3) reduces to the exterior Neumann boundary value problem, and we
denote the corresponding far field operator by FDneu  2
                                                        .                                      ♦


3. Factorizations of the far field operator

Next we briefly recall three factorizations of the far field operators FDmix , FDdir1 , and FDneu
                                                                                               2
                                                                                                  , which
have been used in the traditional factorization method, and that will be applied to develop
the monotonicity based shape characterization in section 5 below. As usual, the single layer
operator is defined by
                                                                  
                         1             1
               SD1 : H − 2 (∂D1 ) → H 2 (∂D1 ) , (SD1 ϕ)(x) :=         Φk (x, y)ϕ(y) ds(y), (3.1)
                                                                           ∂D1

and the normal derivative of the double layer potential is given by
                                                      
          1              1                         ∂         ∂Φk
  ND2 : H 2 (∂D2 ) → H − 2 (∂D2 ) , (ND2 ψ)(x) :=                 (x, y)ψ(y) ds(y).                      (3.2)
                                                  ∂ν ∂D2 ∂ν(y)
                                                        4
Inverse Problems 36 (2020) 085014                                                             A Albicker and R Griesmaier



Here, Φk denotes the fundamental solution to the Helmholtz equation in Rd .
Remark 3.1. Throughout we denote by ·, · the sesquilinear dual pairing between
    1              1
H − 2 (∂D j) and H 2 (∂D j), j = 1, 2, which extends the inner product on L2 (∂Dj ). ♦

3.1. Dirichlet or Neumann obstacles

The first result describes the factorization of the far field operator for Dirichlet obstacles.
Theorem 3.2.
(a) The far field operator FDdir1 : L2 (Sd−1) → L2 (Sd−1) can be decomposed as
                                        ∗             ∗
                         FDdir1 = −Gdir     dir
                                    D1 SD1 GD1 ,                                                                    (3.3)
                          1                                          1
    where Gdir D1 : H (∂D1 ) → L (S
                      2            2 d−1
                                         ) maps f ∈ H 2 (∂D1 ) to the far field pattern w ∞ of the
    unique radiating solution to the exterior Dirichlet boundary value problem (2.3a) and
    (2.3b).
                                                                2 d−1
(b) Gdir
      D1 is compact and one-to-one with dense range in L (S           ).
(c) If k is not a Dirichlet eigenvalue of −Δ in D1 , then SD1 is an isomorphism.
        2

(d) Let SD1 ,i be the single layer operator (3.1) corresponding to the wave number k = i. Then
    SD1 ,i is self-adjoint and coercive, i.e., there exists c1 > 0 such that
                                                                                          1
                              ϕ, SD1 ,i ϕ ⩾ c1 ϕ 2 − 1                   for all ϕ ∈ H − 2 (∂D1 ).
                                                     H 2 (∂D1 )

(e) The difference SD1 − SD1 ,i is compact.
Proof. This is shown in [31, lemmas 1.13–1.14 and theorem 1.15].                                                        
Remark 3.3. An immediate consequence of theorem 3.2 is that the real part3
                                       1 dir                ∗
                   −Re(FDdir1 ) =       G (SD + SD∗ 1 )Gdir
                                       2 D1 1           D1


is a compact perturbation of a self-adjoint and coercive operator. This implies that Re(FDdir1 ) has
only finitely many positive eigenvalues. In theorem 5.3 below we will significantly refine and
extend this observation.                                                                          ♦
   Next we consider the factorization of the far field operator for Neumann obstacles.
Theorem 3.4.
(a) The far field operator FDneu
                              2
                                 : L2 (Sd−1) → L2 (Sd−1) can be decomposed as
                                       ∗                  ∗
                         FDneu
                            2
                               = −Gneu     neu
                                   D2 ND2 GD2 ,

                    −2         1                                          1
    where Gneu

exec
/bin/bash -lc "sed -n '370,520p' ../literature/papers/Albicker_Griesmaier_2020_published.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
                           1       −2         1                                                1                  1
      where GmixD : H (∂D1 ) × H
                        2             (∂D2 ) → L2 (Sd−1) maps ( f , g) ∈ H 2 (∂D1 ) × H − 2 (∂D2 ) to
                               ∞
      the far field pattern w of the unique radiating solution to the exterior mixed boundary
                                                             1              1             1
      value problem (2.3a)–(2.3c). The operator TDmix : H − 2 (∂D1 ) × H 2 (∂D2 ) → H 2 (∂D1 ) ×
          1
      H − 2 (∂D2 ) is of the form
                                                   
                                  SD1    0
                       TDmix =                 + KDmix ,
                                   0 ND2
                       1                  1                       1               1
    and KDmix : H − 2 (∂D1 ) × H 2 (∂D2 ) → H 2 (∂D1 ) × H − 2 (∂D2 ) is compact.
                                                               2 d−1
(b) Gmix
     D is compact and one-to-one with dense range in L (S            ).
Proof. This is shown in [31, theorems 3.2 and 3.4].                                                                        
   Finally, let B ⊆ Rd be open and Lipschitz bounded. We define the Herglotz operators
                                                       
                                  1
                HB : L (S ) → H (∂B) , (HB φ)(x) :=
                      2 d−1       2                          eikx·θ φ(θ) ds(θ),        (3.4)
                                                                                      Sd−1

and
                                                                                             
                                                  − 12                                   ∂
                  ∂HB : L (S   2   d−1
                                         )→H             (∂B) ,           (∂HB φ)(x) :=            eikx·θ φ(θ) ds(θ).
                                                                                        ∂ν(x) Sd−1
From the asymptotic behavior of the fundamental solution Φk we obtain that HB∗ φ, φ ∈
    1
H − 2 (∂B), is just the far field pattern of the single layer potential
                                  
                 (SLB φ)(x) :=        Φk (x, y)φ(y) ds(y) , x ∈ Rd \∂B.
                                         ∂B

                                                                      6
Inverse Problems 36 (2020) 085014                                                       A Albicker and R Griesmaier



We will use the relation
                                                                                 ∗
                  HB∗ = Gdir
                         B SB             or equivalently        HB = SB∗ Gdir
                                                                           B                                 (3.5)

(see [31, p 18]).
   The operators HB∗ HB corresponding to certain probing domains B will be utilized as probing
operators in the shape characterization results that are developed in section 5 below.

4. Localized wave functions

In this section we establish the existence of localized wave functions. These are pairs of cer-
tain wave functions such that one component has arbitrarily large norm on some prescribed
boundary while the other component has arbitrarily small norm on some different boundary.
These localized wave functions will be essential in the proof of the monotonicity based shape
characterization in section 5 below.

4.1. Dirichlet or Neumann obstacles

To start with, we consider the case when either only Dirichlet or Neumann obstacles are present.
   Let B ⊆ Rd be open and Lipschitz bounded, and let Γ ⊆ ∂B be relatively open. We define
the restriction operator
                          1               1
                  RΓ : H 2 (∂B) → H 2 (Γ) ,          RΓ f := f |Γ ,

and we note that the adjoint operator satisfies

                                                                      f    on Γ,
                         − 12 (Γ) → H − 12 (∂B) ,
                  R∗Γ : H                              R∗Γ f =
                                                                      0    on ∂B\Γ.

       − 2 (Γ) denotes the dual space of H 2 (Γ) (see, e.g., [33, p 99]). Accordingly, we introduce
Here, H
           1                                      1



                  HΓ := RΓ HB             and note that       HΓ∗ = HB∗ R∗Γ = Gdir    ∗
                                                                               B S B RΓ .                    (4.1)

Since (4.1) remains true if we modify ∂B away from Γ, we can w.l.o.g. assume that k2 is not
a Dirichlet eigenvalue of −Δ in B. Then SB and Gdir B are injective (cf theorem 3.2(b) and (c)),
and since R(R∗Γ ) has infinite dimensional range, this shows that R(HΓ∗ ) is infinite dimensional
as well.
Theorem 4.1 (localized wave functions for Dirichlet obstacles). Let D2 = ∅, and let
B, D1 ⊆ Rd be open and Lipschitz bounded such that Rd \D1 is connected. Suppose that
B  D1 . Then, for any finite dimensional subspace V ⊆ L2 (Sd−1 ) there exists a sequence
(ψm )m∈N ⊆ V ⊥ such that
                                                                      ∗
                   HB ψm        1        →∞      and          Gdir
                                                               D1 ψm       − 1         →0       as m → ∞.
                              H 2 (∂B)                                    H 2 (∂D1 )

   The proof of theorem 4.1 relies on the following lemmas.
Lemma 4.2. Let D2 = ∅, and let B, D1 ⊆ Rd be open and Lipschitz bounded. Suppose that
B  D1 , and let Γ ⊆ ∂B\D1 be relatively open such that Rd \(Γ ∪ D1 ) is connected. Then

                  R(HΓ∗ ) ∩ R(Gdir
                               D1 ) = {0}.

                                                          7
Inverse Problems 36 (2020) 085014                                                  A Albicker and R Griesmaier



Proof. Let h ∈ R(HΓ∗ ) ∩ R(Gdir                          − 12 (Γ) and f1 ∈ H 12 (∂D1 ) such
                            D1 ). Then there exist fΓ ∈ H
that

                  h = HΓ∗ fΓ = Gdir
                                D1 f1 .

Accordingly,

                  h = vΓ∞ = w1∞ ,

where vΓ = SLB R∗Γ fΓ ∈ Hloc
                         1
                             (Rd \Γ) and w1 ∈ Hloc
                                               1
                                                   (Rd \D1 ) are radiating solutions to

                  ΔvΓ + k2 vΓ = 0 in Rd \Γ                and      Δw1 + k2 w1 = 0        in Rd \D1 ,

respectively. Rellich’s lemma (cf, e.g., [9, theorem 2.14]) and unique continuation guarantee
that v Γ = w 1 in Rd \(Γ ∪ D1 ). We define w ∈ Hloc
                                                  1
                                                    (Rd ) by
                       ⎧
                       ⎪
                       ⎪               in Rd \(Γ ∪ D1 ),
                       ⎨vΓ = w1
                  w :=     w1             on Γ,
                         ⎪
                         ⎪
                         ⎩v               in D1 .
                             Γ


Then w is an entire radiating solution to the Helmholtz equation, and thus w = 0 in Rd . This
shows that h = w1∞ = 0.                                                                    
   In the next lemma we quote a special case of lemma 2.5 in [14].
Lemma 4.3. Let X, Y and Z be Hilbert spaces, and let A : X → Y and B : X → Z be bounded
linear operators. Then,


exec
/bin/bash -lc "sed -n '850,945p' ../literature/papers/Albicker_Griesmaier_2020_published.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Lemma 5.2. Let A1 , A2 : X → X be two compact self-adjoint linear operators on a Hilbert
space X with scalar product ·, · , and let r ∈ N. Then the following statements are equivalent:
(a) A1 ⩽r A2
(b) There exists a finite-dimensional subspace V ⊆ X with dim(V) ⩽ r such that

                            (A2 − A1 )v, v ⩾ 0                    for all v ∈ V ⊥ .

                                                                  12
Inverse Problems 36 (2020) 085014                                                        A Albicker and R Griesmaier



5.1. Dirichlet or Neumann obstacles

In the following we consider the case when either only Dirichlet or Neumann obstacles are
present. We discuss criteria to characterize the support of an unknown scattering obstacle D in
terms of the corresponding far field operator and a probing operator HB∗ HB corresponding to a
probing domain B. These criteria established in theorems 5.3 and 5.4 below describe whether
the probing domain B is contained in the support D of the scattering obstacles or not. To begin
with, we discuss the case when only Dirichlet obstacles are present.

Theorem 5.3 (shape characterization for Dirichlet obstacles). Let D2 = ∅, and let B, D1 ⊆
Rd be open and Lipschitz bounded such that Rd \D1 is connected.
(a) If B ⊆ D1 , then Re(FDdir1 )⩽fin − HB∗ HB .
                                 fin − HB∗ HB .
(b) If B  D1 , then Re(FDdir1 )⩽

Proof.
                                              1                1
(a) Let B ⊆ D1 . We define PdirB→D1 : H (∂B) → H (∂D1 ) by PB→D1 f := w|∂D1 , where w ∈
                                         2           2             dir
      1
    Hloc (Rd \B) is the unique radiating solution to the exterior Dirichlet boundary value
    problem (2.3a) and (2.3b) with D1 replaced by B (and D2 = ∅). Then Pdir is a compact lin-
    ear operator by standard interior regularity results, and the uniqueness of solutions to the
    exterior Dirichlet boundary value problem (see lemma 2.1) implies that Gdir       dir dir
                                                                               B = GD1 PB→D1 .
    Recalling (3.5), this shows that
                                                  ∗
                       HB = SB∗ (Pdir   ∗ dir
                                  B→D1 ) GD1 .


         Substituting the factorization (3.3) gives
                                                                                                        
                                                           1                                                    ∗
                     Re(FDdir1 ) + HB∗ HB = −Gdir
                                              D1             (SD1 + SD∗ 1 ) − Pdir
                                                                               B→D1 S B S B
                                                                                            ∗ dir
                                                                                             (P B→D1 ) ∗
                                                                                                           Gdir
                                                                                                            D1 .
                                                           2

     Using theorem 3.2(d) and (e) we find that 12 (SD1 + SD∗ 1 ) is a compact perturbation of the
     self-adjoint and coercive operator SD1 ,i , i.e.,
                                                             dir ∗
                       Re(FDdir1 ) + HB∗ HB = −Gdir
                                                D1 SD1 ,i + K GD1


     with some compact self-adjoint operator K. Accordingly,

                                                               ∗
                                                                                                         
                                                                                      dir ∗       dir ∗
                        (Re(FDdir1 ) + HB∗ HB )ψ, ψ ⩽ −c1 Gdir
                                                           D1    ψ 2
                                                                   H −1/2 (∂D )
                                                                                +   G D1    ψ, KG D1    ψ
                                                                                     1



     for all ψ ∈ L2 (Sd−1 ), where c1 denotes the coercivity constant of SD1 ,i (see theorem 3.2(d)).
     We define the subspace
                                 
                                                       ∗
                      V := span ψ ∈ L2 (Sd−1)  Gdir D1 ψ is an eigenvector of K

                                                                                 
                                associated to an eigenvalue larger than c1 .


     The spectral theorem for compact self-adjoint operators shows that V is finite dimensional.
     Accordingly,
                                                      13
Inverse Problems 36 (2020) 085014                                                    A Albicker and R Griesmaier



                        (Re(FDdir1 ) + HB∗ HB )ψ, ψ ⩽ 0          for all ψ ∈ V ⊥ .

(b) Let B  D1 . We suppose that there exists a finite dimensional subspace V ⊆ L2 (Sd−1 ) such
    that

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '735,855p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Proof. Let G = (Rd \Γ)∪Γ0 , so that G is the open set which is the union of
Γ0 and the interior and exterior of Γ. Extend the deﬁnition of u from D to G
by setting u(x) = 0 for x ∈ G \ D. Then it follows from Theorem 2.20 below
that u in G\Γ0 is the diﬀerence of two layer potentials, each with density
that vanishes on Γ0 . Hence, by Theorem 2.14, u ∈ C 2 (G) and (1.1) holds
in G. But (see, e.g., Colton and Kress 1983) solutions of the Helmholtz
equation in a domain are real analytic in that domain and, if they vanish
in some open subset, vanish identically. Thus u = 0 in the component of G
that includes D ∪ Γ0 , and in particular u = 0 in D.
  Of course, the focus of this article is on solving exterior problems in
unbounded domains, for which radiation conditions need to be imposed to
ensure uniqueness of solution, expressing mathematically the physical idea
that any acoustic ﬁeld is radiating away from the physical boundary. In
the case when the Helmholtz equation (1.1) holds outside some bounded
set, the standard radiation condition to impose is the Sommerfeld radiation
condition, that
                       ∂u
                          (x) − iku(x) = o(r−(d−1)/2 ),               (2.9)
                       ∂r
as r := |x| → ∞, uniformly in x̂ := x/r. The following lemma is an
important consequence of this radiation condition; for a proof see, e.g.,
Colton and Kress (1983). In this lemma, and the remainder of the article,
we use the notations BR := {x ∈ Rd : |x| < R}, ΓR := ∂BR = {x : |x| = R},
and Sd−1 := {x ∈ Rd : |x| = 1}.
                 High-frequency acoustic scattering                                                105

Lemma 2.5. If, for some R > 0, u satisﬁes (1.1) in Rd \ BR and the Som-
merfeld radiation condition (2.9), then there exists a function F ∈ C ∞ (Sd−1 )
(the far-ﬁeld pattern) such that
                                     eikr     
                          u(x) =                  F (x̂) + O(r−1 )                             (2.10)
                                   r(d−1)/2
as r → ∞, uniformly in x̂ := x/r.
   A consequence of Lemma 2.5 is the following lemma, derived by applying
Green’s ﬁrst identity (A.29) to u in the domain BR ∩ Ω+ and then letting
R → ∞. In this lemma and for the next paragraphs up to and including
Theorem 2.10, we suppose that Ω− is a bounded Lipschitz open set such
that Ω+ := Rd \ Ω− is a Lipschitz domain with boundary Γ = ∂Ω+ . In
this conﬁguration, as noted in Sections 1 and A.5, the normal vector n will
always be taken to point out from Ω− into Ω+ , and Hloc1 (Ω ) is as deﬁned
                                                           +
in (A.30).
Lemma 2.6. If u ∈ C 2 (Ω+ ) ∩ Hloc  1 (Ω ) and u satisﬁes the Helmholtz
                                        +
equation (1.1) in Ω+ and the Sommerfeld radiation condition (2.9), then
                                            
                    
                      |∇u| − k |u| dx = I − γ ū ∂n u ds
                          2   2   2
                                                                    (2.11)
                    Ω+                                        Γ

where
                                                                     
                          ∂u
     I := lim        ū      ds = ik lim                |u|2 ds = ik              |F (x̂)|2 dx̂,
          R→∞ ΓR          ∂r        R→∞            ΓR                      Sd−1

and the integralover Ω+ in (2.11) is understood as the improper integral
limR→∞ BR ∩Ω+ |∇u|2 − k 2 |u|2 dx.
  We will study, in the unbounded domain Ω+ , the exterior Dirichlet prob-
lem:
  Given h ∈ H 1/2 (Γ), ﬁnd u ∈ C 2 (Ω+ ) ∩ Hloc
                                            1 (Ω ) such that (1.1) holds
                                                +
  in Ω+ , γu = h on Γ, and u satisﬁes the radiation condition (2.9). (2.12)
We will also study the exterior impedance problem:
    Given h ∈ H −1/2 (Γ) and β ∈ L∞ (Γ), ﬁnd u ∈ C 2 (Ω+ )∩
      1 (Ω ) such that (1.1) holds in Ω , ∂ u + ikβu = h on Γ,
    Hloc                                                                                       (2.13)
          +                             +   n
    and u satisﬁes the radiation condition (2.9).
(The sign change in this impedance boundary condition compared to (2.1)
is because the normal n here points into the domain of propagation.)
   In contrast to the interior Dirichlet and Neumann problems, both prob-
lems (2.12) and (2.13) have at most one solution for all k > 0. This is a
consequence of Lemma 2.8 below, which in turn follows from the following
key lemma due to Rellich (for a proof see Colton and Kress 1983).
106      S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

Lemma 2.7. (Rellich) If u ∈ C 2 (Ω+ ) satisﬁes (1.1) in Ω+ and the ra-
diation condition (2.9), and limR→∞ ΓR |u|2 ds = 0, then u is identically
zero.
  Rellich’s lemma implies the following result (Colton and Kress 1983).
Lemma 2.8. If u ∈ C 2 (Ω+ ) ∩ Hloc
                               1 (Ω ) satisﬁes (1.1) in Ω , the radiation
                                     +                   +
condition (2.9), and
                             
                        Im     γ ū∂n u ds ≤ 0,
                                 Γ
then u = 0 (in Ω+ ).
Proof.   The conditions of the lemma imply, by Lemma 2.6, that
                                         
                 k      |F (x̂)| dx̂ = Im
                                2
                                            γ ū∂n u ds ≤ 0,          (2.14)
                       Sd−1               Γ

so that F = 0 in L2 (Sd−1 ). It follows from Lemma 2.6 that
                                   
                              lim      |u|2 ds = 0
                              R→∞ ΓR

and hence, by Rellich’s lemma, that u = 0.
  An immediate consequence of Lemma 2.8 is the following uniqueness re-
sult for the exterior Dirichlet and impedance problems.
Corollary 2.9. The exterior Dirichlet BVP (2.12) and the exterior im-
pedance BVP (2.13), with Re β ≥ 0, each have at most one solution.
  Corollary 2.9 is the uniqueness part of the following theorem.
Theorem 2.10. The exterior Dirichlet BVP and the exterior impedance
BVP, with Re β ≥ 0, each have exactly one solution.
Proof. Existence follows from Corollary 2.28 below, which uses results
about invertibility of boundary integral operators.
   Our prime interest in the above exterior Dirichlet and impedance prob-
lems is that they arise in the context of acoustic scattering. By acoustic
scattering we mean the problem of computing the scattered acoustic ﬁeld
uS produced when an incident ﬁeld uI interacts with an obstacle or obsta-
cles (the scatterer ) occupying some closed set Ω, such that Ω+ := Rd \ Ω is
an unbounded domain. By an incident ﬁeld we mean the following.
Definition 2.11. We call uI ∈ L1loc (Rd ) an incident ﬁeld if, for some open

exec
/bin/bash -lc "sed -n '985,1040p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
For Sk φ the result follows for φ ∈ H −1 (Γ) since C(Γ) is dense in H −1 (Γ),
so that there exists a sequence (φj ) ⊂ C(Γ) with φ − φj H −1 (Γ) → 0 as
j → ∞, which implies that Sk φj (x) → Sk φ(x) uniformly on compact subsets
of Rd \ Γ, from which it follows that Sk φ satisﬁes (1.1). In the case k > 0
also, for all suﬃciently large R,
                    
                max |x| |Sk φj (x) − Sk φ(x)| → 0, as j → ∞,
               |x|≥R

from which it follows that Sk φ satisﬁes the Sommerfeld radiation condition.
The same arguments work for Dk φ when φ ∈ H −1 (Γ).

  The above theorem, coupled with Lemma 2.5, implies that, for k > 0,
Sk φ and Dk φ both have the representation (2.10) at inﬁnity. In fact (see
Colton and Kress 1998, or McLean 2000, p. 294), the far-ﬁeld patterns of
110     S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

Sk φ and Dk φ are, respectively,
                                             
                FS (x̂) = cd k   (d−3)/2
                                                     exp(−ikx̂ · y)φ(y) ds(y)   (2.23)
                                                 Γ
and
                                  
      FD (x̂) = −i cd k (d−1)/2           x̂ · n(y) exp(−ikx̂ · y)φ(y) ds(y),   (2.24)
                                      Γ
where
                                             e−i(d−3)π/4
                                  cd =                   .
                                            2(2π)(d−1)/2
   To derive BIEs for scattering problems, we need to supplement the above
result with mapping properties of Sk and Dk . In the following theorem, χ ∈
C0∞ (Rd ) is any smooth compactly supported function such that χ(x) = 1
in a neighbourhood of Ω− ∪ Γ and, for example, χSk denotes the compo-
sition of the operator Sk followed by multiplication by χ. A consequence
of Theorem 2.15 is that Sk φ ∈ Hloc1 (Rd ) and that D φ ∈ H 1 (Ω ). (From
                                                     k       loc  ±
(2.23) and (2.24) it follows that Sk φ and Dk φ decay too slowly at inﬁnity
for either to be in H 1 (Ω+ ).)
Theorem 2.15.       For − 12 ≤ s ≤ 12 and k ≥ 0, the following mappings are
bounded:
 (i) χSk : H s−1/2 (Γ) → H s+1 (Rd );
(ii) χDk : H s+1/2 (Γ) → H s+1 (Ω± ).
   A proof of the above theorem for the restricted range |s| < 1/2, derived
from the key paper by Costabel (1988), is given in McLean (2000). It
depends on characterizations of the single- and double-layer potential oper-
ators in terms of the adjoints of the trace and normal derivative operators,
respectively, and, in particular, depends on (A.17), which holds only for
1/2 < s < 3/2 and not for s = 1/2 (even for smooth boundaries Γ). Thus
the proof does not extend to s = ±1/2. This is of signiﬁcance for us since,
for the most part, it will be precisely the limiting cases s = ±1/2 that are
of interest.
   To establish the mapping properties of Theorem 2.15 for s = ±1/2 (which,
as McLean notes, imply the same mapping properties for |s| < 1/2 by in-
terpolation), we can use the equivalences of Corollary A.8. These, together
with the standard interpolation results, imply that Theorem 2.15 is equiv-

web search: 
exec
/bin/bash -lc "sed -n '1270,1375p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
on ψ ∈ L2 (Γ), it follows that (2.44) in fact holds for all ψ ∈ L2 (Γ).
   The identity (2.44) ﬁrstly establishes (iv) in Theorem 2.16, as a corollary
of (i) (see the remarks following Theorem 2.16). Then, recalling that Ver-
chota (1984) also tells us that 12 I − D0 is a bijection on H s (Γ) for s = 0 and
116     S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

1, and hence by interpolation for all 0 ≤ s ≤ 1, we can rewrite (2.44) as
                                        −1
              S0 φ(x) = −D0 12 I − D0       S0 φ(x), x ∈ Ω− ,         (2.45)
for φ ∈ H −1 (Γ). Hence we are able to deduce (iii) in Theorem 2.16 as a
corollary of (ii). Finally, combining (2.41), (2.42), and (2.44), we see that,
on H 1 (Γ),
                                                     
      H0 = −∂n− S0 S0−1 12 I − D0 = − 12 I + D0 S0−1 12 I − D0 .       (2.46)
This identity, combined with the above observation that S0 : H s−1/2 (Γ) →
H s+1/2 (Γ) is a bijection, and Theorem 2.17, allows us to extend the do-
main of deﬁnition of H0 , and implies, together with the bounds (2.25), the
following result.
Theorem 2.18.       For |s| ≤ 1/2, the hypersingular operator
                       Hk : H s+1/2 (Γ) → H s−1/2 (Γ),
and this mapping is bounded.

2.4. Green’s representation theorems
Our main starting point for our numerical schemes will be integral equa-
tions obtained from Green’s theorems. We begin with the following simple
consequence of (A.29).
Theorem 2.19. (Green’s second formula) Suppose that D is a Lip-
schitz open set and that u, v ∈ H 1 (D; ∆). Then
                                        
                                           
                  γv∂n u − γu∂n v ds =       v∆u − u∆v dx.
                Γ                            D
   From this theorem we deduce Green’s representation theorems. As in the
previous subsection, Ω− is a bounded Lipschitz open set, and Ω+ = Rd \ Ω−
is assumed to be connected, and so is an unbounded Lipschitz domain, and
the trace and normal derivative operators, γ± and ∂n± , are as deﬁned in
Section A.5.
Theorem 2.20.       If u ∈ H 1 (Ω− )∩C 2 (Ω− ) and, for some k ≥ 0, ∆u+k 2 u =
0 in Ω− , then
                                                 u(x)   x ∈ Ω− ,
                Sk ∂n− u(x) − Dk γ− u(x) =                             (2.47)
                                                 0      x ∈ Ω+ .
Proof. For x ∈ Ω+ this is an immediate consequence of Theorem 2.19,
applied with D = Ω− and v = Φk (·, x). For x ∈ Ω− , the application
of Theorem 2.19 is in Ω− with a small ball of radius  removed, and the
theorem follows on taking the limit  → 0; see Colton and Kress (1983) for
details.
                 High-frequency acoustic scattering                       117

   The following is the version of Green’s representation theorem which holds
in exterior domains. It is shown by applying Theorem 2.20, with Ω− re-
placed by the part of Ω+ contained in a large ball of radius R, and then
letting R → ∞. The integral around the boundary of the large ball vanishes
in this limit as a consequence of the Sommerfeld radiation condition (2.9)
satisﬁed by u and by Φk (·, x); see Colton and Kress (1983) for details.
Theorem 2.21. If u ∈ Hloc 1 (Ω ) ∩ C 2 (Ω ) and, for some k > 0, ∆u +
                               +         +
 2
k u = 0 in Ω+ and u satisﬁes the Sommerfeld radiation condition (2.9) in
Ω+ , then
                                                 u(x)   x ∈ Ω+ ,
               −Sk ∂n+ u(x) + Dk γ+ u(x) =                             (2.48)
                                                 0      x ∈ Ω− .

2.5. Boundary integral equation formulations
We have set up the tools that we need to derive BIE formulations of the
BVPs in Section 2.1. Our main tool for computation will be so-called di-
rect BIE formulations, namely, integral equation formulations derived from
the Green’s representation theorems in which the solution to the integral
equation is either the trace or normal derivative of the solution to the BVP.
The starting point to derive these BIEs are the representation formulae in
Theorems 2.20 and 2.21.
  To describe the integral equations succinctly, we deﬁne the matrices of
operators
                                                  
                                   γ± Dk −γ± Sk
                          P± = ± ±                  .                   (2.49)
                                   ∂n Dk −∂n± Sk
These are the so-called Calderón projectors; we will see shortly that these
are indeed projection operators (for example on the Hilbert space H 1/2 (Γ)×
H −1/2 (Γ)). Applying the jump relations, (2.41), (2.42) and (2.43), we ﬁnd
that
                              P± = 12 I ± Mk ,                        (2.50)
where I is the (2 × 2 matrix) identity operator and Mk is the matrix of
boundary integral operators
                                           
                                  Dk −Sk
                           Mk =              .                   (2.51)
                                  Hk −Dk
  To see where P+ arises, we apply the trace operator γ+ and then the
normal derivative operator ∂n+ to (2.48) to obtain two equations which we
can write in matrix form as
                               P+ c+ u = c+ u,                         (2.52)
where c+ u = [γ+ u, ∂n+ u]T is the Cauchy data for u on Γ. Explicitly, using
118       S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

(2.50), these two equations are
                        
                         Dk − 12 I γ+ u − Sk ∂n+ u = 0                (2.53)
and
                                   
                          Hk γ+ u − Dk + 12 I ∂n+ u = 0,             (2.54)
each a linear relationship between the components γ+ u and ∂n+ u of the
Cauchy data c+ u. Similar relationships between the components of the
Cauchy data c− u = [γ− u, ∂n− u]T are obtained by applying γ− and ∂n− to
(2.47). We summarize these key results in the following lemma.

exec
/bin/bash -lc "sed -n '1730,1807p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
pedance problem by taking a linear combination of equations (2.75) and
(2.76), which gives
                              Ck,η,kβ γu = Ak,η h,                       (2.77)
126       S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

                                       
where Ck,η,η̂ is the quasi-adjoint of Ck,η,η̂ , deﬁned explicitly by

                  Ck,η,η̂ φ := Bk,η φ + iAk,η (η̂φ),   φ ∈ H 1/2 (Γ).          (2.78)
We can deduce mapping properties of the operators Ak,η , Bk,η , Ck,η,η̂ and
their quasi-adjoints straightforwardly from Theorem 2.17. This is the con-
tent of the ﬁrst sentence of the following theorem.
Theorem 2.27.         For k ≥ 0, η ∈ C, |s| ≤ 12 , and η̂ ∈ L∞ (Γ), the mappings
       Ak,η : H s+1/2 (Γ) → H s+1/2 (Γ),       Ak,η : H s−1/2 (Γ) → H s−1/2 (Γ),
                                                
       Bk,η : H s+1/2 (Γ) → H s−1/2 (Γ),       Bk,η : H s+1/2 (Γ) → H s−1/2 (Γ),
                                               
      Ck,η,η̂ : H s+1/2 (Γ) → H s−1/2 (Γ),    Ck,η,η̂ : H s+1/2 (Γ) → H s−1/2 (Γ),
are bounded. Further, for k > 0 and Re η = 0 the mappings for Ak,η , Ak,η ,
Bk,η and Bk,η                                                
                are invertible; the mappings for Ck,η,η̂ and Ck,η,η̂ are also
invertible provided also that Re η̂ ≥ 0.
Proof. That these mappings are bounded follows from Theorems 2.17 and
2.18. It is enough (cf. Remark 2.24) to show the invertibility of Ak,η , Bk,η ,
and Ck,η,η̂ , with the invertibility of the other operators following by passing
to adjoints. A main step in proving the invertibility of these three operators
is to show that each is Fredholm of index zero for |s| ≤ 1/2. But this fol-
lows from Theorem 2.25 since, for |s| ≤ 12 , Ak,η is a compact perturbation
of 12 I + Dk and Bk,η and Ck,η,η̂ are compact perturbations of Hk . These
compactness results follow from the boundedness of the mappings in The-
orem 2.17 and that the operator embedding H t (Γ) into H r (Γ) is compact
for −1 ≤ r < t ≤ 1. To establish invertibility, it remains to show injectivity
and, arguing as in the proof of Theorem 2.25, it is enough to show this
injectivity for the standard case s = 0. We give the proof of injectivity for
just one of these operators, namely Ak,η , which is the focus of much of the
rest of this article, following Theorem 2.7 in Chandler-Wilde and Langdon
(2007). The proofs for the other operators are similar.
   So suppose that φ ∈ H −1/2 (Γ) and Ak,η φ = 0 and let u = Sk φ. Then,
using (2.41) and Theorems 2.14 and 2.15, we see that u satisﬁes the interior
impedance problem (2.5) with h = 0 and β = η/k, in particular ∂n− u −
iηγ− u = Ak,η φ = 0. It follows from Theorem 2.3 that, provided Re η = 0,
u = 0 in Ω− . This (together with Theorems 2.14 and 2.15) implies that
u in Ω+ satisﬁes the homogeneous exterior Dirichlet problem ((2.12) with
h = 0), in particular γ+ u = γ− u = 0. It follows from Corollary 2.9 that
u = 0 in Ω+ so that φ = ∂n− u − ∂n+ u = 0.
  The implications of this for our combined potential integral equation for-
mulations is spelled out in the following corollary. This corollary provides
further the promised proof of the existence part of Theorem 2.10.
                 High-frequency acoustic scattering                         127

Corollary 2.28. Suppose that k > 0 and η ∈ C with Re η = 0. Then
both the following statements hold.
 (i) For every h ∈ L2 (Γ) the integral equation (2.71) has exactly one solu-
     tion φ ∈ L2 (Γ), and if h ∈ H s (Γ) for 0 ≤ s ≤ 1 then also φ ∈ H s (Γ).
     If h ∈ H 1/2 (Γ) and φ ∈ H 1/2 (Γ) is the unique solution of (2.71), then
     u given by (2.70) is the unique solution of (2.12). Conversely, if u is
     the unique solution of (2.12) then ∂n+ u ∈ H −1/2 (Γ) is the unique so-
     lution of (2.68). Further, if h = γ+ u ∈ H s (Γ) for 1/2 < s ≤ 1 then
     ∂n+ u ∈ H s−1 (Γ).
(ii) For every h ∈ H −1 (Γ) the integral equation (2.73) has exactly one
     solution φ ∈ L2 (Γ), and if h ∈ H s (Γ) for −1 ≤ s ≤ 0 then also
     φ ∈ H s+1 (Γ). If h ∈ H −1/2 (Γ) and φ ∈ H 1/2 (Γ) is the unique solu-
     tion of (2.73), then u given by (2.70) is the unique solution of (2.13).
     Conversely, if u is the unique solution of (2.13) then γ+ u ∈ H 1/2 (Γ)
     is the unique solution of (2.77). Further, if h = γ+ u ∈ H s (Γ) for
     −1/2 < s ≤ 0 then γ+ u ∈ H s+1 (Γ).
  The above corollary makes clear that the exterior Dirichlet, Neumann
and impedance BVPs can be solved by combined potential integral equation
formulations. Essentially the same boundary integral operators arise when
we solve the interior impedance BVP (2.5). To see this, extending the
notations (2.72) and (2.74), for η ∈ L∞ (Γ), we deﬁne the bounded operators
                                
Ak,η : H s (Γ) → H s (Γ) and Bk,η  : H s (Γ) → H s−1 (Γ), for 0 ≤ s ≤ 1, by
                                                        
                                           φ = H φ + i 1 I − D  (ηφ), (2.79)
  Ak,η φ = 12 φ + Dk φ − iSk (ηφ) and Bk,η        k       2      k

and, with Ak,η and Bk,η deﬁned in this way, deﬁne the bounded operator

exec
/bin/bash -lc "sed -n '1850,1938p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

2.7. Poincaré–Steklov and boundary integral operators
In this section we explore the connections between boundary integral op-
erators and solution operators for the corresponding BVPs (Dirichlet to
Neumann and similar maps). The representations we deduce, several of
which appear to be new, will be an important tool in our investigation of
the k-dependence of condition numbers of BIE formulations in Section 5.
   We noted in Theorem 2.10 that the exterior Dirichlet problem (2.12) is
uniquely solvable. Let PDtN+
                                denote the mapping which takes h ∈ H 1/2 (Γ)
to ∂n u, where u is the solution to (2.12). This mapping PDtN +
                                                                 : H 1/2 (Γ) →
H −1/2 (Γ) is called the exterior Dirichlet to Neumann map or exterior Poin-
caré–Steklov operator. Similarly, let PNtD+
                                               : H −1/2 (Γ) → H 1/2 (Γ) denote
the mapping which takes h ∈ H −1/2 (Γ) to γu ∈ H 1/2 (Γ), where u is the
                                                                          +
solution to the exterior Neumann problem ((2.13) with β = 0). PNtD           is
called the exterior Neumann to Dirichlet map or sometimes the exterior
Steklov–Poincaré operator (Sauter and Schwab 2011). It is immediate from
these deﬁnitions that these mappings are inverses of each other; what is less
obvious, but follows easily from Green’s second formula (Theorem 2.19), is
that the Steklov–Poincaré and Poincaré–Steklov operators are both quasi-
self-adjoint. Thus
      +    +        +    +
                                    +         +
                                                      +        +
    PDtN PNtD  = PNtD  PDtN  = I, PDtN      = PDtN , PNtD    = PNtD  . (2.84)
                 High-frequency acoustic scattering                        129

   The importance of these mappings for our purposes is their close con-
nection with boundary integral operators. Indeed, we have from Corol-
lary 2.28(i) that, if u satisﬁes the exterior Dirichlet problem (2.12), then
∂n u is the unique solution of (2.68). Thus
                                          −1
                              +
                            PDtN  = Ak,η     Bk,η .                  (2.85)
                                                 +
We can deduce a further representation for PDtN       from Corollary 2.28(i)
                                                              +
based on solving (2.71) and can deduce representations for PNtD  from Corol-
lary 2.28(ii), but these representations can equally be read oﬀ from (2.84).
For example, combining (2.84) and (2.85), we see that
                         +    −1            
                 +
                PDtN = PDtN     = Ak,η      Bk,η = Bk,η 
                                                          A−1
                                                           k,η .

Let us summarize these representations in a theorem.
Theorem 2.31. It holds that
             −1                                               −1
  +
 PDtN = Ak,η            
                 Bk,η = Bk,η A−1       +      −1 
                              k,η and PNtD = Bk,η Ak,η = Ak,η Bk,η  .
               +
The operators PDtN : H 1/2 (Γ) → H −1/2 (Γ) and PNtD
                                                 +
                                                     : H −1/2 (Γ) → H 1/2 (Γ)
                                                                       +
are bounded, and have unique extensions to bounded operators PDtN           :
 2        −1            +       −1
L (Γ) → H (Γ) and PNtD : H (Γ) → L (Γ). Further,
                                           2

 +
PDtN : H 1/2+s (Γ) → H −1/2+s (Γ)    and    +
                                           PNtD : H −1/2+s (Γ) → H 1/2+s (Γ),
for |s| ≤ 1/2, and all these mappings are bounded.
   The above representations are only one of many possible boundary inte-
gral representations for the Poincaré–Steklov maps; indeed it is most usual
in the BIE literature (e.g., Steinbach 2008, Sauter and Schwab 2011) to use
representations directly in terms of Sk , Dk , Dk and Hk , avoiding combined
potential operators. One such representation follows from Theorem 2.26
and (2.57); we see that, for values of k for which Sk is invertible,
                                       
                             +
                          PDtN   = Sk−1 − 12 I + Dk .
For further such representation see Steinbach (2008) and Sauter and Schwab
(2011).
   Similar representations can be obtained for interior Dirichlet to Neumann
and Neumann to Dirichlet operators, for wavenumbers k for which the
Dirichlet and Neumann interior problems are uniquely solvable. But we
                                                                      −,η
will focus here on the interior impedance to Dirichlet operator PItD      which
maps h ∈ H   −1/2 (Γ) to γu, where u is the solution of the interior impedance
problem (2.5) with β = η/k. Provided β satisﬁes Assumption 2.2, which
is the case if and only if η ∈ L∞ (Γ) satisﬁes Assumption 2.2, it follows

web search: 1709.07878 reciprocity relation far field u infinity x d minus d minus x ...
codex
The main operator calculations check out so far, including the corrected adjoint-column identity and the finite-dimensional spectral projection. I’m now checking the volume-source construction, the approximation criterion, and the analytic references in the addendum.
exec
/bin/bash -lc "sed -n '265,500p' ../literature/papers/1709.07878v1.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
then D1 = D2 .
     (ii) Assume that D1 and D2 are two non-absorbing impedance obstacles (i.e.,
Im(ηj ) = 0, j = 1, 2) with the impedance coefficient ηj ∈ C(∂Dj ), j = 1, 2. If the
corresponding far-field patterns satisfy (2.2), then D1 = D2 and η1 = η2 .
     (iii) Assume that n1 , n2 ∈ L∞ (R3 ) are the refractive indices of two non-absorbing
inhomogeneous media (i.e., Im(nj ) = 0, j = 1, 2) with nj −1 supported in Dj , j = 1, 2.
Assume further that there is a constant c1 > 0 such that either nj − 1 ≥ c1 in Dj
(j = 1, 2) or nj − 1 ≤ −c1 in Dj (j = 1, 2). If the corresponding far field patterns
satisfy (2.2), then n1 = n2 .
     We need much less phaseless far-field data to determine sound-soft or non-
absorbing impedance obstacles, as seen from the following theorem.
     Theorem 2.2. (i) Assume that D1 and D2 are two sound-soft obstacles. If the
corresponding far-field patterns satisfy that

                           |u∞              ∞
                             1 (x̂, d)| = |u2 (x̂, d)|,         ∀x̂, d ∈ S2             (2.3)

and

                       |u∞                   ∞
                         1 (x̂; d, d0 )| = |u2 (x̂; d, d0 )|,      ∀x̂, d ∈ S2          (2.4)

for an arbitrarily fixed d0 ∈ S2 , then D1 = D2 .
6                             X. Xu, B. Zhang, and H. Zhang


    (ii) Assume that D1 and D2 are two non-absorbing impedance obstacles (i.e.,
Im(ηj ) = 0, j = 1, 2) with the impedance coefficient ηj ∈ C(∂Dj ), j = 1, 2. If the
corresponding far-field patterns satisfy (2.3) and (2.4), then D1 = D2 and η1 = η2 .
    Remark 2.3. (i) Theorem 2.2 remains true for the two-dimensional case, and
the proof is the same.
    (ii) Theorem 2.1 (ii) also holds in two dimensions if the assumption n1 , n2 ∈
L∞ (R3 ) is replaced by the condition that n1 , n2 are piecewise in W 1,p (D) with p > 2.
In this case, the proof is similar except that we need Bukhgeim’s result in [5] (see also
the theorem in Section 4.1 in [4]) instead of [18, Theorem 6.26] in the proof.
    3. Spectrum of the far-field operators. Our proofs of the main Theorems
2.1 and 2.2 depend essentially on the spectral properties of the far-field operator
F : L2 (S2 ) → L2 (S2 ) defined by
                                    Z
                       (F g)(x̂) :=   u∞ (x̂, d)g(d)ds(d), x̂ ∈ S2 .          (3.1)
                                   S2

Since the kernel u∞ (x̂, d) is analytic in x̂ ∈ S2 and in d ∈ S2 , respectively, the far-
field operator F is compact and hence has at most a countable number of eigenvalues
with the only possible accumulation point being 0. Further, the multiplicity of each
eigenvalue is finite since the dimension of the null space of λI − F for each non-zero
eigenvalue λ is finite. We need more spectral properties of the far-field operators.
    3.1. A countably infinite number of eigenvalues of far-field operators.
In this subsection, we will show that F has a countably infinite number of non-zero
eigenvalues for the cases considered in this paper. To this end, we introduce the
adjoint operator F ∗ : L2 (S2 ) → L2 (S2 ) defined by

                         (F g, h) = (g, F ∗ h),    ∀g, h ∈ L2 (S2 ),

where (·, ·) is the inner product of L2 (S2 ). The following lemma shows that F is
normal for the cases considered in this paper, which was proved in [17] for a sound-
soft or sound-hard obstacle (see [17, Theorem 1.8]) and an impedance obstacle with
real-valued impedance coefficient η (see [17, Theorem 2.5 (e)]) and in [18] for an
inhomogeneous medium with real-valued index of refraction n ∈ L∞ (R3 ) satisfying
that n − 1 has a compact support (see [18, Theorem 6.16]).
     Lemma 3.1. For a sound-soft obstacle or an impedance obstacle with real-valued
impedance function η ∈ L∞ (∂D) and for an inhomogeneous medium with real-valued
index of refraction n ∈ L∞ (R3 ) satisfying that n − 1 has a compact support, we have

                                             ik ∗
                                F − F∗ −        F F = 0,                            (3.2)
                                             2π
so F is normal.
    Remark 3.2. Define the scattering operator S : L2 (S2 ) → L2 (S2 ) by

                                                  ik
                                     S := I +        F.
                                                  2π
Then
                                         ik ∗       ik
                          S ∗ S = (I −      F )(I +    F ) = I.
                                         2π         2π
                Uniqueness in inverse scattering with phaseless far-field data      7

Hence S is unitary. From the fact that the eigenvalues of a unitary operator lie on
the unit circle in the complex plane, we know that every non-zero eigenvalue of F lies
on the circle
                                                      
                                            2πi     2π
                                z∈C: z−         =                                (3.3)
                                             k       k

in the upper-half complex plane. We later show (Theorem 3.9) that the eigenvalues
tend to zero from the left half of this circle (or the normalized non-zero eigenvalues
tend to −1) for both sound-soft obstacles and real-valued indices of refraction n with
n− 1 ≤ −c1 < 0 in D and from the right half of this circle (or the normalized non-zero
eigenvalues tend to 1) for impedance obstacles with real-valued impedance coefficients
η and real-valued indices of refraction n with n − 1 ≥ c1 > 0 in D. Our proof is based
essentially on a factorization of the far-field operator in which the middle operator
can be decomposed into the sum of a coercive operator and a compact part.
    To obtain a factorization of the far-field operator we introduce the following
boundary integral operators S, K, K ′ : H −1/2 (∂D) → H 1/2 (∂D) and T : H 1/2 (∂D) →
H −1/2 (∂D) defined by
                               Z
                   (Sϕ)(x) :=       Φk (x, y)ϕ(y)ds(y), x ∈ ∂D,
                               Z∂D
                                    ∂Φk (x, y)
                  (Kϕ)(x) :=                   ϕ(y)ds(y), x ∈ ∂D,
                                ∂D    ∂ν(y)
                                   Z
                                ∂
                 (K ′ ϕ)(x) :=          Φk (x, y)ϕ(y)ds(y), x ∈ ∂D,
                               ∂ν ∂D
                                   Z
                                ∂       ∂Φk (x, y)
                  (T ψ)(x) :=                      ψ(y)ds(y), x ∈ ∂D
                               ∂ν ∂D ∂ν(y)

and the volume integral operator Sm : L2 (D) → L2 (D) defined by
                                       Z
                             φ(x)
               (Sm φ)(x) :=       − k2     Φk (x, y)φ(y)dy, x ∈ D,
                            m(x)         D

where m(x) = n(x) − 1 6= 0 for x ∈ D, ν(y) denotes the exterior unit normal vector
at y ∈ ∂D and Φk stands for the fundamental solution of the Helmholtz equation in
three dimensions given by

                                exp(ik|x − y|)
                  Φk (x, y) =                  ,     x, y ∈ R3 ,    x 6= y.
                                  4π|x − y|

The integral operators S, K, K ′ : H −1/2 (∂D) → H 1/2 (∂D), T : H 1/2 (∂D) →
H −1/2 (∂D) and Sm : L2 (D) → L2 (D) are bounded operators (see [11, 17, 31]).
    The following factorization lemma is fundamental in the proof of the main The-
orem 2.1.
    Lemma 3.3. (a) For a sound-soft obstacle, we have the factorization

                                    F = −4πGS ∗ G∗ ,                             (3.4)

where G : H 1/2 (∂D) → L2 (S2 ) is the data-to-pattern operator which maps the Dirich-
let boundary value of the radiating solution v to the Helmholtz equation (1.1a) onto
the far-field pattern v ∞ and is compact, one-to-one with dense range in L2 (S2 ).
8                            X. Xu, B. Zhang, and H. Zhang


    (b) For an impedance obstacle with boundary condition ∂u/∂ν + ηu = 0 on ∂D
with η ∈ L∞ (∂D) and Im(η) ≥ 0, we have
                                            ∗
                              F = −4πGimp Timp G∗imp ,                           (3.5)

where Gimp : H −1/2 (∂D) → L2 (S2 ) is the data-to-pattern operator which maps the
impedance boundary value of the radiating solution v to the Helmholtz equation (1.1a)
onto the far-field pattern v ∞ and is compact, one-to-one with dense range in L2 (S2 )
and Timp : H 1/2 (∂D) → H −1/2 (∂D) is given by

                      Timp = T + iIm(η)I + K ′ η̄ + ηK + ηS η̄.

    (c) For an inhomogeneous medium with real-valued index of refraction n ∈ L∞ (D)
and m = n − 1 > 0 (or m = n − 1 < 0) in D, we have

                                F = 4πk 2 Gm Sm
                                              ∗
                                                G∗m ,                            (3.6)

where Gm : L2 (D) → L2 (S2 ) is the data-to-pattern operator defined by Gm f = v ∞
with v ∞ being the far-field pattern of the radiating solution v of

                            ∆v + k 2 nv = −mf       in R3 .

The data-to-pattern operator Gm is injective.
     Proof. (a) was proved in [17] as Theorem 1.15 (see also [11, Theorem 3.29]), (b)
was shown in [17] as Theorem 2.6, and (c) was proved in [18] as Theorem 6.28 (see
also [11, Theorem 10.12]).
     To proceed further we need to collect some properties of the middle operators in
the factorization of the far-field operator in Lemma 3.3.
     Lemma 3.4. Let Si , Ti be defined similarly as S, T , respectively with k = i and
let S0 : L2 (D) → L2 (D) be given by

                                           ϕ(x)
                            (S0 ϕ)(x) :=        ,   x ∈ D.
                                           m(x)
Then the following statements are true:
    (1) Si is self-adjoint with respect to L2 (∂D) and coercive.
    (2) S − Si : H −1/2 (∂D) → H 1/2 (∂D) is compact.
    (3) −Ti is self-adjoint with respect to L2 (∂D) and coercive.
    (4) T − Ti is compact from H 1/2 (∂D) to H −1/2 (∂D).
    (5) T − Ti + K ′ η̄ + ηK + ηS η̄ : H 1/2 (∂D) → H −1/2 (∂D) is compact.
    (6) S0 is coercive for the case m(x) = n(x) − 1 ≥ c1 in D (−S0 is coercive for the
case m(x) = n(x) − 1 ≤ −c1 in D) for some constant c1 > 0.
    (7) Sm − S0 : L2 (D) → L2 (D) is compact.
    Proof. Statements (1) and (2) are proved in [11, 17] (see Lemma 5.37 in [11] or
Lemma 1.14 (c) and (d) in [17]).
    Statements (3) and (4) are proved in [17] (see Theorem 1.26 (e) and (f) in [17],
where different notations N, Ni are used for T, Ti , respectively).
    Statement (5) follows easily from (4) and the fact that S, K, K ′ are compact from
H (∂D) to H −1/2 (∂D).
  1/2

    Statements (6) and (7) are shown in [11, 18] for the case m = n − 1 > 0 in D (see
Theorem 10.14 in [11] or Theorem 6.30 in [18]). The case m = n − 1 < 0 in D can be
shown similarly.
                 Uniqueness in inverse scattering with phaseless far-field data          9

     By Lemma 3.1 the far-field operator F is normal for the cases considered in this
paper, so F has a countably infinite number of eigenvalues. However, we need to
prove that F has a countably infinite number of non-zero eigenvalues. To this end,
we have to show that F has finite dimensional null space.
     Lemma 3.5. For a sound-soft obstacle or an impedance obstacle with real-valued
impedance function η ∈ L∞ (∂D) and for an inhomogeneous medium with real-valued
index of refraction n ∈ L∞ (R3 ) satisfying that n = 1 in R3 \ D and n > 1 (or n < 1)
in D, the dimension of the null space of F is finite.
     Proof. For the inhomogeneous medium case, the result was proved in [11] (see
Theorem 8.16 in [11]).
     We only give a proof for the impedance obstacle case since the proof for a sound-
soft obstacle is similar. Our proof follows a similar idea as in the proof of Lemma 2
in [23].
     Note first that if F g = 0 for g ∈ L2 (S2 ) then the Herglotz wave function vg defined
by
                                     Z
                            vg (x) =    eikx·d g(d)ds(d), x ∈ R3
                                     S2

is an eigenfunction of the negative impedance-Laplacian in D corresponding to the
eigenvalue k 2 . Thus, and by the one-to-one correspondence between Herglotz wave
functions and their kernels g (see [11, Theorem 3.19]), the finiteness of the dimension
of the null space of F follows from that of the eigenspace of the negative impedance-
Laplacian in D associated with the eigenvalue k 2 .
     We claim that the dimension of the eigenspace of the negative impedance-
Laplacian in D associated with the eigenvalue k 2 is equal to the dimension of the
kernel space of T + K ′ η + ηK + ηSη. Now, by Lemma 3.4 we know that

              T + K ′ η + ηK + ηSη = Ti + (T − Ti ) + K ′ η + ηK + ηSη

is a Fredholm-type operator, so the dimension of the kernel space of T +K ′ η+ηK+ηSη
is finite. Consequently, the dimension of the null space of F is finite.
     In fact, if u is an eigenfunction of the negative impedance-Laplacian in D corre-
sponding to the eigenvalue k 2 , then from the Green’s representation formula it follows
that
                      Z                                      
                            ∂u                     ∂Φk (x, y)

exec
/bin/bash -lc "sed -n '565,700p' ../literature/papers/1709.07878v1.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
inhomogeneous medium with real-valued index of refraction no matter whether or
not k 2 is an eigenvalue of the underlying boundary value problem in the obstacle or
the underlying interior transmission problem in the support of the contrast of the
inhomogeneous medium. To this end, we give the following general result on the
property of the eigenvalues of a linear compact normal operator having a special
factorization form.
     Theorem 3.7. Let H and X be Hilbert spaces with inner products (·, ·), let X ∗ be
the dual space of X and assume that F : H → H is a linear compact normal operator
satisfying

                                        F = GM ∗ G∗ ,
                 Uniqueness in inverse scattering with phaseless far-field data          11

where G : X → H and M : X ∗ → X are bounded linear operators and G∗ : H → X ∗
is the adjoint of G defined by

                           hG∗ g, ϕi = (g, Gϕ),      ∀ϕ ∈ X, g ∈ H,

in terms of the sesqui-linear duality pairing of X ∗ and X. Assume further that G∗
has a finite dimensional null space and M = M0 + C for some compact operator C
and some self-adjoint operator M0 which is coercive on G∗ (H) in the sense that there
exists c0 > 0 such that

                        hφ, M0 φi ≥ c0 kφk2         for all φ ∈ G∗ (H).

Then F has at most only a finite number of eigenvalues whose real parts are negative.
     Proof. Suppose, to the contrary, that F has a countably infinite number of eigen-
values whose real parts are negative. By the spectral theorem for compact normal
operators, there exists an infinite number of orthonormal eigenelements gn ∈ H with
corresponding eigenvalues λn , n ∈ N. Then we can choose a subsequence of {gn }∞     n=1 ,
which we denote by {gn }∞  n=1 again,  such  that Re(λ  n ) < 0 for all n. We may assume
without loss of generality that G∗ (gn ) 6= 0 since the dimension of the null space of G∗
is finite. Define fn := G∗ gn ∈ X ∗ . Then

             Re(F gn , gn ) = Re(GM ∗ G∗ gn , gn ) = RehG∗ gn , M G∗ gn i
                            = Rehfn , M fn i = Rehfn , M0 fn i + Rehfn , Cfn i.

Thus, and since Re(F gn , gn ) = Re(λn ) < 0, we obtain that

        c0 kfn k2 ≤ Rehfn , M0 fn i < −Rehfn , Cfn i ≤ |hfn , Cfn i| ≤ kfn kkCfn k.

Since fn = G∗ gn 6= 0, it follows that

                            c0 kfn k < kCfn k        for all n ∈ N.

Noting that (F gn , gk ) = λn δnk , we have

                 Re(F (cn gn + ck gk ), cn gn + ck gk )
                           = |cn |2 Re(F gn , gn ) + |ck |2 Re(F gk , gk ) < 0,

where n 6= k and cn , ck ∈ C are arbitrary constants satisfying that |cn | + |ck | 6= 0.
Again, since the dimension of the null space of G∗ is finite, for fn1 := f1 = G∗ g1 we
can choose some element from {gn }∞n=2 , which we denote by gn2 , such that

                       cn1 fn1 + cn2 fn2 = cn1 G∗ g1 + cn2 G∗ gn2 6= 0

for any constants cn1 , cn2 ∈ C with |cnk | + |cnl | 6= 0, that is, fn1 and fn2 are linearly
independent. Noting that Re(F (cn1 gn1 + cn2 gn2 ), cn1 gn1 + cn2 gn2 ) < 0, and by the
same argument as above, it follows that

                      c0 kcn1 fn1 + cn2 fn2 k < kC(cn1 fn1 + cn2 fn2 )k.

Repeating the above process, we can choose gnk , k = 1, · · · , N such that
                N
                X                            N
                                             X                    N
                                                                  X
                      cnk fnk 6= 0,     c0         cnk fnk < C          cnk fnk
                k=1                          k=1                  k=1
12                             X. Xu, B. Zhang, and H. Zhang

                                                                      PN
for any N < ∞ and arbitrary constants cnk ∈ C, k = 1, · · · , N , with k=1 |cnk | 6= 0.
Note that {fnk }N        ∗    N
                k=1 = {G gnk }k=1 are linearly independent. Then, by the Gram-
Schmidt orthonormalization process (see [12, pp. 110]) there exists an orthonormal
system {enk }∞      ∗
             k=1 ⊂ X such that

                   span{fn1 , ..., fnk } = span{en1 , ..., enk },   ∀k ∈ N
and
                                 c0 = c0 kenk k < kCenk k.
Since enk is weakly convergent to zero in X ∗ as k → ∞ (see [12, pp. 112]), and by
the compactness of C, we have
                              c0 = c0 kenk k < kCenk k → 0.
This is a contradiction. The proof is thus complete.
     Making use of Theorem 3.7 in conjunction with Lemmas 3.3 and 3.4 and Theorem
3.6, we can prove the following lemma.
     Lemma 3.8. Suppose {(λn , gn )}∞  n=1 is the eigensystem of the far field operator F
such that {gn }∞n=1 forms  an orthonormal   basis of L2 (S2 ). Then we have
     (a) In the sound-soft case, there only exist finitely many eigenvalues λn satisfying
that Re(λn ) > 0;
     (b) In the non-absorbing impedance case, there only exist finitely many eigenvalues
λn satisfying that Re(λn ) < 0;
     (c) In the non-absorbing medium case, there only exist finitely many eigenvalues
λn satisfying that
                                  
                                     > 0 if m ≤ −c1 in D,
                          Re(λn )
                                     < 0 if m ≥ c1 in D
for some constant c1 > 0.
      Proof. We only prove (c). The proof of (a) and (b) is similar.
      We now apply Theorem 3.7 to prove (c). To do this, let H = L2 (S2 ), X = L2 (D),
G = Gm , M = 4πk 2 Sm with M0 = 4πk 2 S0 and C = 4πk 2 (Sm − S0 ). Then F =
GM ∗ G∗ . Now, by Lemma 3.4 (6) and (7) and Lemma 3.3 (c) it is known that M
satisfies the assumption in Theorem 3.7 for the case m(x) ≥ c1 in D. Further, by
Theorem 6.30 (c), Sm or equivalently M is an isomorphism from L2 (D) onto itself.
This, together with the fact that the far-field operator F is compact and normal (by
Lemma 3.1) and has finite dimensional null space (by Lemma 3.5) and G is injective,
implies that G∗ has finite dimensional null space. Thus all the assumptions in Theorem
3.7 are satisfied so, by Theorem 3.7 we have that the far-field operator F has at most
only a finite number of eigenvalues λn with Re(λn ) < 0.
      For the case when m(x) ≤ −c1 in D, −F = G(−M )∗ G∗ and −M = −4πk 2 Sm
with −M0 = −4πk 2 S0 being coercive and −C = −4πk 2 (Sm − S0 ) being compact.
Thus, by Theorem 3.7, −F has at most only a finite number of eigenvalues −λn with
−Re(λn ) < 0, or equivalently, F has at most only a finite number of eigenvalues λn
with Re(λn ) > 0. The proof is thus complete.
      We are now in a position to state and prove the main theorem of this section.
      Theorem 3.9. Let {λn }∞  n=1 be the eigenvalues of the far-field operator F . Then
                 
          λn      −1         for a sound-soft obstacle,
    lim       =     1         for a non-absorbing impedance obstacle,
   n→∞ |λn |     
                    sign(m) for a non-absorbing medium with |m| ≥ c1 > 0 in D.
                   Uniqueness in inverse scattering with phaseless far-field data                     13


     Proof. By Remark 3.2 and Theorem 3.6 we know that the possible accumulations
of the normalized non-zero eigenvalues of F can only be ±1. Theorem 3.9 then follows
easily from Theorem 3.6 and Lemma 3.8. The proof is complete.
    4. Proofs of the main results. In this section we prove our main results,
Theorems 2.1 and 2.2.
    Proof of Theorems 2.1. From (2.1) it is easy to see that (2.2) is equivalent to the
equation

         |u∞              ∞                ∞              ∞

exec
/bin/bash -lc "sed -n '764,790p' ../literature/papers/1709.07878v1.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
                                                                                    2 (x̂, d)

for all (x̂, d) ∈ U1 × U2 , where we use d to replace d1 . By the analyticity of u∞
                                                                                  1 (x̂, d) −
eiα(x̂) u∞
         2 (x̂, d) in d ∈ S2
                             , we get
                       u∞
                        1 (x̂, d) = e
                                      iα(x̂) ∞
                                            u2 (x̂, d),     ∀x̂ ∈ U1 , d ∈ S2 .                  (4.7)
Changing the variables x̂ → −d and d → −x̂ in (4.7) gives
                 u∞
                  1 (−d, −x̂) = e
                                  iα(−d) ∞
                                        u2 (−d, −x̂),             ∀ − d ∈ U1 , x̂ ∈ S2 .
The reciprocity relation u∞            ∞                            2
                          j (x̂, d) = uj (−d, −x̂) for all x̂, d ∈ S (j = 1, 2) leads to
the result
                     eiα(x̂) u∞
                              2 (x̂, d) = e
                                            iα(−d) ∞
                                                  u2 (x̂, d),       ∀x̂, −d ∈ U1 .               (4.8)
Since r(x̂, d) 6≡ 0 for x̂, d ∈ S2 , it follows from (4.8) and the analyticity of u∞
                                                                                   j (x̂, d)
                                    2            2
(j = 1, 2) with respect to x̂ ∈ S and d ∈ S , respectively, that

exec
/bin/bash -lc "sed -n '9220,9346p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
functions ψi ∈ C0 (W i ) so that i ψi (x) = 0 for each x ∈ Γ, and then de-
ﬁne χi (x) = ψi (x)/ m ψm (x).) For each i let Γi := ∂Di , where Di is as in
Deﬁnition A.2. In terms of these notations we can deﬁne a surface measure
ds and surface integrals of functions φ ∈ L1 (Γ) that are Lebesgue-integrable
with respect to this surface measure, by
                                     
                              φ ds :=        χi φ ds.                   (A.22)
                            Γ            i    Γi

(The integrals on the right-hand side make sense since the support of χi φi
is a subset of Γ ∩ Γi and should be interpreted as in (A.9).) Both the set
                  High-frequency acoustic scattering                           279

L1 (Γ) and the value of the integral (A.22) are independent of the choice of
the families in Deﬁnition A.2 and independent of the choice of the partition
of unity.
   Deﬁne an inner product on C ∞ (Γ) by
                                      
                     (φ, ψ)H s (Γ) :=   (χi φ, χi ψ)H s (Γi ) .      (A.23)
                                        i

For |s| ≤ 1 the Sobolev space H s (Γ) is deﬁned to be the completion of
C ∞ (Γ) with respect to the norm this inner product induces. For 0 ≤ s ≤ 1,
equivalently, H s (Γ) is the set of those φ ∈ L2 (Γ) = H 0 (Γ) such that χi φ ∈
H s (Γi ) for each i. Deﬁne a mapping φ → φ∗ , from C ∞ (Γ) to (H s (Γ))∗ , for
0 ≤ s ≤ 1, by φ∗ (ψ) = φ, ψΓ , ψ ∈ H s (Γ), where
                                  
                       φ, ψΓ :=    φ ψ̄ ds = (φ, ψ)L2 (Γ) .           (A.24)
                                    Γ
It is not diﬃcult to see that this mapping extends to a bounded linear map
from H −s (Γ) to (H s (Γ))∗ ; indeed this map is an isomorphism since H −s (Γ)
is a realization of (H s (Γ))∗ , for |s| ≤ 1, when Γ is a Lipschitz graph. Thus
H −s (Γ) is a realization of (H s (Γ))∗ for 0 ≤ s ≤ 1 also in the general Lipschitz
case; indeed we see this holds for |s| ≤ 1 by passing to duals. Considered as
a mapping from H −s (Γ)×H s (Γ) → C, ·, ·Γ is a sesquilinear form which we
will refer to as the duality pairing. We will sometimes make the usual slight
abuse of notation and write φ, ψΓ as the integral Γ φ ψ̄ ds in cases where,
for some −1 ≤ s < 0, φ ∈ H −s (Γ), ψ ∈ H s (Γ) ⊂ L2 (Γ) but φ ∈ L2 (Γ).
   As discussed in McLean (2000), the space H s (Γ) does not depend on
the particular choice of families in Deﬁnition A.2 or on the choice of the
partition of unity. Further, while these choices aﬀect the deﬁnition of the
inner product (A.23), the norms arising from distinct choices are equivalent.
In particular, the norms on L2 (Γ) and H 0 (Γ) are equivalent.
   For general Lipschitz Γ, at each point x ∈ Γ ∩ Wi = Γi ∩ Wi , the for-
mulae for the unit normal and the surface gradient are given in terms of
the deﬁnitions (A.10) and (A.14), for φ ∈ H 1 (Γ), in the obvious way, and
(A.16) is again an equivalent norm on H 1 (Γ) and ∇Γ : H 1 (Γ) → (L2 (Γ))d
a bounded operator. The normal derivative operator ∂n is extended to the
general Lipschitz case, as a bounded operator H 2 (D) → L2 (Γ) through
(A.18), and (A.19) holds. The trace operator γ : H s (D) → H s−1/2 (Γ) re-
mains a bounded operator in the general Lipschitz case for 1/2 < s < 3/2
(i.e., (A.17) holds for u ∈ H s (D)), and has a continuous right inverse for
1/2 < s ≤ 1: in particular there exists a bounded linear operator
                             γ † : H 1/2 (Γ) → H 1 (D)
such that γγ † φ = φ, φ ∈ H 1/2 (Γ) (McLean 2000, Theorem 3.37). It follows
from (A.7) that, for 1 ≤ p ≤ 2, Lp (Γ) ⊂ H s (Γ), for s < −θ(d − 1), where θ
280       S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

is given by (A.6), and that, for some constant C > 0 depending only on p,
s, and Γ,
                    φH s (Γ) ≤ CφLp (Γ) , φ ∈ Lp (Γ).         (A.25)
For example, this inequality holds for 2(d − 1)/d < p ≤ 2 if s = −1/2.
  An essential tool throughout is the following version of the divergence
theorem (e.g., McLean 2000, Theorem 3.34).
Theorem A.4. (Divergence theorem) If D is a Lipschitz open set and
      ∞ (D))d then
F ∈ (Ccomp
                               
                     ∇ · F dx =   n · γF ds,
                          D              Γ
where n is the unit normal outwards from D.
  An important consequence of the divergence theorem, of the density of
  ∞ (D) in H s (D), and of the continuity of the trace and normal derivative
Ccomp
operators, is Green’s ﬁrst identity:
                                  
    ∇u · ∇v̄ dx = −     v̄ ∆u dx + γv̄ ∂n u ds, u ∈ H 2 (D), v ∈ H 1 (D).
  D                   D              Γ
                                                                     (A.26)
   For every Lipschitz open set D ⊂ Rd , let H 1 (D; ∆) denote the set of
v ∈ H 2 (D) = W21 (D) such that ∆v ∈ L2 (D) exists in a weak sense, that is,
there exists w ∈ L2 (D) such that D wu dx = D v∆u dx, for all u ∈ C0∞ (D),
in which case we deﬁne ∆v := w. H 1 (D; ∆) is a Hilbert space with the inner
product
                                 
                                   
              (u, v)H 1 (D;∆) :=     ∆u ∆v̄ + ∇u · ∇v̄ + u v̄ dx.
                                D
A standard result (Theorem 3.40 in McLean 2000) is that C0∞ (D) is dense
in H01 (D) := {u ∈ H 1 (D) : γu = 0}. This, together with (A.26) and the
weak deﬁnition of ∆v, imply the following version of Green’s ﬁrst identity:
                       
        ∇u · ∇v̄ dx = −   v̄ ∆u dx, u ∈ H 1 (D; ∆), v ∈ H01 (D).    (A.27)
      D                   D
   In the case that D is Lipschitz, the above formula (A.26) provides a means
of extending the deﬁnition of ∂n to a bounded operator ∂n : H 1 (D; ∆) →
H −1/2 (Γ). Recalling that H −1/2 (Γ) is a realization of the dual space of
H 1/2 (Γ) and recalling the isomorphism φ → φ∗ which takes H −1/2 (Γ) to
(H 1/2 (Γ))∗ , one deﬁnes φ = ∂n u ∈ H −1/2 (Γ), for every u ∈ H 1 (D; ∆), and
an associated φ∗ ∈ (H 1/2 (Γ))∗ , by
                          
                  ∗
                             
     φ, ψΓ = φ (ψ) :=       ∇u · ∇v̄ + v̄ ∆u dx, ψ ∈ H 1/2 (Γ),       (A.28)
                          D

where v := γ † ψ ∈ H 1 (D) satisﬁes γv = ψ. We will use the deﬁnition (A.28)
                 High-frequency acoustic scattering                          281

of ∂n u ∈ H −1/2 (Γ) particularly with ψ = γw, for some w ∈ H 1 (D), when
v = γ † γw on the right-hand side of this equation. In general γ † γw = w, but
w − γ † γw ∈ H01 (D) so that it follows from the deﬁnition (A.28) and (A.27)
that
                  
                     
   ∂n u, γwΓ =       ∇u · ∇w̄ + w̄ ∆u dx, u ∈ H 1 (D; ∆), w ∈ H 1 (D),
                   D
                                                                       (A.29)
another version of Green’s ﬁrst identity. When u ∈ H 2 (D) ⊂ H 1 (D; ∆),
it follows, comparing (A.26) and (A.29), that the two deﬁnitions we have
made for ∂n u coincide.
   The following regularity theorem (see McLean 2000, Theorem 4.24, or
Nečas 1967) will be very useful in this article. This result is proved using
Rellich-identity-type arguments, of the sort that are central to many of our
results in Section 5.

Theorem A.5. Suppose D is a Lipschitz open set and u ∈ H 1 (D; ∆).

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 'Theorem 4.30'
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
exec
/bin/bash -lc "sed -n '1742,1789p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Theorem 2.27.         For k ≥ 0, η ∈ C, |s| ≤ 12 , and η̂ ∈ L∞ (Γ), the mappings
       Ak,η : H s+1/2 (Γ) → H s+1/2 (Γ),       Ak,η : H s−1/2 (Γ) → H s−1/2 (Γ),
                                                
       Bk,η : H s+1/2 (Γ) → H s−1/2 (Γ),       Bk,η : H s+1/2 (Γ) → H s−1/2 (Γ),
                                               
      Ck,η,η̂ : H s+1/2 (Γ) → H s−1/2 (Γ),    Ck,η,η̂ : H s+1/2 (Γ) → H s−1/2 (Γ),
are bounded. Further, for k > 0 and Re η = 0 the mappings for Ak,η , Ak,η ,
Bk,η and Bk,η                                                
                are invertible; the mappings for Ck,η,η̂ and Ck,η,η̂ are also
invertible provided also that Re η̂ ≥ 0.
Proof. That these mappings are bounded follows from Theorems 2.17 and
2.18. It is enough (cf. Remark 2.24) to show the invertibility of Ak,η , Bk,η ,
and Ck,η,η̂ , with the invertibility of the other operators following by passing
to adjoints. A main step in proving the invertibility of these three operators
is to show that each is Fredholm of index zero for |s| ≤ 1/2. But this fol-
lows from Theorem 2.25 since, for |s| ≤ 12 , Ak,η is a compact perturbation
of 12 I + Dk and Bk,η and Ck,η,η̂ are compact perturbations of Hk . These
compactness results follow from the boundedness of the mappings in The-
orem 2.17 and that the operator embedding H t (Γ) into H r (Γ) is compact
for −1 ≤ r < t ≤ 1. To establish invertibility, it remains to show injectivity
and, arguing as in the proof of Theorem 2.25, it is enough to show this
injectivity for the standard case s = 0. We give the proof of injectivity for
just one of these operators, namely Ak,η , which is the focus of much of the
rest of this article, following Theorem 2.7 in Chandler-Wilde and Langdon
(2007). The proofs for the other operators are similar.
   So suppose that φ ∈ H −1/2 (Γ) and Ak,η φ = 0 and let u = Sk φ. Then,
using (2.41) and Theorems 2.14 and 2.15, we see that u satisﬁes the interior
impedance problem (2.5) with h = 0 and β = η/k, in particular ∂n− u −
iηγ− u = Ak,η φ = 0. It follows from Theorem 2.3 that, provided Re η = 0,
u = 0 in Ω− . This (together with Theorems 2.14 and 2.15) implies that
u in Ω+ satisﬁes the homogeneous exterior Dirichlet problem ((2.12) with
h = 0), in particular γ+ u = γ− u = 0. It follows from Corollary 2.9 that
u = 0 in Ω+ so that φ = ∂n− u − ∂n+ u = 0.
  The implications of this for our combined potential integral equation for-
mulations is spelled out in the following corollary. This corollary provides
further the promised proof of the existence part of Theorem 2.10.
                 High-frequency acoustic scattering                         127

Corollary 2.28. Suppose that k > 0 and η ∈ C with Re η = 0. Then
both the following statements hold.
 (i) For every h ∈ L2 (Γ) the integral equation (2.71) has exactly one solu-
     tion φ ∈ L2 (Γ), and if h ∈ H s (Γ) for 0 ≤ s ≤ 1 then also φ ∈ H s (Γ).
     If h ∈ H 1/2 (Γ) and φ ∈ H 1/2 (Γ) is the unique solution of (2.71), then
     u given by (2.70) is the unique solution of (2.12). Conversely, if u is
     the unique solution of (2.12) then ∂n+ u ∈ H −1/2 (Γ) is the unique so-
     lution of (2.68). Further, if h = γ+ u ∈ H s (Γ) for 1/2 < s ≤ 1 then
     ∂n+ u ∈ H s−1 (Γ).
(ii) For every h ∈ H −1 (Γ) the integral equation (2.73) has exactly one

exec
/bin/bash -lc "sed -n '1,145p' ../literature/papers/1709.07878v1.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
                                               UNIQUENESS IN INVERSE SCATTERING PROBLEMS WITH
                                                PHASELESS FAR-FIELD DATA AT A FIXED FREQUENCY
                                                                XIAOXU XU∗ , BO ZHANG† , AND HAIWEN ZHANG‡

                                                Abstract. This paper is concerned with uniqueness in inverse acoustic scattering with phaseless
                                           far-field data at a fixed frequency. The main difficulty of this problem is the so-called translation
arXiv:1709.07878v1 [math.AP] 22 Sep 2017




                                           invariance property of the modulus of the far-field pattern generated by one plane wave as the
                                           incident field. Based on our previous work (J. Comput. Phys. 345 (2017), 58-73), the translation
                                           invariance property of the phaseless far-field pattern can be broken by using infinitely many sets
                                           of superpositions of two plane waves as the incident fields at a fixed frequency. In this paper, we
                                           prove that the obstacle and the index of refraction of an inhomogeneous medium can be uniquely
                                           determined by the phaseless far-field patterns generated by infinitely many sets of superpositions of
                                           two plane waves with different directions at a fixed frequency under the condition that the obstacle
                                           is a priori known to be a sound-soft or non-absorbing impedance obstacle and the index of refraction
                                           n of the inhomogeneous medium is real-valued and satisfies that either n − 1 ≥ c1 or n − 1 ≤ −c1
                                           in the support of n − 1 for some positive constant c1 . To the best of our knowledge, this is the first
                                           uniqueness result in inverse scattering with phaseless far-field data. Our proofs are based essentially
                                           on the limit of the normalized eigenvalues of the far-field operators which is also established in this
                                           paper by using a factorization of the far-field operators.

                                              Key words. Uniqueness, inverse scattering, phaseless far-field pattern, Dirichlet boundary
                                           conditions, impedance boundary conditions, inhomogeneous medium

                                               AMS subject classifications. 78A46, 35P25


                                               1. Introduction. Inverse scattering by bounded obstacles and inhomogeneous
                                           media has wide applications in many areas such as radar and sonar detection, geo-
                                           physical prospection, medical imaging and nondestructive testing (see, e.g. [11]). The
                                           present paper is concerned with inverse scattering with phaseless far-field data asso-
                                           ciated with incident plane waves.
                                               To provide a precise description of the problem, assume that the obstacle D is an
                                           open and bounded domain in R3 with C 2 -boundary ∂D such that the exterior R3 \ D
                                           of D is connected. Consider the time-harmonic (e−iωt time dependence) plane wave
                                                                             ui = ui (x, d) := exp(ikd · x)
                                           which is incident on the obstacle D from the unbounded part R3 \D, where d ∈ S2
                                           is the incident direction with S2 denoting the unit sphere in R3 , k = ω/c > 0 is the
                                           wave number, ω and c are the wave frequency and speed in the homogeneous medium
                                           in R3 \D. Denote by us the scattered field. Then the total field u := ui + us outside
                                           an impenetrable obstacle D satisfies the exterior boundary value problem:
                                                                                  ∆u + k 2 u = 0 in R3 \ D,                               (1.1a)
                                                                                       Bu = 0 on ∂D,                                      (1.1b)
                                                                               s         
                                                                               ∂u       s
                                                                        lim r      − iku = 0, r = |x|.                                     (1.1c)
                                                                       r→∞     ∂r
                                              ∗ Academy of Mathematics and Systems Science, Chinese Academy of Sciences, Beijing 100190,

                                           China and School of Mathematical Sciences, University of Chinese Academy of Sciences, Beijing
                                           100049, China (xuxiaoxu14@mails.ucas.ac.cn)
                                              † NCMIS, LSEC and Academy of Mathematics and Systems Science, Chinese Academy of Sciences,

                                           Beijing, 100190, China and School of Mathematical Sciences, University of Chinese Academy of
                                           Sciences, Beijing 100049, China (b.zhang@amt.ac.cn)
                                              ‡ Academy of Mathematics and Systems Science, Chinese Academy of Sciences, Beijing 100190,

                                           China (zhanghaiwen@amss.ac.cn)
                                                                                             1
2                              X. Xu, B. Zhang, and H. Zhang


Here, (1.1a) is the well-known Helmholtz equation, (1.1c) is the Sommerfeld radia-
tion condition which ensures the uniqueness of the scattered field us . The boundary
condition B in (1.1b) depends on the physical property of the obstacle D:
                  (
                    Bu = u             for a sound-soft obstacle,
                    Bu = ∂u/∂ν + ηu for an impedance obstacle,

where ν is the unit outward normal to the boundary ∂D and η is the impedance
function satisfying that Im[η(x)] ≥ 0 for all x ∈ ∂D. In this paper, we assume
that η ∈ C(∂D), that is, η is continuous on ∂D. If Im[η(x)] > 0 for all x ∈ ∂D,
we say the impedance boundary condition is absorbing; if Im[η(x)] = 0 for all x ∈
∂D, we say the impedance boundary condition is non-absorbing. When η = 0, the
impedance boundary condition becomes the Neumann boundary condition (sound-
hard obstacles), so the Neumann boundary condition is non-absorbing.
     The problem of scattering of a plane wave by an inhomogeneous medium is mod-
elled by the medium scattering problem:

                                 ∆u + k 2 n(x)u = 0 in R3 ,                          (1.2a)
                                  s          
                                  ∂u
                           lim r      − ikus = 0, r = |x|,                           (1.2b)
                          r→∞     ∂r

where u = ui + us is the total field, us is the scattered field, and n in the reduced wave
equation (1.2a) is the refractive index characterizing the inhomogeneous medium. In
this paper, we assume that m := n − 1 has compact support D and n ∈ L∞ (D) with
Re[n(x)] > 0 and Im[n(x)] ≥ 0 for all x ∈ D. If Im[n(x)] > 0 for all x ∈ D, then the
medium is called absorbing; if Im[n(x)] = 0 for all x ∈ D (so n is real-valued), then
the medium is called non-absorbing.
     The existence of a unique (variational) solution to the problems (1.1a)-(1.1c) and
(1.2a)-(1.2b) has been proved in [11, 17, 18] (see Theorem 3.11 in [11] and Theorem
1.1 in [17] for the exterior Dirichlet problem, Theorem 2.2 in [17] for the exterior
impedance problem and Theorem 6.9 in [18] for the medium scattering problem (1.2a)-
(1.2b)). In particular, it is well-known that the scattered field us has the asymptotic
behavior:
                                                   
                    s          eik|x|   ∞             1
                  u (x, d) =           u (x̂, d) +           , |x| → ∞
                                |x|                  |x|

uniformly for all observation directions x̂ = x/|x| ∈ S2 , where u∞ (x̂, d) is the far field
pattern of us which is an analytic function of x̂ ∈ S2 for each d ∈ S2 and of d ∈ S2 for
each x̂ ∈ S2 (see, e.g., [11]).
     The inverse scattering problem is to determine the shape and location of the
obstacle D and its physical property or the index of refraction n of the medium from
the near-field (the scattered field us or the total field u) or the far field pattern u∞ .
In many practical applications, the phase of the near-field or the far-field pattern can
not be measured accurately compared with its modulus or intensity. Thus, it is often
desirable to recover the obstacle and the medium from the modulus or intensity of
the near-field or the far-field pattern (or the phaseless near-field data or the phaseless
far-field data). The inverse scattering problem with phaseless near-field data (|us | or
|u| on a measurement surface enclosing the obstacle or the medium) or the phaseless
far-field pattern |u∞ | is called the inverse scattering problem with phaseless data, while
                 Uniqueness in inverse scattering with phaseless far-field data        3

the inverse scattering problem with the near field data (the scattered field us or the
total field u on a measurement surface enclosing the obstacle or the medium) or the
far-field pattern u∞ is called the inverse scattering problem with full data.
     Over the past three decades, inverse scattering problems with full data have been
extensively studied mathematically and numerically (see, e.g., the monographs [11,17]
and the references quoted there). The inverse scattering problem with phaseless near-
field data is also called the (near-field) phase retrieval problem in optics and other
physical and engineering sciences and has also been widely studied numerically over
the past decades (see, e.g. [6, 7]). For examples, many reconstruction algorithms have
been developed to recover the obstacle or the refractive index of the medium from
the phaseless near-field data (or the phaseless total near-field data), corresponding to
plane wave incidence or point source incidence (see, e.g. [8–10, 25, 28, 29, 34, 36] and
the references quoted there). However, few results are available for the mathematical
study (such as uniqueness and stability) of the near-field phase retrieval problem.
This is mainly because Rellich’s lemma (see [11, Lemma 2.12]), which not only ensures
uniqueness for scattering solutions and also establishes the one-to-one correspondence
between the scattered fields and their far-field patterns and plays an essential role
for the mathematical study of the inverse scattering problems with full data, dose
not work any more for inverse scattering with phaseless data. This fact makes the
phaseless inverse scattering problems much more difficult to study mathematically.
Recently, a uniqueness result has been established in [19] for recovering a nonnegative,
smooth, compactly supported, real-valued potential from the phaseless near-field data
corresponding to all incident point sources placed on a spherical surface for an interval
of frequencies. This uniqueness result was extended in [20] to the case of recovering

web search: Chandler-Wilde Graham Langdon Spence On a bounded Lipschitz domain H^-s boundary is the continuous sesquilinear dual of H^s boundary for |s|<=1 trace H1 H1/2 bounded right inverse weak normal derivative Delta u L2 H-1/2 Green first identity A.24 A.28 ...
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

exec
/bin/bash -lc "rg -n 'Theorem 3\\.2|Theorem 5\\.3|V :=|eigenvector|March' ../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
9:                                          CRC Preprint 2020/6, March 2020
35:                                                March 11, 2020
250:Theorem 3.2. (a) The far field operator FDdir1 : L2 (S d−1 ) → L2 (S d−1 ) can be decomposed as
280:Remark 3.3. An immediate consequence of Theorem 3.2 is that the real part1
290:only finitely many positive eigenvalues. In Theorem 5.3 below we will significantly refine and extend
432:Dirichlet eigenvalue of −∆ in B. Then SB and Gdir    B are injective (cf. Theorem 3.2 (b)–(c)), and
821:Theorem 5.3 (Shape characterization for Dirichlet obstacles). Let D2 = ∅, and let B, D1 ⊆ Rd be
863:    Using Theorem 3.2 (d)–(e) we find that 12 (SD1 + SD   ∗ ) is a compact perturbation of the self-
878:    for all ψ ∈ L2 (S d−1 ), where c1 denotes the coercivity constant of SD1 ,i (see Theorem 3.2 (d)).
881:      V := span ψ ∈ L2 (S d−1 ) Gdir
882:                                 D1 ψ is an eigenvector of K
919:proof of Theorem 5.3.
990:                                      D     ψ is an eigenvector of K
994:      where c1 denotes the coercivity constant of SD1 ,i (see Theorem 3.2 (d)). The spectral theorem
1087:b = (cos φx , sin φx )⊤ ∈ S 1 . Accordingly, the eigenvalues and eigenvectors of FDdir1 are given by
1118:(see, e.g., [9, (3.88)]). Accordingly, the eigenvalues and eigenvectors of the operator HB  B
1176:the eigenvalues and eigenvectors of Re(FDdir1 ) + HB  B                  n        n      n n∈Z with
1189:Using the criteria established in Theorem 5.3 and Theorem 5.5 (a)–(b) we obtain that
1354:    The characterization of the support of Dirichlet obstacles in Theorem 5.3 suggests that we count
1360:Theorem 5.3 suggests that Idir admits smaller values at test points zij inside the obstacle than for
1424:points zij inside, as suggested by Theorem 5.3. The lower value always coincides with the number of

web search: 'Theorem 3.2.'
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The source checks support the cited normalization, solvability, and regularity results. The remaining argument also checks out: matching produces a nonzero obstruction to strict coercivity, while removing negative angular modes still permits mass-one approximation. I found no errors or gaps and am preparing the JSON verdict.
web search: 
exec
/bin/bash -lc "sed -n '245,281p' ../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
The first result describes the factorization of the far field operator for Dirichlet obstacles.



                                                       4
Theorem 3.2. (a) The far field operator FDdir1 : L2 (S d−1 ) → L2 (S d−1 ) can be decomposed as
                                                                                 ∗
                                                 FDdir1 = −Gdir ∗   dir
                                                            D1 SD1 GD1 ,                                     (3.3)
                       1                                              1
       where Gdir
               D1 : H (∂D1 ) → L (S
                       2             2   d−1 ) maps f ∈ H 2 (∂D ) to the far field pattern w ∞ of the
                                                                 1
       unique radiating solution to the exterior Dirichlet boundary value problem (2.3a) and (2.3b).

(b) Gdir                                               2
     D1 is compact and one-to-one with dense range in L (S
                                                           d−1 ).


(c) If k2 is not a Dirichlet eigenvalue of −∆ in D1 , then SD1 is an isomorphism.

(d) Let SD1 ,i be the single layer operator (3.1) corresponding to the wave number k = i. Then SD1 ,i
    is self-adjoint and coercive, i.e., there exists c1 > 0 such that
                                                                                             1
                               hϕ, SD1 ,i ϕi ≥ c1 kϕk2 − 1                for all ϕ ∈ H − 2 (∂D1 ) .
                                                     H    2 (∂D1 )



(e) The difference SD1 − SD1 ,i is compact.

Proof. This is shown in [31, Lmms. 1.13–1.14 and Thm. 1.15].

Remark 3.3. An immediate consequence of Theorem 3.2 is that the real part1
                                                         1 dir                   ∗

exec
/bin/bash -lc "sed -n '827,891p' ../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:



                                                           12
(b) If B 6⊆ D1 , then Re(FDdir1 ) 6≤fin −HB
                                          ∗H .
                                            B
                                                 1                    1
Proof. (a) Let B ⊆ D1 . We define PB→Ddir                                dir
                                             : H 2 (∂B) → H 2 (∂D1 ) by PB→D    f := w|∂D1 , where w ∈
                                           1                                  1
      1    d
    Hloc (R \ B) is the unique radiating solution to the exterior Dirichlet boundary value problem
    (2.3a)–(2.3b) with D1 replaced by B (and D2 = ∅). Then P dir is a compact linear operator
    by standard interior regularity results, and the uniqueness of solutions to the exterior Dirichlet
    boundary value problem (see Lemma 2.1) implies that Gdir          dir dir
                                                                B = GD1 PB→D1 . Recalling (3.5), this
    shows that
                                                  ∗   dir           ∗
                                        H B = SB    (PB→D 1
                                                            )∗ Gdir
                                                                D1 .

    Substituting the factorization (3.3) gives
                                          1                                                   ∗
            Re(FDdir1 ) + HB
                           ∗
                             HB = −GdirD1     (S D 1 + S ∗
                                                         D1 ) − P dir
                                                                 B→D1 S B S B
                                                                              ∗
                                                                                (P dir
                                                                                  B→D1 )∗
                                                                                           Gdir
                                                                                            D1 .
                                            2
    Using Theorem 3.2 (d)–(e) we find that 12 (SD1 + SD   ∗ ) is a compact perturbation of the self-
                                                           1
    adjoint and coercive operator SD1 ,i , i.e.,
                                                                      dir ∗
                            Re(FDdir1 ) + HB  ∗
                                                HB = −Gdir
                                                       D1 SD1 ,i + K GD1

    with some compact self-adjoint operator K. Accordingly,
                                                              ∗                          ∗          ∗
              h(Re(FDdir1 ) + HB
                               ∗
                                 HB )ψ, ψi ≤ −c1 kGdir  2                dir     dir
                                                   D1 ψkH −1/2 (∂D1 ) + GD1 ψ, KGD1 ψ

    for all ψ ∈ L2 (S d−1 ), where c1 denotes the coercivity constant of SD1 ,i (see Theorem 3.2 (d)).
    We define the subspace
               n                     ∗
      V := span ψ ∈ L2 (S d−1 ) Gdir
                                 D1 ψ is an eigenvector of K
                                                                                                    o
                                                          associated to an eigenvalue larger than c1 .

    The spectral theorem for compact self-adjoint operators shows that V is finite dimensional.
    Accordingly,
                        h(Re(FDdir1 ) + HB
                                         ∗
                                           HB )ψ, ψi ≤ 0   for all ψ ∈ V ⊥ .


exec
/bin/bash -lc "rg -n -A 40 'Theorem 5\\.5' ../literature/papers/Albicker_Griesmaier_2020_published.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
992:Theorem 5.5 (shape characterization for mixed obstacles). Let B, D1 , D2 ⊆ Rd be open and
993-Lipschitz bounded. Assume that k2 is neither a Dirichlet eigenvalue of −Δ in D1 and B nor a
994-Neumann eigenvalue of −Δ in D2 .
995-(a) If D1 ⊆ B, then −HB∗ HB ⩽fin Re(FDmix ).
996-(b) Suppose that Rd \(B ∪ D1 ∪ D2 ) is connected and that ∂D1 is piecewise C1 smooth. If
997-    D1  B, then −HB∗ HB ⩽
998-                          fin Re(FDmix ).
999-(c) If D2 ⊆ B, then Re(FDmix )⩽fin HB∗ HB .
1000-(d) Suppose that Rd \(B ∪ D1 ∪ D2 ) is connected and that ∂D2 is piecewise C1 smooth. If
1001-                            fin HB∗ HB .
1002-    D2  B, then Re(FDmix )⩽
1003-
1004-Remark 5.6. The results in theorem 5.5 remain true in the special case, when D2 = ∅ and
1005-FDmix = FDdir1 , and also in the special case, when D1 = ∅ and FDmix = FDneu
1006-                                                                          2
1007-                                                                             . The corresponding
1008-shape characterizations complement the results established in theorems 5.3 and 5.4.            ♦
1009-                                                    14
1010-Inverse Problems 36 (2020) 085014                                                             A Albicker and R Griesmaier
1011-
1012-
1013-
1014-Proof.
1015-(a) Let D1 ⊆ B. It has been shown in [31, lemma 3.5] that
1016-                                                                ∗                                 
1017-                                                          HB             ID1    0                   HB
1018-                       Re(FDmix ) + HB∗ HB =                                               + K
1019-                                                        (∂H)D2            0    −ND−12 ,i          (∂H)D2
1020-
1021-    with some compact self-adjoint operator K, i.e., Re(FDmix ) + HB∗ HB is a compact pertur-
1022-    bation of a self-adjoint and coercive operator. Similar to the proof of theorem 5.3(a) this
1023-    implies (a).
1024-(b) Let Rd \(B ∪ D1 ∪ D2 ) be connected and let ∂D1 be piecewise C1 smooth. We suppose
1025-    that there exists a finite dimensional subspace V1 ⊆ L2 (Sd−1 ) such that
1026-
1027-                       − HB∗ HB ψ, ψ ⩽ Re(FDmix )ψ, ψ                      for all ψ ∈ V1⊥ .
1028-
1029-     Combining theorem 3.6(a) with theorems 3.2 and 3.4(d) and (e), we find that
1030-                                                                                                          
1031-                                            1 mix        ∗                          SD1 ,i     0                     ∗
1032-                       Re(FDmix ) =           (FD + FDmix ) = −Gmix

web search: Albicker Griesmaier Herglotz trace H_B adjoint G_B S_B bounded Lipschitz obstacle single layer Dirichlet far field compact separated boundaries G_B = G_D P Theorem 5.3 equation 3.5
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c2475b744f677042fb0ec4f908e6fbf7b25bad2e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c2475b744f677042fb0ec4f908e6fbf7b25bad2e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c2475b744f677042fb0ec4f908e6fbf7b25bad2e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c2475b744f677042fb0ec4f908e6fbf7b25bad2e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T172623Z_a86f8bd5cf92/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
135,232
{
  "verification_report": {
    "summary": "The proof establishes all five assertions. Checked Sections 1–9, the source register, the matrix illustration, and Addenda A–D sequentially. The statement supplies sufficient hypotheses and defines its mathematical objects. Strict nesting supplies the separated-boundary compact map P; connected exteriors supply uniqueness without an interior nonresonance assumption. No prohibited premise, source citation, or kernel removal was found.\n\nThe specified adjoints and FF4 constants give both exact factorizations and identity-plus-compact middle real parts. The spectral argument proves finiteness of E_b and E_c and inequality (1) with the correct angular images T E_a. The cutoff construction produces bounded W and q_d=W*p, and the Hilbert-space annihilator argument proves the exact closure criterion, including arbitrary finite-dimensional V. Interior Helmholtz estimates justify mass-one normalization.\n\nUnder matching, the unitary identities yield both corrected zero columns and hence Bq_d=0 and B_cq_d=B_c*q_d=Q_cq_d=0. The nonzero trace proves q_d is nonzero; evaluation and Cauchy–Schwarz give the claimed positive distance bounds. The projection argument handles the bare comparison, and the limiting quadratic forms exclude every other strict-coercivity exception admitting the prescribed source. The negative angular eigenspace is finite dimensional, lies in range(T), and vanishes at d under matching, which proves (7) and the asserted distinction between the angular spaces. Cap limits also establish (8).\n\nExternal references were checked through arXiv theorem search followed, where necessary, by primary-source retrieval. The relevant statements and conventions agree with [Albicker–Griesmaier, published 2020](https://publikationen.bibliothek.kit.edu/1000123682/87679145), [Xu–Zhang–Zhang, v1](https://arxiv.org/pdf/1709.07878v1), [Chandler-Wilde–Graham–Langdon–Spence](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf), and [Hunter, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). No critical errors or gaps remain. This verdict accepts the stated conditional limitation result; it does not establish general uniqueness or existence of a matching obstacle pair.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
