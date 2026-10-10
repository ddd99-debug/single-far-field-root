# Exact local statements

General CB/SC remain UNRESOLVED. These are the six exact stored local statements in the frozen reconstruction packet. Acceptance, independent reconstruction, formalization and expert review are separate states recorded in STATE_DELTA.json. Historical wrapper labels remain unchanged inside exact content. For the first fact's ambiguous detector-sequence phrase, read reviews/DETECTOR_READING_NOTE.md: detector sequence means L(P_N), whose finite limit is negative mass; -L(P_N) has the positive limit. Both independent reports make this same clarification. The exact original body below is preserved.


---

## Fact 4438cebb4584682f

Fix d in S^2={omega in R^3:|omega|=1}. Let A be the complex algebra of restrictions to S^2 of polynomials in three real variables, with involution f*=conjugate(f). Let I_d={R in A:R(d)=0}. Let L:A->C be complex linear, Hermitian (L(conjugate(f))=conjugate(L(f))), and satisfy L(1)=0 and L(conjugate(R)R)>=0 for every R in I_d. No continuity of L is assumed.

Write Pi=I_3-dd^T, the orthogonal projection onto the tangent plane T_d S^2. For a smooth function f on S^2, grad_S f(d) and Hess_S f(d) denote its Riemannian gradient and covariant Hessian at d for the round unit sphere; the Hessian is regarded as a 3 by 3 bilinear form which is zero in the radial direction. Matrix contraction is Q:H=sum_ij Q_ij H_ij.

Then there is a unique triple (b,Q,nu), where b is a real vector with b.d=0, Q is a real symmetric positive semidefinite 3 by 3 matrix satisfying Qd=0, and nu is a positive Borel measure on S^2\{d} satisfying integral |omega-d|^2 dnu(omega)<infinity, such that, for every f in A,
L(f)=b.grad_S f(d)+(1/2)Q:Hess_S f(d)
 + integral_{S^2\{d}} [f(omega)-f(d)-grad_S f(d).(omega-d)] dnu(omega).
The integral is absolutely convergent. Conversely, every such triple defines a functional with the stated properties. In particular these algebraic hypotheses imply an extension given by this formula to C^2(S^2), bounded for its C^2 norm; they do not imply a finite signed measure representation.

For the polynomials P_N(omega)=((1+d.omega)/2)^N, N=0,1,2,..., one has exactly
L(P_N)=-(N/4)tr Q - integral_{S^2\{d}} [1-((1+d.omega)/2)^N] dnu(omega).
Thus -L(P_N) is nonnegative and nondecreasing. The detector sequence is bounded if and only if Q=0 and nu(S^2\{d})<infinity, and in this case its limit is -nu(S^2\{d}); it imposes no restriction on b.

The stronger bound |L(f)|<=C ||f||_{C(S^2)} for all f in A and some finite C holds if and only if Q=0, nu is finite, and b=integral Pi(omega-d) dnu(omega). In that case the unique representing signed measure is
mu=nu-nu(S^2\{d}) delta_d,
where nu is extended by zero at d. In particular every nonzero L with this stronger bound has a strictly negative atom at d.

More specifically, let sigma be ordinary surface area on S^2, and let beta be any nonzero real tangent vector at d. The functional
L_beta(f)=integral_{S^2}[f(omega)-f(d)] dsigma(omega)+beta.grad_S f(d)
satisfies all the above algebraic hypotheses and L_beta(|R|^2)>0 for every nonzero R in I_d. For every N it satisfies L_beta(P_N)=-4*pi*N/(N+1), exactly the same detector values as the signed measure sigma-4*pi*delta_d, but L_beta has no finite signed measure representation.

This theorem concerns polynomial functionals. It asserts neither that each such functional is realized by a Helmholtz shell eigenfield nor the existence of a pair of scattering obstacles.

---

## Fact b94bf5a4f5a56f58

