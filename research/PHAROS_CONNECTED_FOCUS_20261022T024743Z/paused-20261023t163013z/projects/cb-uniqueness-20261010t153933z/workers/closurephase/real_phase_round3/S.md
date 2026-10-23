# Conserved inner current: actual error comparison and cubic outer repair

execution_backend: PHAROS. Worker closurephase, bounded continuation R3.
Status: AUTHOR_RESEARCH_UNVERIFIED. No native submission is authorized.
This statement, its proof and source reconstruction are one author object.
The current question is NOT settled by the displayed conservation formula.

## Fixed objects and declared prices

Fix the original k>0, d in S² and coefficient-one plane p=exp(ik d.x).
Take exactly the first output (D,B) of native ac6edaca56e3ddfa, with its
already fixed finite n, positive h, six roots, routes and source. Each body
is nonempty, bounded, path connected, with connected compact smooth
embedded one-sided complete boundary and connected own exterior. D is
strictly inside B. Put Γ=∂D, Σ=∂B; ν_D,N point into the own exteriors.
U_D,U_B are the complete original sound-soft total fields. Define

 q_D=∂ν_D U_D, q=∂N U_B, z=-U_D|Σ, c=∂N U_D|Σ,
 H=divΣ N, E_D,E_B=complete outgoing Dirichlet solvers,
 Λ=∂N E_B, T_DB g=(E_D g)|Σ, O_E g=Obs E_E g.

All wall integrals use physical area. The observations are unchanged:
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C), and Yplus has annulus
46/k<|x|<54/k with the same full FF4 component. FF4 is
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2). The inner products are
conjugate-linear first; (.,.)_R denotes their real part. Set

 R=Obs(U_B-U_D)=O_B z, e=||R||X>0, γ=k/(16π²),
 Π=γ||F_R||²L², m=∫Σ|q|²>0, ρ=|q|²/m,
 Φ=-Im(bar q z), Ψ=Φ-Πρ,
 Q=Im(bar z Λz), J_c=Im(z bar c), K=Im(z gradΣ bar z).

K is a real tangential vector field. No phase angle or division by z,q,c
is used. For real smooth normal velocities u=(a,b), define

 C_a=T_DB(q_D a), L u=O_D(q_D a)-O_B(q b).

Fix an integer s≥4. The declared price is ||u||U_s for the real Hilbert
space U_s=H^s(Γ;R)⊕H^s(Σ;R); phase error is in Z_s=H^(s-1)(Σ;R).
The spectral norms of 1-Δ on the fixed physical surfaces are used. The
forward operator spends one derivative. Physical realization additionally
uses p_s=s+8 derivatives in the ordinary C^p_s norm. No finite-loss
right inverse is claimed. The results hold separately for each fixed s;
they do not supply a common infinite-order inverse or uniform h bound.

For comparison define the COMPLETE centered density derivative by

 B_q b=-2Re(bar q Λ(qb))-Hb|q|²,
 β_b=(B_q b-ρ∫ΣB_q b)/m,
 A(a,b)=-Im(bar q C_a)-b Im(bar q Λz)-Im(bar z Λ(qb)),
 A°u=A u-ρ∫ΣA u-Πβ_b.                                      (S1)

All phase derivatives mean the density pulled to fixed Σ, including its
physical area Jacobian. Scalar pullback has a different curvature term.

## Complete current and joint observation linearization

Exterior uniqueness and shell conservation give exactly

 c=q-Λz, J_c=-Ψ+Θ, Θ=Q-Πρ,
 ∫ΣQ=Π, ∫ΣJ_c=∫ΣΨ=∫ΣΘ=0.                              (S2)

The independent material derivatives, including the normal variation, are

 dot z=C_a-bc,
 dot c=-ΛC_a-Hbc+divΣ(b gradΣ z)+k²bz,
 dot dS=Hb dS.                                           (S3)

