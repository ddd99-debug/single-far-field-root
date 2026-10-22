# Annular phase-vortex control by one actual compensated wall

Worker stage11n, round N37. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED; no native gate is assigned or invoked.
The statement below is one complete candidate, not an accepted fact.

Fix arbitrary k>0 and d in S² before choosing geometry, and keep
p(x)=exp(ik d·x) with coefficient exactly one. A legal CB material D is a
nonempty bounded path-connected open subset of R³ whose entire boundary
Γ is compact, connected, C∞, embedded and one-sided, and whose own
exterior G=R³\closure(D) is connected. Its actual sound-soft total field
U_D=p+s_D has zero trace on all Γ, solves (Δ+k²)U_D=0 throughout G, and
has outgoing s_D. Write q=∂νU_D, with ν directed from material into G,
and H=div_Γν. All surface metrics, gradients, tensors and integrals below
are for the actual induced metric and area dS on Γ.

Let E_D denote the complete outgoing exterior Dirichlet solution map,
Λ_D its material-normal derivative, and T_D its FF4 map:
E_D[z](Rω)=exp(ikR)T_D[z](ω)/(4πR)+O(R^(-2)). These operators are on the
entire actual wall and own exterior. No angular or wall-mode truncation
is used. Let x* be an actual transverse zero of q: q(x*)=0 and the real
differential of (Re q,Im q):Γ→R² has rank two at x*. Such a fixed actual
body and zero exist for every preassigned k,d by accepted
fact_id 710f3a7e2925744b, part B/E. No free density is substituted for q.

Choose a small wall disk on which z=q=u+iv is a smooth coordinate,
mapping onto a Euclidean disk |z|<R*. Set R=|z| and θ=arg z on the
punctured disk, with θ interpreted periodically. Fix numbers
0<a<a0<a1<b1<b0<b<R*. Define the open annulus A={a<R<b}, the open
intermediate annulus A0={a0<R<b0}, and the closed annulus
A1={a1≤R≤b1}. Their preimages in Γ are intended throughout. In
particular q and J=Im(conj(q)∇_Γq) are nonzero on closure(A).

Define the real Fréchet space

    R_A={r∈C∞(Γ;R): supp r⊂A1, ∫Γ r dS=0},

with the C^m seminorms given by suprema of covariant derivatives through
order m. The integral condition is part of the allowed class. Tensor
positivity below means nonnegative self-adjointness for the induced
metric. For vectors v,w, (v⊗w)ξ=v(w·ξ).