Let k>0 and d in S^2 be fixed, and put p(x)=exp(ik d.x). Let D_- and D_+ be nonempty bounded open subsets of R^3 with complete smooth embedded one-sided boundaries Gamma_- and Gamma_+. Assume their materials, entire boundaries, and own exteriors are connected, and closure(D_-) is compactly contained in D_+. Set Omega=D_+\closure(D_-) and
E={v in H_0^1(Omega;C):(Delta+k^2)v=0}.
This is the complete complex Dirichlet eigenspace, including every multiplicity. The material-outward normals are denoted nu_±. Define
A v(x)=integral_{Gamma_+} exp(ik|x-y|)/(4pi|x-y|) partial_{nu_+}v(y) dS_y, x in D_+,
where the derivative is taken from Omega in the same material-outward direction.

Let a in R^3 and let G be a subgroup of O(3) such that every map x -> a+R(x-a), R in G, preserves each of D_- and D_+. Its action on functions is
(T_R f)(x)=f(a+R^{-1}(x-a)).
Let O_d={Rd:R in G}, and let C^(O_d) be the vector space with basis {epsilon_e:e in O_d}, each vector having finite support, on which G acts by R epsilon_e=epsilon_{Re}.

If there exists v in E with A v=p throughout D_+, then there is an injective G-equivariant linear map C^(O_d)->E. Therefore |O_d|<=dim_C E, and in particular an infinite orbit O_d is impossible. If G is finite and H={R in G:Rd=d}, then the permutation representation on G/H must occur as a subrepresentation of E. Equivalently, for every irreducible complex representation V of G, its multiplicity in E must be at least dim V^H, where V^H is the H-fixed subspace.

Consequently, if any of these necessary representation conditions fails, the complete far fields for the sound-soft obstacles D_- and D_+ cannot agree for the single fixed unit plane wave p (using s(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2)).

Two explicit consequences are:
(i) if both obstacles are invariant under all rotations about the same line {a+t e:t in R} and d is not parallel to its unit direction e, their far fields for p differ for every k>0, with no shell nonresonance or multiplicity assumption;
(ii) if both are invariant under inversion x->2a-x and at k^2 the full shell eigenspace has zero even subspace or zero odd subspace, their far fields for p differ. Equal far fields would require nonzero even and nonzero odd shell eigenfunctions at the same k^2, even when the eigenvalue has arbitrary multiplicity within one parity.

There is also a direct phase-sensitive separation test: if a finite sum C=sum_{j=1}^m c_j T_{R_j}, with m>=1, R_j in G and c_j in C, annihilates all of E but does not annihilate p|D_+, then A v=p is impossible. For any x_0 in D_+ with (Cp)(x_0)!=0, the functional lambda(f)=(Cf)(x_0) annihilates A(E) and separates the actual source p.

The common symmetry and representation hypotheses are additional restrictions, not consequences of the general connected-boundary assumptions. The conclusion gives no exclusion for arbitrary nonsymmetric nested pairs or for an axial incidence with a one-point rotational orbit.

---

## Fact e134fee5ad2d6fa8

Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

---

## Fact 9f9202935386ed39

Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
D_j be a nonempty bounded open subset of R^3 with a complete one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j be its sound-soft total field,
where (Delta+k^2)U_j=0 in G_j, U_j=0 on Gamma_j, and s_j is outgoing.
Write F_j for the complete complex far field with the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve C lying in a plane. Let gamma:R/(L Z)->C be an
arclength parametrization, where L>0 is its length. Assume its curvature
K(s)=|gamma''(s)| is strictly positive everywhere. Put
e(s)=-gamma''(s)/K(s), choose a constant unit normal b to its plane, and
use the tube coordinates

    X(s,x,y)=gamma(s)+x e(s)+y b.

Define the real smooth periodic function

    Q(s)=[K(s)^2-(log K(s))'']/4,

where primes denote arclength derivatives. Assume the explicit bound

    Q(s)<(2 pi/L)^2 for every s.