Thus the complete density derivative is

 A_c(a,b)=I_c a+divΣ(bK),
 I_c a=Im(C_a bar c-z overline(ΛC_a))
      =Im(C_a bar c+bar z ΛC_a).                          (S4)

In particular ∫ΣA_c u=0. The curvature and k² terms cancel for the
specific algebraic reasons proved in P; the full complex outgoing Λ
remains in I_c. The outer column is a differential transport operator,
not the old |ξ|-multiplier with its radiation part omitted.

For a real smooth test ψ, the real transpose is

 g_D[ψ](x)=Im{q_D(x)∫ΣP_D(y,x)
                 [ψ(y)bar c(y)+Λ(ψ bar z)(y)]dS_y},
 g_B[ψ]=-K.gradΣ ψ,
 A_c*ψ=(g_D[ψ],g_B[ψ]).                                  (S5)

It extends distributionally from Z_s' to U_s'. Here P_D is the complete
physical-area Poisson kernel. With t denoting the BILINEAR transpose,

 T_DB^t(bar c+Λbar z)=bar q_D.                            (S6)

Consequently A_c*1=0, and its pairing with the ACTUAL J_c is also zero.
This exact cokernel direction is compatible, not a source separator.

For λ(x)=Re〈Z,x〉X in X', set
 a_E(y)=〈Obs P_E,y,Z〉X. Then a_D=T_DB* a_B, where this * is
the Hermitian trace transpose. The full joint transpose of (A_c,L) is

 (A_c,L)*(ψ,λ)=
 (g_D[ψ]+Re(q_D bar a_D), -K.gradΣψ-Re(q bar a_B)).       (S7)

The formula retains the forced inner observation pullback. A boundary
test ψ has not thereby been granted a bounded master-X lift.

The physical observed derivative is EXACTLY

 L u=O_B dot z-O_B(bΛz).                                (S8)

Its correction term is included in all observation and pairing statements.

## Actual source estimates and comparison of complete correction errors

P reconstructs from the native complete finite source, signed quadrature,
and the actual first-H residual lower bound constants Z_j<∞ satisfying
||z||Cj≤Z_j e for every fixed j. These constants are not ||z||Cj/e
defined after observing the target. All three actual complex coefficients,
Gram/load terms, aperture spreads, complementary field and physical areas
are retained. This gives finite FORWARD-defined T_s,E_s,B_s,M_s such that

 ||Θ||Z_s≤T_s e²,
 ||A_c+A°||U_s→Z_s≤E_s e,
 ||A_c(0,b)||Z_s≤B_s e²||b||Hs,
 ||O_B(bΛz)||X≤M_s e||b||Hs.                            (S9)

These estimates are at the frozen state, with all design/inverse/gap
dependence retained. In particular the last term is O(e²), not zero,
at control cost O(e).

For ANY nonempty subset F of real smooth controls with ||u||U_s≤M e,
including any common additional physical-cost or residual-pairing tests,
define

 d_c(F)=inf_(u∈F)||J_c+A_c u||Z_s,
 d_°(F)=inf_(u∈F)||Ψ+A°u||Z_s.

Then the two ACTUAL source correction errors obey

 |d_c(F)-d_°(F)|≤(T_s+E_s M)e².                         (S10)

The same bound holds for the distances of
(J_c+A_cu,R+Lu) and (-(Ψ+A°u),R+Lu) in Z_s⊕X over F.
Thus this is a comparison of the complete same-control problem, retaining
the original physical residual, not just an identity between sources.
The operator transpose difference satisfies the corresponding bound
||(A_c+A°)*ψ||U_s'≤E_s e||ψ||Z_s'.

At a prescribed actual budget, changing the current can change the
computed error by the displayed quadratic allowance. It supplies neither
control whose error is below that allowance nor an exact range equivalence.
If the actual phase norm is itself O(e²), the allowance can be decisive.
No unspecified smallness of these constants at the frozen e is asserted.

