# Actual shell source moments and a finite certified inner-price test

execution_backend: PHAROS. Worker closurephase, bounded round R4.
Status: AUTHOR_RESEARCH_UNVERIFIED. One whole statement/proof/diagnosis.
No fact_submit is authorized. The actual useful price inequality below
has NOT been evaluated or proved for the frozen instance.

## Physical objects, norms, and fixed source

Fix the original k>0 and d in S² before geometry and retain only the
coefficient-one plane p(x)=exp(ik d.x). A legal CB material is nonempty,
bounded and path connected, with compact connected embedded one-sided
C∞ complete boundary and connected own exterior. For each such E,
U_E=p+s_E is the zero-Dirichlet Helmholtz field on its ENTIRE own
exterior G_E, and s_E is outgoing. Material normals point into fluid.
An outgoing v has FF4 amplitude F_v defined by
v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^-2).

Freeze precisely the actual first output of fact_id ac6edaca56e3ddfa.
Write D=D*, B=B^+, Γ=∂D, Σ=∂B, Ω=B\closure(D), U=U_D,
q_D=∂ν_D U_D, q=∂N U_B. Its finite n, positive h*, all channels,
six original roots, three source coefficients, original load and
complete Gram are unchanged. Ω is actual fluid for D, not for B.
All identities include the whole shell and all its fluid branches.

E_D and E_B denote the complete outgoing Dirichlet solvers. Put
Λ=∂N E_B, T=Tr_Σ E_D, O_E=Obs E_E. The master observations are

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C),
 R=Obs(U_B-U_D), e=||R||_X>0.

These are exactly the native annular/full-FF4 norms, including every
Cartesian derivative through order two and all covariant sphere
derivatives through order two. They are not replaced by a wall norm.
Define on Σ

 z=-U|Σ, c=∂N U=q-Λz, J=Im(z conjugate(c)),
 K=Im(z grad_Σ conjugate(z)), C_a=T(q_D a).

For independent REAL smooth normal velocities a on Γ and b on Σ,
the current-density derivative and actual observed derivative are

 A_c(a,b)=I_c a+div_Σ(bK),
 I_c a=Im(C_a conjugate(c)+conjugate(z)Λ C_a),
 L(a,b)=O_D(q_Da)-O_B(qb)
       =O_B(C_a-bc)-O_B(bΛz).                              (1)

The current is pulled back INCLUDING physical area. No zero of q_D,
q, z or c is divided out.

Fix any even integer r≥4 and put m=r+10 and p_geo=r+8. On a closed
wall S let B_{S,t}=(1-Δ_S)^(t/2), defined by its real orthonormal
Laplace eigenbasis, and ||v||_{H^t(S)}=||B_{S,t}v||_L²(S).
The phase target space is Z=H^r(Σ;R). The ordinary control budgets
are H^m(Γ;R) and H^m(Σ;R). These are independently declared phase
and profile norms; the master X stays unchanged. The dual of Z uses
the physical-area distributional pairing. All fixed C^j norms are
also charged below. Choose M>0 and M_B≥0 before seeking a control,
and set P=M e, Q=M_B e.

The complete source reconstruction in P4 gives FORWARD constants
D_j and C_K, finite at this fixed design, such that

 ||J||_{H^j(Σ)}≤D_j e,
 ||div_Σ(bK)||_Z≤C_K e²||b||_{H^m(Σ)}.                    (2)

They are constructed from native source moduli, separated full
Poisson kernels and complete inverses, not from unknown target/e
or inverse-price ratios. Their dependence on n,h*,δ is retained.

## Nonconstant physical shell identity

Let G_D(x,y) be the complete outgoing Dirichlet Green kernel on G_D,
normalized by (Δ_x+k²)G_D=-δ_y. For a real smooth ψ on Σ choose a
real smooth extension Ψ to Ω with Ψ|Σ=ψ, ∂NΨ|Σ=0, and Ψ=0 near Γ.
It can be supported in a fixed thin inner collar of Σ inside Ω.
Define the ACTUAL volume source and outgoing field

 f_ψ=[Δ,Ψ]conjugate(U)
     =(ΔΨ)conjugate(U)+2 grad Ψ.grad conjugate(U) on Ω,
 V_ψ(x)=∫_Ω G_D(x,y)f_ψ(y)dy.                            (3)

