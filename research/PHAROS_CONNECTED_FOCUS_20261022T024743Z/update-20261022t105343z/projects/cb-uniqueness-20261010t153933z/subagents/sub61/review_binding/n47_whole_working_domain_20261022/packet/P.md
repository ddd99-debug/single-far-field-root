# Integrated proof: actual scalar target on the fixed working collar

execution_backend: PHAROS. stage11n round47. AUTHOR_UNVERIFIED.
This is a single argument. New internal steps are not fact-graph premises.
The earlier N46 packet and R2B33 are guides, not accepted inputs. Their
steps needed here are included below. Accepted inputs are identified by
fact_id. No verification gate is authorized in this round.

## 1. Full unretuned limit at the same physical root

Retain the complete fixed design and all notation in S. Set
τ_h=h³exp(-μ/h), where μ² is the first disk Dirichlet eigenvalue.
Accepted be009316fe50f7a8, proof §§4–8, as carried by the exposed
accepted0344a2af43a272ae, gives the three moment-normalized physical
lifts w_h, their symmetric Schur matrix Z_h^Sch, the complete
zero-moment background v_h, and the actual coefficients α_h. Put
H_h=τ_h^-1 w_h, M_h=τ_h^-2 Z_h^Sch, c_h=τ_h α_h.
The exact decomposition and same-root limits on G_C are
U_h=v_h+H_h c_h,
H_h→H^+, v_h→V in Y, M_h→A-ikG=M, c_h→c,
G=F*F>0 real symmetric, b_j=4πF_j(-d), Mc=b.               (1.1)
Convergence of columns is operator convergence from C³ to Y. The
finite moment sources of v_h and w_h cancel in U_h; they have not
been removed from either component separately. The complete W_h
inverse in that accepted proof is uniformly bounded in ambient H¹
at this fixed design. All three modes are retained in W_h's definition.

For z∈C³, Im(z*Mz)=-k z*Gz; hence
||M^-1||≤[k λ_min(G)]^-1. The same bound with factor 2 holds for M_h
when h is small. This is a normalized three-dimensional inverse,
not the norm of the complete physical exterior inverse.

Here is the extension from the accepted seed to general supported
response data, proved internally. Let a be an H^(1/2) trace supported
in the fixed P. A Fourier half-space extension exp(-s sqrt(1+|ξ|²))
in a finite set of fixed charts, with smooth cutoffs and an extension
on both sides of the wall, gives an ambient H¹ lifting A_a satisfying
||A_a||_H¹≤C||a||_H^(1/2), with all cavity moments zero. Its support
misses the cavity, every mouth and every tuning support. This lifting
is allowed to be nonzero inside the fixed material near P. Correct
it by a member of the actual zero-wall complete complement W_h, using
the accepted bounded inverse, so that the corrected R_h a has zero
moments and its form pairing with every W_h test is zero. Thus
||R_h a||_H¹≤C||a||_H^(1/2), uniformly in h. Its finite-dimensional
volume source is confined to the cavity; it is homogeneous on G_C.

The trace R_h a−a on the fixed Γ is supported in the actual apertures,
of total area O(h²). The fixed-surface trace H¹→H^(1/2)(Γ)→L⁴(Γ)
and Hölder give
||R_h a−a||_L¹(Γ)≤C h^(3/2)||a||_H^(1/2).
The full accepted Poisson kernel bound from finite physical trace
measures to Y (be009, proof (1.3)–(1.4)) then gives
||R_h a−P_C^+a||_Y≤C h^(3/2)||a||_H^(1/2).                (1.2)

Let κ_h=∂νw_h|P and K_h=τ_h^-1 κ_h. The moment vector η_h of the
actual homogeneous outgoing response E_(D_h)^+a obeys
Z_h^Sch η_h=∫_P κ_h a dS. To fix the sign, integrate the equation
for a lift against the response in the bilinear outgoing form. The
fluid normal at the material wall is −ν, its wall term is −∫κ_h a,
the lift's moment source pairs with η_h, and the outgoing/outgoing
Wronskian at infinity vanishes. Equivalently,
B(w_h,R_h a)=−∫κ_h a and B(w_h,E_(D_h)^+a)=0.
Subtracting the moment part leaves exactly R_h a. Consequently
E_(D_h)^+a=R_h a+H_h M_h^-1∫_P K_h a dS.                 (1.3)
Both component sources are retained and cancel in this identity.

The normalized aperture measures of w_h have bounded total variation,
their masses converge at all endpoints, and their supports concentrate
at those endpoints, by the same accepted construction. The full
Poisson kernel and its x-normal derivative are smooth on the compact
product of the endpoint neighborhoods with a larger patch containing
P. Pairing with those measures shows K_h→K^+=∂νH^+ in C¹(P).
Accepted0344 also supplies q_h→q in C¹ on the protected region, with
one positive lower bound for their absolute values there. Combining
(1.1)–(1.3) proves
||E_(D_h)^+a−E_*a||_Y≤ω(h)||a||_H^(1/2), ω(h)→0,           (1.4)
where E_* is precisely (S1). No column, radiation cross term or
original-plane load has been dropped.

