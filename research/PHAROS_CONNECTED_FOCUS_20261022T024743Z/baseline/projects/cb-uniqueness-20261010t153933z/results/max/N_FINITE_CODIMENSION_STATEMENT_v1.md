Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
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
estimate. The general uniqueness target remains unresolved.