Assume that in this tube the two original walls have exact normal-fiber
graph descriptions, with smooth L-periodic real functions f_1,f_2:

    Gamma_1: (x,y)=(rho,f_1(s,rho)),
    Gamma_2: (x,y)=rho(cos alpha,sin alpha)
                      +f_2(s,rho)(-sin alpha,cos alpha),

where alpha is either pi/3 or 2 pi/3, and

    f_j(s,0)=partial_rho f_j(s,0)=0, j=1,2, and every s.

Put eta=cos(3 alpha), c(s)=partial_rho^2 f_1(s,0), and assume the
matched second-jet condition partial_rho^2 f_2(s,0)=eta c(s).
Define beta_j(s)=partial_rho^3 f_j(s,0),
lambda_j(s)=partial_rho^4 f_j(s,0), and

    Lambda(s)=lambda_2(s)-eta lambda_1(s)
                        -2 sqrt(3)c(s)[beta_1(s)+beta_2(s)].

The functions c, beta_1, and beta_2 need not vanish or be constant.

If Lambda(s)<=0 for every s, then F_1 and F_2 are not identical.

The exact necessary leading-jet equation under hypothetical far-field
equality is as follows; this equation requires neither the displayed
curvature bound nor the sign assumption on Lambda. Multiply the common
one-sided boundary jets of U_1,U_2 by h^(1/2), where h=1+K(s)x. Let
W_r(s,x,y) be the resulting degree-r homogeneous normal Taylor section,
and let m be the least r for which W_r is not identically zero on C.
Then m is a positive multiple of 3 and W_m=a(s) Im(x+iy)^m for a
nonzero smooth complex L-periodic function a satisfying

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).

Equivalently A=K^(1/2)a satisfies

    A''+[Q+c_m Lambda/K]A=0.

Every nonzero real phase projection of the physical field obeys the same
rule with its own least degree. Under the curvature and sign bounds,
the real periodic kernel at each m has dimension at most one, and there
is at most one m with a nonzero periodic kernel. This is incompatible
with the two independent real phase components of the prescribed plane
response.

For a circle of radius R>0, K=1/R and L=2 pi R, so the curvature bound
holds automatically. Its leading equation reduces to

    a''+[1/(4R^2)+R(m+1)(m+2)Lambda/(3 sin alpha)]a=0.

All walls and hidden fluid components remain those of the original pair.
No equality in a hidden common-fluid component, extension of the physical
PDE through material, analytic boundary, material nonresonance, simple
spectrum, global symmetry, or finite hidden-interface geometry is assumed.
Planarity, positive curvature, the curvature bound, and the wall-jet
conditions are additional local hypotheses. The result is a subclass
exclusion; general X, CB, and SC uniqueness are not asserted.

---

## Fact 2abf707933a28273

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

---

## Fact f240adcc527d81d1

# Unmatched second-wall jets at planar third angles

Fix \(k>0\) and \(d\in\mathbb S^2\) before selecting the obstacles, and
put \(p(z)=\exp(ikd\cdot z)\), with coefficient one. For \(j=1,2\), let
\(D_j\subset\mathbb R^3\) be nonempty bounded open sets with complete
one-sided embedded smooth boundaries \(\Gamma_j\) and connected own
exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their actual outgoing sound-soft total fields, satisfying
\((\Delta+k^2)U_j=0\) in \(G_j\) and \(U_j=0\) on all of \(\Gamma_j\).
Use the complete complex FF4 far fields
\[
s_j(r\theta)=\frac{e^{ikr}}{4\pi r}F_j(\theta)+O(r^{-2}).
\]
Let \(E\) be the unbounded component of \(G_1\cap G_2\).