The comparison also survives COMPLETE physical updates. For independent
normal graph heights u=(a,b) in the fixed C^p_s radius constructed in P,
let Jtilde_c,u and Ψtilde_u be the updated actual densities pulled back
from the new outer wall, including area. A finite forward constant N_s
satisfies

 ||Jtilde_c,u+Ψtilde_u||Z_s≤N_s(e+||u||C^p_s)².          (S10b)

Thus the same physical update of cost ≤M_p e changes the interpretation
of its phase error by at most N_s(1+M_p)²e². This bound uses the OLD
e; it asserts no relative source bound by the NEW residual and no renewal.

## Cubic cost of restoring the negative master-X pairing

Let ζ be the CURRENT normal profile of native ac6, namely
ζ(χ_H y)=f(y)ν0(y).N(χ_H y) for its executed outer map χ_H.
Put h0=(0,ζ), V=O_B(qζ), D_R=(R,V)_R. The native actual output
angle gives D_R≥d0 e>0, where d0=η(v0/2)/2 uses the original
positive constants η,v0 of that same instance. Lh0=-V.
Let L_s bound L:U_s→X, and put G_s=B_s||ζ||Hs. For any κ>0 and
any real smooth u define

 t(u)=((R,Lu)_R+κe²)/D_R, u#=u+t(u)h0.                 (S11)

Then, exactly, (R,Lu#)_R=-κe², and

 |t(u)|≤(L_s||u||U_s+κe)/d0,
 ||u#||U_s≤||u||U_s+||h0||U_s(L_s||u||U_s+κe)/d0,
 ||A_cu#-A_cu||Z_s≤(G_s/d0)e²(L_s||u||U_s+κe).         (S12)

For ||u||U_s≤M e the current debit is at most
(G_s/d0)(L_sM+κ)e³. The old centered debit is only bounded
quadratically. For the homogeneous projection P_Ru=u+(R,Lu)_R h0/D_R,

 ||(A_cP_R)*ψ-A_c*ψ||U_s'≤(G_s L_s/d0)e²||ψ||Z_s'.    (S13)

Neither (S11) nor its improved debit supplies the missing u.
Ordinary two-wall nonlinear remainder is still O(||u#||C^p_s²).

There is also a PHYSICAL, finite outer-motion version of the cubic law.
Hold D fixed and let Y_t(y)=y+t b(y)N(y), 0≤t≤1, with
Bcost=||b||C^p_s in the independently specified legal radius of P.
Let J_c,b denote the actual inner current on Y_1(Σ), and let
Jtilde_c,b be its pulled density including area. There is a finite
forward constant H_s, independent of b in that radius, such that

 ||Jtilde_c,b-J_c||Z_s≤H_s Bcost(e+Bcost)².              (S14)

Every fixed C^j geometric, inverse-map, normal, area, regraph and actual
outer-field cost is paid by the complete forward construction in P.
In particular Bcost≤M_p e gives a cubic bound
H_s M_p(1+M_p)²e³. It shows precisely how little a small outer-only
physical correction can change this actual current. A nonzero lower
bound for ||J_c||/e is NOT asserted; no full two-wall obstruction follows.

## Outcome and exact remaining question

This architecture removes the outgoing optical scalar from the density
exactly, improves the pairing-repair phase debit, and replaces the outer
phase column by tangential-current transport. It does NOT supply an
affordable correction for the complete actual J_c. At cost O(e), the
full correction problem agrees with the old centered problem up to the
priced O(e²) allowance (S10). The remaining leading phase burden lies in
the real separated inner transfer; its all-mode source-specific price is
not established here. P tests the outer transport and the full adjoint
directly and records why neither yields a solution or a source-violating
full-map witness. No outer transverse q-zero, constant-phase projection,
missing incident column, shell nonresonance or hypothetical chart is used.

The exact original-CB endpoint, a renewable correction and a finite-loss
full inverse or genuine full-operator actual-target obstruction remain open.