The zero extension of f_ψ outside Ω is used. It is an L² compact
source and is separated from Γ; no inward continuation of U_B is
used. Then the complete real inner transpose has the two equivalent
forms

 g_D[ψ]=Im{q_D T^t[ψ conjugate(c)+Λ(ψ conjugate(z))]}
       =Im(q_D ∂ν_D V_ψ),
 g_B[ψ]=-K.grad_Σψ,                                      (4)

where t is the BILINEAR physical-area transpose. More strongly,

 F_{V_ψ}(-d)=-2i ∫_Σ ψ J dS.                            (5)

Thus the actual source moment and the inner adjoint row come from
the SAME complete outgoing volume field. In particular its amplitude
in (5) is purely imaginary. This is not a new illumination.
It is a mathematical Green-kernel identity at the original d.

If an extension with Ψ|Γ=μ is used instead, the shell representation
has the extra conormal μ conjugate(q_D); its product with q_D is real
and cancels from (4). Changing the extension changes neither (4)
nor (5). The constant test has g_D[1]=g_B[1]=0 and ∫J=0.
For nonconstant tests the volume commutator remains. No implication
from g_D[ψ]=0 to F_{V_ψ}(-d)=0 has been proved.

For completeness, a bounded real master-X functional has the form
λ_X(w)=Re〈Z_X,w〉_X. Define a_E(y)=〈Obs P_{E,y},Z_X〉_X,
where P_{E,y} is the Poisson column per physical area. Its forced
transfer is a_D=T* a_B, with Hermitian transpose *. The full joint
transpose is

 (A_c,L)*(ψ,λ_X)=
 (g_D[ψ]+Re(q_D conjugate(a_D)),
  -K.gradψ-Re(q conjugate(a_B))).                        (6)

A general boundary test is not granted a master-X lift. The tests
below use the legitimate joint functional (ψ,0).

## A finite real test with controlled source and operator tails

Let φ_j on Γ and χ_i on Σ be real L²-orthonormal Laplace
eigenfunctions, with nonnegative eigenvalues ν_j and μ_i. Put

 f=B_{Σ,r}J,
 A=B_{Σ,r} I_c B_{Γ,m}^{-1}:L²(Γ;R)→L²(Σ;R).

This A has a smooth REAL kernel. Choose finite eigenvalue cutoffs
L_D,L_B≥0; retain every ν_j≤L_D and every μ_i≤L_B. Let Q_D,P_B
be those orthogonal projections, A_N=P_B A Q_D and f_N=P_B f.
In the retained bases their entries are exactly

 (f_N)_i=-1/2 Im F_{V_{B_{Σ,r}χ_i}}(-d),
 (A_N)_{ij}=∫_Γ (B_{Γ,m}^{-1}φ_j)
                    Im(q_D ∂ν_D V_{B_{Σ,r}χ_i}) dS.       (7)

In particular the right-hand side is the actual physical J, with
the full source, rather than an arbitrary assumed range element.

The proof supplies explicit FORWARD tail bounds

 ||f-f_N||_2≤τ_N,
 ||A-A_N||_{2→2}≤δ_N.                                   (8)

For any even integer t≥2 these may be chosen as

 τ_N=(1+L_B)^(-t/2) D_{r+t} e,
 δ_N=(1+L_B)^(-t/2)H_{B,t}+(1+L_D)^(-t/2)H_{D,t},        (9)

where H_{B,t},H_{D,t} are the L² norms of B_{Σ,t} and B_{Γ,t}
applied in the respective variables to the full smooth kernel of A.
P4–P5 give their complete inverse/kernel bounds. No spectral cutoff
is made in a physical scattering solver or in the master far field.

Solve the FINITE real least-squares problem

 v_N=minimal-norm minimizer of ||f_N+A_N v||_2,
                  v∈range Q_D, ||v||_2≤P.

Set a_N=B_{Γ,m}^{-1}v_N, p_N=||v_N||_2,
r_N=f_N+A_Nv_N and ρ_N=||r_N||_2. The scalar λ_N≥0 is
determined by

 A_N^t r_N=-λ_N v_N, λ_N(P-p_N)=0.                       (10)