Multiplication by a C¹ function is bounded on the fixed H^(1/2)
patch space: in the fractional difference quotient separate
A(x)v(x)−A(y)v(y) into A(x)(v(x)−v(y)) and (A(x)−A(y))v(y);
the latter is bounded by the Lipschitz constant and an integrable
kernel. This proves, also for reciprocals using the positive margin,
||E_(D_h)^+a_h(f,r)−E_*a_*(f,r)||_Y
 ≤ω_1(h)(||f||_C²+||r||_C²), ω_1(h)→0.                    (1.5)
All norms and areas here are on the same exposed physical surface.

## 2. Analytic outer lifts, with the required uniform constants

The new continuation is proved here; it is not imported from the
author theorem R2B33 or from the rejected R16 package.

Choose a_o as in S and put C_j= {y+uN(y): |u|<j} for collar widths j.
Take a smooth normal ambient cutoff equal to one on C_(2a_o) and zero
outside C_(4a_o). Its displacement tN defines an ambient diffeomorphism
for |t| small. It fixes all D_h and an enclosing sphere S_R. It maps
B to B_t, preserves the topology and connectedness of the complete
shell, and gives exactly
N_t(y+tN)=N(y), J_t=det(I+tD_ΣN), dS_t=J_t dS,
1/2≤J_t≤2. The charts of Σ_t are κ_l+tN∘κ_l. On fixed smaller
complex chart patches they and their inverses have uniform analytic
coefficient bounds. No analytic compactly supported cutoff is claimed.

On B_R\closure(B), the full fixed outgoing variational form is
∫(∇u·∇bar v−k²u bar v)−<Λ_R^+u,bar v>, with zero trace on Σ.
The fixed full inverse and finite boundary estimates are supplied by
accepted9c6765dbbdd8695f, Part I §0, and be009 §4. In particular the
complete sphere DtN is a compact correction of its Laplace principal
part; the imaginary energy of a zero-wall null solution kills every
outer harmonic coefficient, and continuation gives a zero solution.
Conjugation supplies the incoming inverse. If M_ext is the maximum
of these two fixed inverse norms and C_form bounds the first change
of the pulled-back form, choose t_pre so
M_ext C_form t_pre≤1/2. The Neumann inverse has norm at most 2M_ext
for both signs. The same fixed boundary lift therefore gives
||E_t^±f||_H¹(B_R\B_t)≤C_ext||hat f||_H^(1/2)(Σ).          (2.1)
The hat denotes scalar pullback. Fixed-order boundary estimates are
uniform in this interval: tangential difference quotients in the
fixed charts, and recovery of the last two normal derivatives from
the uniformly nonzero normal principal coefficient, use a bounded
fixed set of smooth coefficient norms. This also justifies two
parameter derivatives in fixed smooth norms when needed below.

We spell out the external LOCAL analytic estimate used for the
additional factorial step. The precise source is Martin Costabel,
Monique Dauge and Serge Nicaise, Corner Singularities and Analytic
Regularity for Linear Elliptic Systems, Part I: Smooth domains
(2010), Theorem 2.7.1(i), equation (2.68), with Definition 2.2.31 and
Remark 2.6.8. The corresponding local estimate is Proposition 2.1 of
their Analytic Regularity for Linear Elliptic Systems in Polygons and
Polyhedra, arXiv:1002.1772v3 (2011; journal 2012). The primary source
read here is the Part I text, not a theorem-search snippet.

Its local statement is: for a second-order elliptic system L with
analytic coefficients at an analytic boundary portion, with analytic
order-one and order-zero boundary operators T,D covering its principal
operator, take nested bounded local sets Ω_i=U_i∩Ω with closure(U_1)
inside U_2 and all original boundary in Ω_2 in that portion. There is
A independent of u and integer n≥2 such that each H² solution has
|u|_H^n(Ω_1)/n! ≤ A^(n+1){||u||_H¹(Ω_2)
 +Σ_(l=0)^(n−2) [|Lu|_H^l(Ω_2)+||Tu||_H^(l+1/2)(Γ_2)
                                      +||Du||_H^(l+3/2)(Γ_2)]/l!}.
The proof's constants depend continuously on the local H² estimate,
chart radius, inverse normal principal coefficient, and analytic
coefficient bounds (Remark 2.6.8). Here |·| is the indicated top-order
Sobolev seminorm; the boundary terms are full trace norms.