Suppose \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
planar closed curve \(C\), parametrized by arclength
\(\gamma:\mathbb R/(L\mathbb Z)\to C\), with \(L>0\) and strictly
positive curvature \(K=|\gamma''|\). Put \(e=-\gamma''/K\), choose a
constant unit normal \(b\) to the plane, and use
\[
X(s,x,y)=\gamma(s)+xe(s)+yb.
\]
Suppose the two original walls have, in a tube of this curve, the exact
fiber graph descriptions
\[
\begin{aligned}
\Gamma_1 &: (x,y)=(\rho,f_1(s,\rho)),\\
\Gamma_2 &: (x,y)=\rho(\cos\alpha,\sin\alpha)
                  +f_2(s,\rho)(-\sin\alpha,\cos\alpha),
\end{aligned}
\]
where \(\alpha\in\{\pi/3,2\pi/3\}\), the real functions \(f_j\) are
smooth and \(L\)-periodic in \(s\), and
\(f_j(s,0)=\partial_\rho f_j(s,0)=0\).

Define the following real smooth periodic functions; all primes below
denote derivatives with respect to \(s\):
\[
\begin{gathered}
\zeta=\sin\alpha=\sqrt3/2,\qquad \eta=\cos(3\alpha),\\
c_j=\partial_\rho^2f_j(s,0),\quad
\beta_j=\partial_\rho^3f_j(s,0),\quad
\lambda_j=\partial_\rho^4f_j(s,0),\\
R_1=\frac{c_2+\eta c_1/2}{\zeta},\qquad
R_2=\frac{-\eta c_2/2-c_1}{\zeta},\\
\delta=\frac{c_2-\eta c_1}{\zeta},\qquad P=K-\delta,\\
\Lambda=\lambda_2-\eta\lambda_1
       +2(\beta_2R_2-\eta\beta_1R_1)
       -3(c_2^3-\eta c_1^3).
\end{gathered}                                                    \tag{S1}
\]
There is no matched-second-jet assumption.

The first resonant residual, without any assumption on the sign or zeros
of \(P\), is the following necessary identity under hypothetical
\(F_1=F_2\). Multiply the common one-sided wall jets of the actual fields
by \(h^{1/2}\), where \(h=1+Kx\), and write \(W_r\) for the resulting
degree-\(r\) homogeneous normal Taylor section. There is a least
\(m\) for which \(W_m\) is not identically zero on the loop. It belongs
to \(3\mathbb N=\{3,6,9,\ldots\}\), and
\(W_m=a(s)\operatorname{Im}(x+iy)^m\), with nonzero smooth complex
periodic \(a\). Put \(g_m=(m+1)(m+2)/(3\zeta)\). Then
\[
P a''+[K'+2(m+1)\delta']a'
 +\left[\frac{PK^2+K''}{4}-k^2\delta
          +(m+1)\delta''+g_m\Lambda\right]a=0.                 \tag{S2}
\]
The same assertion applies to every nonzero real phase projection of the
actual fields, using its own least degree. The sections \(W_{m+1}\) and
\(W_{m+2}\) are determined by \(a\) and the wall data. At degree
\(m+3\), (S2) is the compatibility condition, and the coefficient of
\(\operatorname{Im}(x+iy)^{m+3}\) remains free at this step. This is a
necessary finite-jet identity, not a sufficiency claim for arbitrary
amplitudes or a realization theorem for physical fields.