The construction is unconditional and finite, including singular
matrices. It assumes neither exact nor dense range for I_c.
The actual real smooth profile satisfies

 ||a_N||_{H^m}=p_N≤P,
 ||a_N||_{C^j}≤E_{Γ,j}(1+L_D)^max((j+2-m)/2,0) p_N,
 ||J+I_c a_N||_Z≤ρ_N+τ_N+δ_N P.                         (11)

If ρ_N>0, define the real smooth test
ψ_N=B_{Σ,r}r_N/ρ_N. It has ||ψ_N||_{Z'}=1 and the exact
POSITIVE actual-source numerator

 ∫ψ_N J=ρ_N+λ_N p_N²/ρ_N>0.                             (12)

Its COMPLETE two-wall adjoint obeys

 ||g_D[ψ_N]||_{H^{-m}(Γ)}≤λ_N p_N/ρ_N+δ_N,
 ||g_B[ψ_N]||_{H^{-m}(Σ)}≤C_K e².                        (13)

Consequently, for every pair of real smooth ordinary controls with
||a||_{H^m}≤P and ||b||_{H^m}≤Q,

 ||J+A_c(a,b)||_Z≥max(0,ρ_N-δ_N P-C_K e²Q).              (14)

This is a full two-wall price bound at the declared budgets, not
an outer-only obstruction. Equations (11) and (14) bracket the
actual attainable errors. A positive source moment is not by itself
a useful obstruction: (14) must exceed the requested tolerance.

If ρ_N=0, use (11); no normalized test is needed. For any γ>0,
(11) below γe certifies an actual candidate. Conversely, (14)
above γe rules out all controls in the declared two-wall budget.

## The smaller missing estimate and its physical cost

For example take ε=1/32 and choose finite cutoffs in (9) with
τ_N≤εe and δ_NP≤εe. Explicit sufficient choices are in P7.
Then the single, actual-source finite residual has the following
decision margins at γ=1/2:

 ρ_N≤7e/16  ⇒ ||J+I_c a_N||_Z≤e/2;
 ρ_N>9e/16 and C_K e²Q≤e/32
             ⇒ every budgeted full error is >e/2.        (15)

If the outer debit exceeds e/32, the exact threshold in (14) is used.
No favorable inequality is asserted merely because it contains e².
Certified errors ε_f,ε_A in the finite source vector and matrix
add at most ε_f+Pε_A to each decision threshold.

For physical realization, let r_geo>0 be the independent complete
two-wall graph radius constructed in P8 from actual reaches,
channel clearances, separation, full inverses and fixed load. The
candidate in (11) is an ordinary legal inner height if
E_{Γ,p_geo}P≤r_geo. Every fixed higher C^j geometry and field cost
is given by (11) and the explicit finite coefficient/inverse recursions
in P8. This radius and its check are not inferred from finite range.

If residual-pairing repair is later applied, let ζ be the actual
transported native outer profile, V=O_B(qζ), and
D_R=(R,V)_R≥d0 e, d0=ηv0/4>0 from the SAME native output.
For κ>0 set b=tζ with
t=((R,L(a_N,0))_R+κe²)/D_R. Then
(R,L(a_N,b))_R=-κe² and

 |t|≤(L_D,m P+κe)/d0,
 ||A_c(a_N,b)-I_c a_N||_Z
       ≤C_K e²||ζ||_{H^m}(L_D,m P+κe)/d0.               (16)

This cubic debit at P=Me and every geometric norm of b remain
charged. The separate observed-map term -O_B(bΛz) in (1) remains
present. Ordinary two-wall nonlinear Taylor error is quadratic in
the actual heights. Neither (15) nor (16) renews the source estimate
at the next residual or establishes an exact pair.

## Exact status

This round obtains a nonconstant physical source/adjoint identity
and a concrete finite certification procedure, with source, kernel,
profile and geometric costs. It does NOT determine ρ_N/e for the
actual frozen data, prove an affordable inner correction, or exhibit
a full adjoint witness whose lower bound exceeds a useful fixed γ.
The smaller missing estimate is (15), or its exact-margin form
(11)/(14), for the matrix and source vector (7) at a physically
admissible declared budget. There is no assumed range-membership
premise. A certified evaluation of these same source moments and
conormal rows would decide it to the displayed tolerance.

The exact original-CB endpoint remains open. Main retains whole
review and any later native gate decision.