Fix also any legal CB observer B with closure(D) compactly contained in
B and connected shell B\closure(D). It is held fixed. Choose a compact
real collar K of the entire ∂B in G, an outward offset Γ' of Γ lying
strictly inside B, and η>0 small enough that
dist(K,Γ')>2η and K_η^C={x+iy:x∈K, |y|≤η} has a complex neighborhood disjoint from the
source singularities on Γ'. Choose σ>0 and put
Q_σ={ζ∈C³:ζ·ζ=1, |Im ζ|≤σ}, using the bilinear dot product in this
constraint. For an outgoing field with its holomorphic extensions set

    ||v||_X=sup_(Q_σ)|F_v|+sup_(K_η^C)|v|,

where F_v is its FF4 far field. Shrink the real collar slightly when
taking Cauchy derivative estimates. This X controls every fixed C^m
seminorm of both the whole ∂B value and the same-normal derivative.

The candidate conclusion is as follows.

1. There is K0∈C∞_c(A;Sym² TΓ), positive semidefinite everywhere and
positive definite on A0, such that div_Γ(K0J)=0. Its associated
circulation w0=K0J is divergence-free and w0·J>0 on A0. There is a
continuous real-linear map r↦L_r from R_A into smooth symmetric tensors
supported in A1 such that

    div_Γ(L_rJ)=r,    ||L_r||_C^m≤C_m||r||_C^m.

Consequently K0±L_r are positive semidefinite for all ||r||_C0<δ,
where δ>0 is fixed. The cone {div_Γ(KJ):K≥0, K∈C∞_c(A;Sym² TΓ)} thus
contains this real neighborhood of zero in R_A. In fact every r∈R_A
and its negative lie in the cone after replacing K0 by λ(r)K0 with a
sufficiently large finite positive λ(r). There is no additional moment
or angular-period condition on this fixed annular class.

2. One finite list of real smooth local phases φ_1,…,φ_M can be chosen
from the fixed base data. They have nonzero gradients on the supports
used below, and all mixed gradients ∇(φ_i±φ_j), i≠j, are bounded away
from zero wherever the corresponding supports overlap. For every fixed
r∈R_A there are real smooth compactly supported amplitudes a_j^± in A
such that

    K_r^±=λ(r)K0±L_r
          =Σ_(j=1)^M (a_j^±)² |∇φ_j|^(-1)(I-e_j⊗e_j),
    e_j=∇φ_j/|∇φ_j|,       div_Γ(K_r^±J)=±r.

For the small C0 ball one may take λ(r)=1. This is a finite number of
carriers with smooth functional envelopes, not a finite-dimensional
response space. Constants in higher derivative estimates may depend on
the corresponding derivatives of the fixed r.

3. For each sign form the SINGLE real profile and its COMPLETE real
compensator

    h_N^±=Σ_j a_j^± cos(Nφ_j),
    g_N^±=H(h_N^±)²+2h_N^± Re[Λ_D(qh_N^±)/q],
    W_N^±=-E_D[qh_N^±].

All supported quotients are extended by zero; no division occurs at x*
or at any other zero of q. For all sufficiently large integers N set

    m_N=max(||W_N^+||_X,||W_N^-||_X)>0,
    t_N=sqrt(Nm_N),    ε_N=m_N=t_N²/N,
    ρ_N^±=t_Nh_N^±+(t_N²/2)g_N^±.

There are actual lawful materials D_N^± whose complete boundaries are
the normal graphs ρ_N^± of the SINGLE original wall Γ, preserving all
three connectedness conditions and its topology. They use precisely p
with coefficient one. The graph is identically zero off A, including a
whole neighborhood of x*. The fixed B remains separated and unchanged.
For every fixed m, ||ρ_N^±||_C^m→0, and

    (U_(D_N^±)-U_D)/ε_N → ±(i/4)E_D[r/conj(q)]    in X.             (S1)

Both signs are realized separately relative to U_D, not by subtracting
two physical responses to define a direction. For r≠0 the displayed
outgoing limit and its complete observer value/Cauchy pair are nonzero.
The actual perturbed conormal retains a nearby transverse zero; its
location need not equal x*. The original zero point and its neighboring
wall geometry are fixed, not an artificially prescribed conormal value.

For the fixed r the quantitative bounds furnished by the construction
are

    m_N=O_L(N^(-L)) for every fixed L,
    ||ρ_N^±||_C^m≤C_(m,r)[t_NN^m+t_N²N^(m+3)],
    ||(U_(D_N^±)-U_D)/ε_N ∓(i/4)E_D[r/conj(q)]||_X
          ≤C_r/N+t_N+C_r t_NN^6.                                  (S2)

The constants are fixed for this body, observer, annuli, finite phase
list and r; no lower decay rate or monotonicity of m_N is claimed.
Moreover ||ρ_N^±||_L²(Γ)/ε_N≥c_rN/t_N for all sufficiently large N,
so this normalized geometric cost diverges.

This is a two-sided functional class of actual normalized increments
at one fixed body and fixed observation wall. It does not put an actual
two-wall mismatch in that class, supply a bounded physical shape
inverse, allow a same-scale moving observer without its additional
transport term, or provide cumulative costs for an iteration. It gives
no second entire zero wall, equal-FF4 pair, or general CB uniqueness
claim. The native status is AUTHOR_UNVERIFIED pending any separately
authorized whole-object verification.