If \(P>0\), define
\[
\begin{gathered}
I=\int_0^L\frac{\delta'}P\,ds,\qquad
\Lambda_* =\Lambda-\frac{3\zeta(\delta')^2}{P},\\
Q_* =\frac14\left[K^2-(\log P)''-\frac{\delta''}P
                         -\left(\frac{\delta'}P\right)^2\right]
                    -\frac{k^2\delta}P.
\end{gathered}                                                     \tag{S3}
\]
Assume the explicit geometric and fixed-frequency conditions
\[
P>0,\qquad I=0,\qquad
Q_*<(2\pi/L)^2\ \text{everywhere},\qquad
\int_0^LQ_*\,ds>0,\qquad \Lambda_*\leq0\ \text{everywhere}.    \tag{S4}
\]
Then **\(F_1\) and \(F_2\) are not identical**.

More precisely, let
\(\phi(s)=\int_0^s\delta'(t)/P(t)\,dt\), which is periodic by \(I=0\).
For each admissible degree define
\[
A_m=\sqrt P\,e^{(m+3/2)\phi}a.
\]
Equation (S2) becomes the common periodic scalar family
\[
A_m''+\left[Q_*+g_m\frac{\Lambda_*}{P}\right]A_m=0.            \tag{S5}
\]
Every real periodic kernel has dimension at most one, and at most one
degree \(m\in3\mathbb N\) has a nonzero periodic kernel. If
\(\Lambda_*\equiv0\), no degree has a nonzero kernel. This excludes the
two independent real phase components forced by the prescribed plane.
The positive transformation is generally degree dependent; it is the
same \(\sqrt P\) for every degree when \(\delta\) is constant.

In particular, constant \(\delta=\varepsilon\leq0\) gives a subclass
with one common positive periodic weight, without second-jet matching.
Here \(P=K-\varepsilon>0\), \(I=0\), \(\Lambda_*=\Lambda\),
\[
Q_*=[K^2-(\log(K-\varepsilon))'']/4
                         -k^2\varepsilon/(K-\varepsilon),
\]
and the integral condition in (S4) is automatic. It suffices to check
the displayed upper bound for \(Q_*\) and \(\Lambda\leq0\).

For a circular loop, write \(K=K_0=2\pi/L>0\). Arbitrary smooth
variable mismatch is allowed whenever \(P=K_0-\delta>0\) and (S4)
holds: the drift period is automatically zero, and the formulas reduce to
\[
Q_*=\frac{K_0^2}{4}-\frac{k^2\delta}{P},\qquad
\Lambda_*=\Lambda-\frac{3\zeta(\delta')^2}{P},\qquad
A_m=P^{-(m+1)}a
\]
up to a positive constant factor in \(A_m\). Thus it suffices that
\[
0<Q_*<K_0^2\quad\hbox{everywhere},\qquad \Lambda_*\leq0.
\]
In particular, around each original matched circular-loop pair with
\(\Lambda<0\) everywhere there is a \(C^1\)-neighborhood of arbitrary
smooth periodic mismatch functions \(\delta=\varepsilon(s)\) realized by
original-wall diffeomorphisms. Every member of a sufficiently small such
neighborhood is excluded by the theorem, with one neighborhood working
for all \(m\). No equality on the mismatch function or its period has
to be imposed in this circular case.

This extension contains the entire matched-jet class of verified fact
**9f9202935386ed39**: at \(\delta=0\), (S1) reduces to its \(\Lambda\),
and \(Q_*=[K^2-(\log K)'']/4\) has positive integral. It also covers
original geometries outside that class. For each original pair in the
matched class satisfying the strict inequality \(\Lambda<0\) everywhere,
there is a family of compactly supported smooth ambient diffeomorphisms
\(\Phi_\varepsilon\), for all sufficiently small real \(\varepsilon\),
fixing \(\Gamma_1\) pointwise and fixing \(C\) and its tangent wall
planes, such that \((D_1,\Phi_\varepsilon(D_2))\) has exactly
\(\delta=\varepsilon\). Every sufficiently small member satisfies (S4).
For every nonzero \(\varepsilon\) it violates the old matched identity.
The allowed size of \(\varepsilon\) is independent of \(m\); the proof
uses the signed family (S5) for all degrees. Such original seed pairs
exist as smooth ball-like domains with prescribed annular graph patches,
as explicitly constructed in the proof, with no same-data assumption.

If the original pair is CB (both materials path connected and both
complete boundaries connected), these diffeomorphisms preserve CB, each
own connected exterior, exposure, and every common-fluid component.
The exclusion itself does not use CB topology to infer (S4). All original
walls, physical sources, hidden fluid, and resonant multiplicities are
retained. No arbitrary jet is asserted to be a physical scattering field.
General planar unmatched geometry, general X, CB and SC uniqueness remain
unresolved.