Applicability is direct and does not assume a resonance-free interior.
Take L=−Δ−k² on real and imaginary parts, D the Dirichlet trace and
no T. In a flattened half-space the decaying principal solution for
nonzero tangential frequency is a multiple of exp(−|ξ'|x_3); its trace
is that multiple, so D covers L in the paper's sense. The normal
principal coefficient is positive, and analytic flattenings of the
compact family Σ_t have the uniform coefficient bounds just proved.
The local H² constant follows from the fixed finite estimates after
(2.1). Thus this exact local theorem has one A for the whole interval.
The outgoing condition is used only for (2.1), not as an analytic
boundary operator. The proof's nested-cutoff tangential commutator
estimate and normal-derivative recovery explain these dependencies;
no analyticity of the remote artificial boundary is required.

For compatible holomorphic chart data with sup norm H on radius r,
Cauchy's estimates on a smaller patch give
||f||_H^(l+3/2)≤C H K_r^(l+2)(l+2)!.
Insert this in the displayed theorem and (2.1). The sum divided by
l! is an exponential times a polynomial in l, bounded by a larger
exponential. Two additional derivatives for Sobolev embedding give
sup|∂^α E_t^±f|≤C_r H L_r^|α| |α|!.                      (2.2)
All constants are uniform in t and in the data. The same reasoning
applies to differences of data, because the full solver is linear.

Taylor's remainder and (2.2) extend the solution homogeneously through
each wall point by a fixed positive radius. Normal chart boxes can be
chosen so each overlap component meets the exterior. Identity there
glues their Taylor solutions on the complete two-sided collar. The
PDE continues because its analytic expression is zero on the exterior.
On a slightly smaller real collar, the interior harmonic lift
exp(ks)u(x) in four dimensions and the differentiated ball Poisson
kernel give an ambient bound C H L^n n!. Its Taylor series converges
on a uniform complex ball: the degree-n sum is bounded by
C H(3L max_i|z_i−x_i|)^n. Equal-radius complex balls with real centers
have convex overlaps meeting the real domain; a fixed smaller tube
therefore glues to one holomorphic field. This proves a bounded map
from each input chart radius r to a smaller chart radius for Λ_t^±f
and to a genuine complete real/complex collar for E_t^±f. It is a
bound for a complete continued solution, not just its boundary jet.

The source field U_j−W already solves Helmholtz on C_(8a_o). The
same harmonic ball argument proves that its H¹ bound e_j controls
its holomorphic field and normal trace by C e_j on fixed smaller
collars and chart radii. Alternatively the accepted Y bound supplies
these directly by Cauchy's formula. In particular, with one outer
constant C_seed, e_h≤C_seed(Q_des+E_des(h)) and
e_*≤C_seed Q_des on all input norms used here.

Only finitely many radius losses are needed: start with these field
and trace radii; apply (2.2) to the incoming solve of T_j and to the
fixed solve E_B^-q_B; form the products defining Δ_j and σ_j on a
smaller common radius; apply (2.2) to the outgoing datum Q_jσ_j and
to U_B|Σ_t. Let ℓ>0 be the minimum of the resulting real continuation
widths about Σ_t and τ_lift>0 a common complex width on their smaller
real collars. Decrease b to a positive number less than
min{a_o/16,ℓ/16}, and take t≤min{t_pre,b/4}. These continuations
then include C_(4b), since 4b+t<ℓ/2. Fix τ_B>0 small enough that
their holomorphic continuations include a neighborhood of the closed
complex τ_B-tube of C_(2b), and that the supplied U_j−W extensions do
also. Such τ_B is selected from the positive widths just constructed.
All selections depend only on the named fixed outer data. They occur
before the design accuracy, t and h are selected. No later shrinking
of the final working domain will depend on h or on the profiles.

For every fixed v_*>0 these lifts also control full complex FF4. On
an enclosing sphere their Cauchy data are bounded by (2.1) and fixed
interior estimates. The exterior Green formula gives exactly
F_v(ζ)=∫_(S_R)[v(y)∂_(n_y)e^(−ikζ·y)
                                  −e^(−ikζ·y)∂_(n_y)v(y)]dS_y.
Its kernel is entire in ζ, and on Q_(v_*) has magnitude and derivatives
bounded by constants involving exp(kRv_*) and sqrt(1+2v_*²). This is
the FF4 normalization; no 4π factor is missing. It proves the claimed
complete complex-direction bounds with no angular truncation.

## 3. Actual scalar, its eligibility, and its continuation

Put q_B=∂NU_B|Σ, β_B=Im(conjugate(q_B)Λ_B^-q_B), and
p_q=k||F_(E_B^+q_B)||²/(16π²)>0. Indeed q_B cannot be identically
zero: its zero Cauchy data with U_B|Σ=0 would force U_B=0 in its
connected exterior, contradicting its coefficient-one plane at
infinity. The full outgoing uniqueness then makes p_q strictly
positive. Bilinear reciprocity and incoming conjugation give
∫_Σ β_B=−p_q.                                            (3.1)
The signs use ∫bar q_B Λ^-q_B=conjugate(∫bar q_B Λ^+q_B).
The full radiation identity with FF4 is the accepted identity in
edce6d1507222d53, Part I, also reproduced in be009 §2 and 9c Part I.

For clarity the full moving-wall derivatives, rather than a frozen
DtN, underlie the expansion. For a fixed Helmholtz field U set
T=U|Σ, Q=∂NU, R=Λ^-T. Under constant normal speed one the incoming
solution has Eulerian derivative E^-(Q−R). With H=div_ΣN,
dot T=Q, dot Q=−HQ−(Δ_Σ+k²)T,
dot R=Λ^-(Q−R)−HR−(Δ_Σ+k²)T. At U=U_B, T=R=0;
therefore dot Δ=β_B. The area derivative HΔ is zero at that base.
These formulas follow by differentiating the boundary equality and
the homogeneous PDE and retain the complete moving exterior solver.

In the fixed smaller analytic spaces constructed in §2, Taylor's
formula for W and the actual field error give
hat T_j=tq_B+O(e_j+t²), hat Q_j=q_B+O(e_j+t).
Let v^-=E_B^-q_B. The difference E_t^-T_j−t v^- on G_(B_t) is the
complete incoming solution with boundary datum O(e_j+t²), because
v^-|Σ_t=q_B+O(t). Apply the proved analytic lift to that difference:
hat(Λ_t^-T_j)=tΛ_B^-q_B+O(e_j+t²).
The identical comparison with v^+=E_B^+q_B gives its outgoing
far-field estimate. Consequently, with fixed outer constants,
||hat Δ_j−tβ_B||_Aρ≤C_*(e_j+t²),
|∫_(Σ_t)Δ_j+t p_q|≤C_*(e_j+t²),
||hat Δ_j||_Aρ≤C_Δ(e_j+t), Π_j≤C_Π(e_j+t)².               (3.2)
Here Aρ is the maximum compatible holomorphic chart sup norm on
fixed conjugation-invariant radius ρ. Real conjugation in a product
means f#(z)=conjugate(f(conjugate(z))), so Δ_j is analytic there.
The area term uses the actual J_t=1+O(t).

Set c_*=min{1,p_q/(4C_*)} and further restrict t_0 by
t_0≤min{t_pre,b/4,1,p_q/(4C_*)}. Under the eligibility test in S,
e_j≤c_*t for all sufficiently small h and for *. Therefore
∫_(Σ_t)Δ_j≤−p_qt/2,
∫_(Σ_t)Δ_j²≥p_q²t²/(8 area(Σ)).                           (3.3)
The last estimate uses Cauchy–Schwarz and area(Σ_t)≤2area(Σ).
This verifies the actual scalar denominator, including the limiting
one. The original bias is bounded by the test, never discarded.

The scalar in S has the exact physical area and satisfies
∫σ_jΔ_j=Π_j and
||hat σ_j||_Aρ≤[8area(Σ)C_ΠC_Δ/p_q²](e_j+t)³/t²≤C_σt.     (3.4)
The denominator is a real scalar, so this division creates no spatial
complex pole. Cauchy estimates give its C¹ bound. Reduce t_0 once
more, before choosing t, so C_σt_0 lies within a fixed normal-graph
C¹ safety ball and within δ/8 in sup norm. The second actual scalar
graph over Σ_t is then legal and separated from every D_h. No zero
trace on that graph is claimed, and it is not the observation surface
used for the trace selection below.

The genuine target identity follows from exterior uniqueness:
U_(B_t)−U_j=E_t^+(-T_j), since the incident planes cancel.
For its continuation retain all three terms:
Z_j=(U_(B_t)−W)−(U_j−W)−E_t^+(Q_jσ_j),
U_(B_t)−W=E_t^+[-W|Σ_t].                                 (3.5)
The first datum has analytic size O(t), the second field has the
supplied entire-collar bound e_j, and the third lift has size at most
C(e_j+t)³/t² by (3.4). Section 2 constructs their actual homogeneous
continuations to C_(2b) and its complex τ_B-tube. They agree with
the same exterior fields, and their sum is therefore the continuation
of (S2), with bound C[t+e_j+(e_j+t)³/t²]. This includes the complete
complex FF4 bound. In particular no nonoutgoing −U_j replaces the
target and no freely chosen compatible datum is inserted.

The same positive denominator and the fixed bounded analytic solvers
give convergence. By (1.1), U_h→U_* in Y; Cauchy estimates give
convergence of T_h,Q_h in the fixed input analytic norms. Then
Δ_h→Δ_*, Π_h→Π_*, σ_h→σ_* in smaller fixed analytic norms. The
difference of outgoing data tends to zero, and the proved linear
continuation bound gives Z_h→Z_* throughout the fixed smaller real
and complex collars, in all fixed derivative norms there and in the
full complex FF4 norm. These statements concern the actual targets.

## 4. Complete domains and a fixed full observation operator

This section fixes the output once. It does not repair N46 by silently
renaming its old Y. Use the signed minor-radius function
u(x)=sqrt((sqrt(x1²+x2²)−R0)²+x3²)−R1 in the fixed tubular region.
It is 1-Lipschitz there (and wherever this formula is defined) and
u(y+vN(y))=v. The parallel tori are its level sets.

Set a=b/32, S={u=t−3a}, and use the complete Α and Κ_work in S.
For x∈Α one has t−5a/2<u(x)<t+a. Since t≤b/4 and a<b/16,
|u(x)|≤t+5a/2<13b/32<b/2. The closed layer S≤u≤t has
|u|≤t+3a<7b/16<b/2. Thus both lie strictly inside C_(b/2).
The housing boundary has u=−δ. Since 3a<δ/2, every D_h⊂C lies
inside B_S with gap at least δ+t−3a>δ/2. The shell B_S\closure(C)
is the connected toroidal layer between minor radii R1−δ and
R1+t−3a; in particular the continuation argument below has a
connected real domain. B_S is a fixed legal solid torus.

For x∈Κ_work, u(x)∈[t−a/2,t+a/2]. For y∈S the 1-Lipschitz
property gives |x−y|≥5a/2=:d_0. The inner edge of Α is distance
at least a/2 from S. The target continuation on C_(2b), together
with its original exterior, covers the entire G_(B_S): points of
G_(B_S) not already in G_(B_t) lie in the complete normal layer
t−3a<u≤t. Its continuation also passes through S with a positive
real margin; for example |u−(t−3a)|<b/4 remains in C_b. These are
global layer inclusions, not a collection of unrelated germs.

Let τ=τ_work in S and O_j={dist(z,Κ_work)<jτ}. Then O_4 lies in
the complex τ_B-tube of C_b and in O_η, with positive margins.
Indeed Κ_work⊂C_(b/2)⊂K and 4τ≤min{a,η,τ_B}/16. If z∈O_4
and y∈S, then
Re((z−y)·(z−y))
 =|Re z−y|²−|Im z|²
 ≥(d_0−4τ)²−(4τ)²=d_0²−8d_0τ>d_0²/2.                  (4.1)
Thus one fixed positive-real square-root branch of Φ_k(z−y) is
holomorphic on this whole observation/source product, including all
source derivatives. This explicitly pays the complex separation.

Let Λ_S^+ and E_S^+ be the COMPLETE fixed exterior operators of B_S.
Their bounded Sobolev inverse follows by the accepted fixed-domain
construction used in §2; there is no interior spectral assumption.
With physical area, its holomorphic Poisson kernel on O_4 is
P_y^S(z)=∂_(N_S,y)Φ_k(z−y)
                     −Λ_S^+[Φ_k(z−·)|S](y).              (4.2)
This is Green reciprocity for the full fixed solver. The positive
margin (4.1), finite fixed boundary estimates and continuity of the
linear DtN imply boundedness in every fixed sufficiently high source
Sobolev norm, and holomorphy in z. In particular it is an H^(-1/2)(S)
kernel dual to the H^(1/2) trace. Let F_P^S(ζ,y) be its complete FF4
kernel, constructed by the full sphere representation in §2. Define
C_obs=Σ_(|α|≤m_obs) sup_(z∈O_work)
                         ||∂_z^αP_.^S(z)||_H^(-1/2)(S)
            +sup_(ζ∈Q_(v_*))||F_P^S(ζ,·)||_H^(-1/2)(S).   (4.3)
All terms are finite by (4.1), the fixed inverse, and the compact
complex quadric. One may enlarge C_obs to be at least one. The
complete operator, with no trace-only or angular truncation, obeys
||E_S^+z||_work≤C_obs||z||_H^(1/2)(S).                    (4.4)

Any actual homogeneous outgoing field on G_(B_S) is E_S^+ of its
trace, by exterior uniqueness. Its representation (4.2) agrees with
the actual field on the entire real output collar; analytic identity
then gives its same holomorphic continuation on O_work. This proves
that (4.4) controls the whole inward side of the OUTPUT collar. It
uses a genuinely deeper input trace, not an inward estimate from Σ_t.

Section 3 now implies Z_h→Z_* in the working norm and in H¹(Α),
as well as every fixed smooth norm on S. On unbounded G_(B_S) the
corresponding claim is H¹_loc convergence and the displayed FF4
convergence, not a false global H¹ norm for a radiating field.

## 5. The complete endpoint adjoint on the deeper surface

For a function smooth near all endpoints write
R v=Σ_p r_p v(y_p)∈C³. For α∈C³ write
D α=Σ_p(r_p^Tα)δ_(y_p), a physical boundary distribution on Γ.
The complete point-trace kernels have Tr H^±α=Dα.
Let M^-=A+ikG. Accepted0344, proof (5.4), gives the full smooth
imaginary conormal kernel; its normalization here is
Im ∂_(ν_x)P_y^+(x)=k∫_(S²)conjugate(P_x^infty)P_y^infty.
It is smooth even at x=y, real and symmetric. The common delta-trace
singularities of H^+ and H^- cancel; their difference is smooth up
to Γ, with zero distributional trace and
R∂ν(H^+−H^-)=2ikG.                                      (5.1)
The original coefficient-one reciprocity in accepted be009 (2.2)
gives R∂νV=b. Consequently
R∂ν[V+(H^+−H^-)c]=b+2ikGc=M^-c.                         (5.2)
No singular conormal is evaluated against an endpoint distribution
before this cancellation. This is exactly where the full Gram and
original load are essential.

D is injective. If Dα=0 then H^+α=P_C^+(Dα)=0, so
α*Gα=0 and α=0. Thus every coefficient condition is visible at the
complete list of endpoints, including the third column.

Let λ∈H^(-1/2)(S;C) represent an arbitrary continuous real functional
on H^(1/2)(S;C) via Re∫z conjugate(λ). Define the incoming surface
source solution v_0 on G_C by
(Δ+k²)v_0=−λδ_S, v_0|Γ=0.
It is the incoming free single layer on S minus its full incoming
Dirichlet correction on Γ. Its jumps are [v_0]=0 and
[∂_(N_S)v_0]_(out−in)=−λ. It is locally H¹, smooth near all of Γ,
and its conormal there is a_0. Define
β_j=∫_S H_j^-λ, α=(M^-)^-1 β,
v_λ=v_0+H^-α, a_λ=∂νv_λ|P.                              (5.3)
The pairings are legitimate because S is separated from every mouth.
Incoming Green reciprocity gives β=R a_0, with the same sign as the
physical-area Poisson representation.

For supported complex data a, symmetry of M and the exact kernel
representation yield the full transpose identity
Re∫_S(E_*a)conjugate(λ)=Re∫_P a conjugate(a_λ).
Indeed the housing term pairs with a_0, and the feedback term is
(∫K^+a)^T M^-1 conjugate(β), exactly the conjugate feedback in (5.3).
For the two real controls this becomes
Re∫_S(E_*a_*(f,r))conjugate(λ)
 =−∫_P f Re(q conjugate(a_λ))
                         +(1/4)∫_P r Im(a_λ/q).         (5.4)
All surface measures are actual physical area.

If λ annihilates the joint range, arbitrary real f give
Re(a_λ/q)=0. Tests r of mean zero give Im(a_λ/q)=c_λ for a single
real constant. To see the latter, take a fixed real ψ∈C∞_c(P) of
integral one and test r=φ−(∫φ)ψ for every real φ. Therefore
a_λ=ic_λq on P. Both v_λ and ic_λU_* have zero boundary trace
on P. Their difference has zero Cauchy data there. Zero extension
through a smaller source-free wall patch has no distributional
jump, and interior Helmholtz continuation forces this difference
to vanish throughout the connected B_S\closure(C). The argument
does not cross any endpoint or delete any part of the hidden fluid.

Thus v_λ=ic_λU_* in that shell and Dα=ic_λDc at Γ; injectivity
gives α=ic_λc. Its trace at S is ic_λU_*|S. Its outside field is
ic_λE_S^-(U_*|S) by incoming uniqueness. The derivative jump gives
λ=c_λ λ_S, λ_S=i(Q_S−Λ_S^-T_S),
where T_S=U_*|S and Q_S=∂_(N_S)U_*.

Conversely define v=iU_* in the shell and v=iE_S^-T_S outside S.
It is continuous at S with derivative jump −λ_S. Subtract iH^-c.
Near the WHOLE housing the result is i[V+(H^+−H^-)c], with zero
trace and smooth conormal, including at every endpoint. Outside S
it is incoming. It is therefore exactly v_0 for λ_S. Equation (5.2)
then gives β=R a_0=iM^-c, so its feedback in (5.3) is α=ic.
It follows that a_(λ_S)=iq on P. Formula (5.4) vanishes since
∫r=0. This verifies membership in the actual adjoint class, not just
a formal local Cauchy condition.

If λ_S=0, U_* has the same Cauchy data on S as its incoming exterior
Dirichlet lift. They would agree throughout G_(B_S). The incoming
field is O(1/|x|), whereas U_*=p+O(1/|x|); |p|=1 contradicts
this along an unbounded ray. Hence λ_S≠0, proving (S4) exactly.

## 6. Transport the actual compatibility, including the unit plane

For each positive h, integrate the imaginary part of the real
Helmholtz energy of U_h over the ENTIRE B_t\closure(D_h). Every
component of the actual inner material boundary has zero trace;
all cavity, route and mouth fluid remains in this integration.
The result is
Im∫_(Σ_t)conjugate(T_h)Q_h=0.
Strong trace convergence gives the same equality for T_*,Q_*.
No energy integration through singular limiting endpoints is used.

Put λ_(j,t)=i(Q_j−Λ_t^-T_j) and
ell_(j,t)(z)=Re∫_(Σ_t)z conjugate(λ_(j,t)).
The preceding zero energy flux, full outgoing radiation and bilinear
transpose reciprocity give, with the FF4 coefficient exactly as in S,
ell_(j,t)(T_j)=−Π_j,
ell_(j,t)(Q_jσ)=∫_(Σ_t)σΔ_j for real σ.                  (6.1)
For example conjugate(λ_(j,t))=−i conjugate(Q_j)
+iΛ_t^+conjugate(T_j), which directly fixes both signs.
The original unit-plane work is not zero or discarded:
Q_j=j_(p,t)+Λ_t^+T_j,
j_(p,t)=∂_(N_t)p−Λ_t^+(p|Σ_t)=∂_(N_t)U_(B_t),
Im∫_(Σ_t)conjugate(T_j)j_(p,t)=−Π_j.                     (6.2)
The canonical physical σ_j obeys ∫σ_jΔ_j=Π_j, so for the ACTUAL
z_(j,t)=−T_j−Q_jσ_j, (6.1) says ell_(j,t)(z_(j,t))=0.

We now move the observation surface, not this scalar. For a complete
enclosing surface L with material normal N_L in the continuation
region write T_(j,L)=U_j|L, Q_(j,L)=∂_(N_L)U_j and
λ_(j,L)=i(Q_(j,L)−Λ_L^-T_(j,L)). For an outgoing homogeneous Z
on G_L, transpose reciprocity gives exactly
ell_(j,L)(Z|L)
 =−Im ∫_L[(∂_(N_L)Z)conjugate(U_j)
                                  −Z∂_(N_L)conjugate(U_j)]dS.
                                                               (6.3)
Indeed Z=E_L^+(Z|L), so the term with Λ_L^+conjugate(T_(j,L))
can be transferred to its true normal derivative. This equality
requires the complete exterior operator; it is not a local DtN model.

Take Z=Z_j from (S2), with its proved continuation from §3. Apply
Green's identity to Z_j and conjugate(U_j) over the WHOLE annulus
B_t\closure(B_S). With the outer normal N_t and inner normal −N_S,
the exact difference of the boundary integrals in (6.3) is
∫_(annulus)[(ΔZ_j)conjugate(U_j)−Z_jΔconjugate(U_j)]dx=0.
Both fields are homogeneous there, including across Σ_t by their
actual continuation. There is no surface-source jump at Σ_t, no
endpoint in the annulus, and no artificial zero extension. Therefore
ell_(j,S)(Z_j|S)=ell_(j,t)(Z_j|Σ_t)=0.                    (6.4)

To make the incident terms in this transport explicit, insert
U_j=p+s_j in both boundary integrals. The plane contribution is
∫_L[(∂NZ_j)bar p−Z_j∂Nbar p]; the scattered contribution is
∫_L[(∂NZ_j)bar s_j−Z_j∂Nbar s_j]. Both are retained with their
inner and outer signs. Each has equal values at S and Σ_t because
p,s_j,Z_j solve the homogeneous equation in this annulus. No plane
term is declared outgoing or zero. At S one equally has
Q_(j,S)=j_(p,S)+Λ_S^+T_(j,S), where
j_(p,S)=∂_(N_S)p−Λ_S^+(p|S).
This is its own full original-source term, not j_(p,t) transported
as a scalar. Endpoint/source compatibility has already been paid in
(5.1)–(5.3), and finite-h source cancellation in (1.1)–(1.3).

For j=* the λ in (6.4) is exactly the nonzero λ_S classified in
§5. Thus (6.4) proves (S5) for the actual limiting target with the
ORIGINAL physical Σ_t scalar, including the frozen design bias.

## 7. Select one fixed pair and transfer it to all small h

Let H_S=H^(1/2)(S;C) with its real Hilbert structure and let K_* be
the real linear trace map from smooth f,r supported in P with ∫r=0.
Hahn–Banach separation says its range closure is the annihilator of
its continuous real annihilator. By §§5–6 it is the single hyperplane
ell_(*,S)=0, and the ACTUAL z_S=Z_*|S belongs to it.

Assume d_*=||Z_*||_work>0. Choose one smooth supported real pair f,r
of exact zero phase mean such that
||K_*(f,r)−z_S||_H_S<κd_*/(8C_obs).                       (7.1)
This is an absolute tolerance chosen using the complete working norm,
not a relative trace estimate with an unproved norm equivalence.
Density provides the finite pair. For each fixed integer s≥2 define
B_(design,t,κ,m_obs,v_*,s)=||f||_C^s+||r||_C^s<∞.
This finite number can be very large and has no claim of an effective
bound over changing designs. All of its inputs are now fixed before h.

By the complete observation operator (4.4), (7.1) gives limiting
working error <κd_*/8. The restriction estimate in §9 and (1.5)
show that the response of this SAME pair converges in working norm.
Section 3 gives convergence of the actual targets in that norm.
Choose h_* so each of those two differences is <κd_*/8 and
||Z_h−Z_*||_work<d_*/2. Then for 0<h<h_* the full error is
<3κd_*/8 and ||Z_h||_work>d_*/2. Its relative error is <3κ/4<κ.
The limiting relative error is already <κ/8. This proves the stated
fixed-relative approximation with one h-independent finite budget.

The proof selected controls in the LIMITING operator after deriving
its complete adjoint. It did not infer uniform selection by taking a
limit of separate fixed-h dense-range assertions. Its phase density
has exact physical mean zero for every h: ∂D_h=Γ on its fixed
support, so dS_h=dS. In an alternative moving coordinate chart a
reference density would have to be transported by its actual area
ratio; here that ratio is exactly one. The nonzero q margin permits
each displayed division, and the factor 1/4 remains unchanged.

## 8. The zero limiting target and what this theorem does not supply

If d_*=0, the actual Z_* is zero on the real output collar, hence
throughout connected G_(B_S) by analytic continuation. Its trace
on S is zero. Zero profiles then give absolute error
||Z_h||_work→0 by §3. For a nonzero finite-h Z_h the relative error
of those profiles is exactly one, so no smaller relative bound is
claimed. Neither eventual vanishing nor an exact finite-h pair
follows. The theorem does not assert that either branch occurs for
every eligible finite design without evaluating its actual target.

The profiles describe normalized linear response fields. Their mean
condition and i/4 normalization agree with accepted N37, fact
91c17995419db195, but that fact's physical realization remains a
fixed-body, fixed-profile sequence. This proof supplies no prescribed
physical amplitude, uniform carrier budget, nonlinear shape remainder,
simultaneous retuning identity, or convergence of a nonlinear iteration.

## 9. Original Y and candidate R35 observation bounds

This is a genuine one-way norm comparison for CONSISTENT homogeneous
outgoing fields whose full continuation is represented in the old Y.
It is not a bound for arbitrary unrelated pairs in the product space.

We have O_4⊂O_η and τ≤η/64. At each z∈O_work an ambient polydisk
of coordinate radius η/(8sqrt(3)) remains in O_η: its distance from
the real K is at most τ+η/8<η. Thus Cauchy's formula gives
Σ_(|α|≤m_obs) sup_(O_work)|∂^αv|
 ≤C_der||v||_Y,
C_der=Σ_(|α|≤m_obs) α!(8sqrt(3)/η)^|α|.                  (9.1)
Every real point of Σ has the same positive complex margin, so the
fixed charts and their areas give a finite explicit trace constant
C_tr with ||v|Σ||_H^(1/2)≤C_tr||v||_Y. For instance one can use
the bounded H¹ surface norm and the chartwise order-0/order-1 Cauchy
bounds; C_tr is the resulting fixed chart norm-conversion constant.

On G_B this v is the full outgoing E_B^+(v|Σ). The fixed inverse and
the complete sphere formula in §2 give the finite operator constant
C_F(B,v_*)=||f↦F_(E_B^+f)|Q_(v_*)||_(H^(1/2)(Σ)→C(Q_(v_*))).
It can equivalently be bounded by the physical-area norm of the
full far-field Poisson kernel constructed in §4 with B in place of
B_S. Hence
||v||_work≤C_res||v||_Y,
C_res=C_der+C_F(B,v_*)C_tr.                              (9.2)
The old norm contains only real directions. The extra complex-angle
bound in (9.2) is paid by this complete exterior representation,
not by analytically continuing arbitrary C(S²) data.

This proves the norm conversion used in §7. It also shows precisely
how an estimate in the SAME original Y of candidate R35 would imply
the corresponding working estimate for its fields, its actual
derivatives and its remainder: multiply its Y bound by C_res.
No part of R35's unverified nonlinear theorem is used to prove this
norm conversion or the present selection. In particular its retuned
derivative is not the unretuned E_* response. Whether its complete
physical map realizes the joint controls selected here remains an
independent obligation. We do not import another worker's response
calculus to identify those maps.

## 10. Integrated outcome and exact scope

Sections 1–9 give one complete author proof of the strong WORKING
domain conclusion, from the accepted seed data and the explicitly
read local analytic boundary theorem. R2B33's actual target, all
original-unit-plane work, the complete source endpoint algebra, the
deeper trace duality and the real/complex observation margins are
included internally. No new analytic assumption on an inner body
or its h-degenerate physical inverse was introduced.

The working observation lies strictly inside the supplied target
continuation. It is intentionally smaller than the old Y and was
declared before h and before approximation. N46's first missing
original-Y continuation remains missing; its bounded failure is not
retroactively successful. Nothing here controls a next target on a
larger input region, compares control cost with a changing-design
residual, or closes an original CB pair. Any downstream use of this
new theorem needs its own authorized whole-object verification;
AUTHOR_UNVERIFIED is its only current mathematical status.
