# H1 continuation01 — anisotropic coupled two-wall source recovery

UNVERIFIED helper candidate, with a complete proof at the stated scope. No fact_submit, acceptance, descendants, computation, model/account change or external messaging. The former time cutoff is cancelled by the same-stage human override. The original transport failure is not a mathematical rejection.

The saved H1 PROOF §§1–8, FRONTIER, SOURCE_LEDGER and original TASK were read completely before this derivation. That original manuscript remains intact. Its finite actual-source sufficient uniqueness criterion remains conditional and unverified; this continuation does not claim it again as new progress.

The new result is a quantitative distinction between correction classes. Shrinking-collar corrections cannot recover the nonradiating difference debt even if chosen jointly with arbitrarily large coefficients. Corrections spanning the full interaction region do recover that difference. In particular, §8A constructs coupled corrections from ALL bounded fluid pieces with weighted cost O(ε) and ambient difference debt O(sqrt(ε)). Their H¹ cost remains positive because the limiting pieces are genuine Dirichlet Helmholtz states. A mandatory common source survives. An explicit ambient H^-1 estimate and a constrained minimum-cost formula quantify the distinction. The anisotropic source formula and its complete first moments are retained below.

## 1. Physical entrance and the first coupled identity

Fix k>0 and d in S² before the original obstacles and put p=exp(ik d·x), with coefficient one. Each D_j has the complete smooth one-sided wall Γ_j and connected own exterior G_j. In the CB application its material and entire wall are connected as well; the calculations do not add any topological restriction. Let U_j=p+s_j be its actual solution, vanishing on all Γ_j, and assume equality of the full complex FF4 far fields. Set

    L=Δ+k²,   u_j=1_{G_j}U_j,   q_j=∂_{ν_j}U_j,
    μ_j=q_j δ_{Γ_j},   μ=μ_1−μ_2,   h=u_1−u_2.          (1.1)

Normals point from each material into its own fluid. The accepted entrance, edce6d1507222d53 statement part 1 and proof §§0,2, gives u_j∈H¹_loc, Lu_j=μ_j, smooth own-wall traces, the actual source representation, and equality U_1=U_2 on the unbounded common exterior E only. Thus h is compactly supported and

    Lh=μ.                                               (1.2)

All hidden common-fluid components carry their own U_j. No equality on them is imposed. The zero extensions in (1.1) are mathematical objects, not physical fields inside material. No global H² assertion is made.

For each complete original wall choose a real cutoff η_j equal to one near that wall and throughout its material, and zero beyond a bounded own-fluid collar. Define

    v_j=η_j u_j,   C_j=[L,η_j]u_j,   v=v_1−v_2.

Then Lv_j=μ_j+C_j. For arbitrary compact H¹ corrections z_j put z=z_1−z_2 and

    f=h−v,
    D=C_1−C_2+Lz = L(z−f).                             (1.3)

This was the first formula saved in this continuation. Throughout, duality is linear in the distribution and conjugate-linear in the test. For EVERY ψ∈H¹_0(Ω), with Ω containing the compact supports,

    <D,ψ>=−∫∇(v+z)·∇conj(ψ)+k²∫(v+z)conj(ψ)
           −∫_{Γ_1}q_1 conj(ψ)+∫_{Γ_2}q_2 conj(ψ)
          =−∫∇(z−f)·∇conj(ψ)+k²∫(z−f)conj(ψ).       (1.4)

The tests need not vanish on either wall. The two surface terms in the first line are the full original sources, including their critical sets. Formula (1.4), not testing only against entire Helmholtz functions, defines the ambient source debt.

If the hypothetical original obstacles differ, h≠0. Otherwise a nonempty open ball in one material and the other's own exterior would force that actual U to vanish on an open set and then throughout its connected exterior, contradicting the coefficient-one plane at infinity. The existence of the ball follows from the regular-open property of smooth one-sided obstacles. Likewise μ≠0: if Lh=0 globally, the compactly supported H¹ field has Fourier transform supported on the sphere |ξ|=k, a null set, so h=0. No shell spectral simplicity is used.

## 2. Exact anisotropic own-wall formula

Work first on one complete Γ, omitting j. In normal coordinates x=y+tν(y), t>0 in own fluid, let S=D_Γν, H=tr S, K=det S, and

    J(y,t)=det(I+tS)=1+Ht+Kt²,
    A_t=(I+tS)^(-2),   H_t=∂_t log J.

The pullback of the tangential Laplacian is
Δ_t w=J^(-1)div_Γ(J A_t∇_Γw). All derivatives in the following formulas use this actual collar metric. For any smooth strictly positive thickness ℓ(y) below the fixed tubular radius, choose one fixed real χ, equal to one near zero and zero for z≥1, and set

    s=t/ℓ(y),  η(y,t)=χ(s),  b_t=∇_{Γ_t}log ℓ.

Extend η as one into D and zero past its fluid collar. It is smooth because χ is constant at both ends. The exact source, with every tangential thickness term, is

    C=2χ'(s)[U_t/ℓ−s b_t·∇_{Γ_t}U]
      +{χ''(s)[ℓ^(-2)+s²|b_t|²]
        +χ'(s)[H_t/ℓ+s(|b_t|²−Δ_t log ℓ)]}U.          (2.1)

Indeed ∇s=ν/ℓ−s b_t and
Δs=H_t/ℓ+s(|b_t|²−Δ_t log ℓ); applying the ordinary product and chain rules proves (2.1). These identities include derivatives of ℓ at fixed y, not an assumed constant-width collar.

The exact weighted energy is

    E(η)=∫_Γ∫_0^ℓ |U|² χ'(t/ℓ)²
                   [ℓ^(-2)+(t/ℓ)²|b_t|²]J dt dS.    (2.2)

Testing LU=0 with η²U on the own exterior gives, without a wall term because U=0 there,

    ||∇v||²_2−k²||v||²_2=E(η),
    ||v||²_H¹=E(η)+(1+k²)||v||²_2.                    (2.3)

This identity does not declare v source free: Lv=μ+C remains valid.

For general varying widths ℓ_ε, put their maximum width tending to zero. Smoothness of the fixed actual U up to the complete wall gives |U(y,t)|≤C t and bounded collar metrics, including at q=0. Consequently

    E(η_ε)≤C∫_Γ ℓ_ε(1+|∇_Γℓ_ε|²),
    ||v_ε||²_2≤C∫_Γ ℓ_ε³.                            (2.4)

Thus ∫ℓ_ε|∇ℓ_ε|²→0 is one sufficient condition for v_ε→0 in H¹. No lower bound on |q|, and no deletion of a source zero, is needed. If this condition fails, no H¹-smallness is inferred merely from small maximum thickness.

### 2.1 The first anisotropic energy correction

For ℓ=εa with fixed smooth positive a on Γ, define

    A_r=∫_0^∞ z^r χ'(z)² dz,  B_r=∫_0^∞ z^r χ(z)² dz,
    V_Γ=k²/3+(κ_1−κ_2)²/12.

The normal equation gives

    U=tq−(H/2)t²q
      +(t³/6)[(H²+κ_1²+κ_2²−k²)q−Δ_Γq]+O(t⁴),
    |U|²J=t²|q|²+t⁴ b_0+O(t⁵),
    b_0=−V_Γ|q|²−(1/3)Re(conj(q)Δ_Γq).              (2.5)

In particular the cubic term in |U|²J cancels on the complete wall. Substitution in (2.2), keeping its tangential part, yields

    E(η_ε)=εA_2∫_Γ a|q|²
      +ε³A_4∫_Γ [a³b_0+a|∇a|²|q|²]+O(ε⁴),         (2.6)
    ||v_ε||²_2=ε³B_2∫_Γa³|q|²+O(ε⁵).

After integration by parts on the whole wall, the ε³ coefficient in (2.6) is equivalently

    A_4∫_Γ [(1/3)|∇_Γ(a^(3/2)q)|²
             +(a/4)|∇_Γa|²|q|²−a³V_Γ|q|²].          (2.7)

For clarity, the cross term before completing the square is
a² Re(conj(q)∇q)·∇a, and the full thickness-gradient square has coefficient a. Thus the anisotropic term is not obtained by simply replacing ε by εa in the constant-width integral. Constants in these expansions depend on the fixed a, geometry and actual field. For rapidly ε-dependent a one uses (2.1)–(2.4), not a nonuniform Taylor remainder.

## 3. Complete source moments and arbitrary-test debt

Let m_r=∫_0^∞z^rχ(z)dz. For every smooth ambient ψ, the exact identity is

    <C,ψ>=−∫_Γq conj(ψ)+∫v Lconj(ψ).                 (3.1)

Since

    UJ=tq+(H/2)t²q+O(t³),

the first TWO nonzero weak correction terms for ℓ=εa are

    <C,ψ>=−∫_Γq conj(ψ)
       +ε²m_1∫_Γ a²q Lconj(ψ)
       +ε³m_2∫_Γ a³q[∂_νLconj(ψ)+(H/2)Lconj(ψ)]
       +O_ψ(ε⁴).                                    (3.2)

There is no order-ε term. Every coefficient is integrated over the complete original wall. Tangential derivatives of a are implicit in the distributional action of L in (3.2); transferring them onto ψ and then suppressing them would change the source. For merely H¹ tests the exact identity (3.1), not the C³-type Taylor expansion, is used.

Here are also exact normal moment formulas, so no monopole or dipole is hidden in (3.2). In this paragraph C is its ordinary fluid-volume density from (2.1), v=χ(t/ℓ)U, and all moment functions are distributions on Γ. Put

    V_r=∫_0^∞t^r Jv dt,
    P_r=∫_0^∞t^r J A_t∇_Γv dt,
    M_r=∫_0^∞t^r JC dt.

Integration of ∂_t(Jv_t), including its value v_t(0)=q, gives

    M_0=−q+div_ΓP_0+k²V_0,
    M_1=∫_0^∞J_t v dt+div_ΓP_1+k²V_1,
    M_2=2V_0+2∫_0^∞tJ_t v dt+div_ΓP_2+k²V_2.        (3.3)

These are exact for arbitrary positive ℓ, not only εa. The vectors P_r contain every derivative of the thickness through ∇_Γv. In particular (3.2), tested on functions constant or linear in the true normal coordinate, implies

    M_0=−q+ε²m_1(Δ_Γ+k²)(a²q)+O_D'(ε³),
    M_1=ε²m_1Ha²q
        +ε³m_2[(Δ_Γ+k²)(a³q)
                   −(κ_1−κ_2)²a³q/2]+O_D'(ε⁴),
    M_2=2ε²m_1a²q+3ε³m_2Ha³q+O_D'(ε⁴).             (3.4)

The third-order term of M_0, if needed explicitly, is
m_2{B_1^*(a³q)+(Δ_Γ+k²)(Ha³q/2)}, where

    B_1g=∇_ΓH·∇_Γg−2div_Γ(S∇_Γg),
    B_1^*g=−div_Γ(g∇_ΓH)−2div_Γ(S∇_Γg).

Indeed B_1=(∂_tΔ_t)|_{t=0}. This also specifies the full third-order monopole without hiding tangential geometry.

Apply (3.1)–(3.4) separately on Γ_1 and Γ_2 and subtract with signs + and −. Collars may overlap, and walls may cross or touch: the two own-fluid identities remain valid separately. No distance to the nonsmooth union is used, and h is not assumed to vanish on a crossing wall.

For a compactly supported distribution T write its polynomial moments using a smooth test equal to that polynomial near its support. With e=z−f, the complete debt D=Le has the exact global moments

    <D,1>=k²∫e,
    <D,x_r>=k²∫x_r e,
    <D,x_rx_s>=2δ_rs∫e+k²∫x_rx_s e.                 (3.5)

For a single C_j they are respectively
k²∫v_j−∫Γ_jq_j,
k²∫x_rv_j−∫Γ_jx_rq_j, and
2δ_rs∫v_j+k²∫x_rx_sv_j−∫Γ_jx_rx_sq_j.
These monopole, vector dipole and quadratic moments are not set to zero by far-field equality. What vanishes is only the pairing of D, a compact Helmholtz image, with every entire Helmholtz test. Polynomial tests are generally off that characteristic shell.

## 4. A quantitative compact-support inverse in the AMBIENT H^-1 norm

This elementary estimate is useful because it neither removes resonant Dirichlet modes nor requires nonresonance of any physical domain.

Let w∈H¹(R³) be supported in a fixed measurable compact K of measure at most V>0. Use the unitary Fourier transform and the inhomogeneous Fourier Sobolev norms. Define

    δ=min{1/2, 3π²/[8√2 V(1+k²)^(5/2)]}.              (4.1)

Then

    ||Lw||_{H^-1(R³)} ≥ (δ/√2)||w||_{H¹(R³)}.        (4.2)

Here and below the unit in the inhomogeneous Sobolev norm is the fixed coordinate norm, not a physical low-frequency assumption.

Proof. The support bound gives
|ŵ(ξ)|≤sqrt(V)(2π)^(-3/2)||w||_2.
Let S_δ={ξ: |k²−|ξ|²|<δ(1+|ξ|²)}. It is the spherical shell with squared radii

    R_-²=max{0,(k²−δ)/(1+δ)},
    R_+²=(k²+δ)/(1−δ).

For 0<δ≤1/2,

    R_+²−R_-²≤(8/3)δ(1+k²),
    R_+≤sqrt(2(1+k²)),
    |S_δ|≤(16√2π/3)δ(1+k²)^(3/2).

The first inequality holds also when k²<δ, because replacing the lower radius by zero only decreases the difference from 2δ(1+k²)/(1−δ²). The third follows from the mean-value bound for t^(3/2). Hence

    ∫_{S_δ}(1+|ξ|²)|ŵ|²
      ≤[4√2/(3π²)]Vδ(1+k²)^(5/2)||w||²_2
      ≤(1/2)||w||²_H¹.

On the complement, |k²−|ξ|²|≥δ(1+|ξ|²), so

    ||Lw||²_H^-1
      =∫[(k²−|ξ|²)²/(1+|ξ|²)]|ŵ|²
      ≥(δ²/2)||w||²_H¹.

This proves (4.2) for every H¹ function with the stated support, with no smoothness of K.

For the actual ambient norm, fix Ω with K compactly contained in Ω and a real ρ∈C_c^∞(Ω), equal to one near K. Multiplication obeys

    ||ρψ||_H¹≤M_ρ||ψ||_H¹,   M_ρ=||ρ||_∞+||∇ρ||_∞.

Since Lw is supported in K, duality gives
||Lw||_{H^-1(R³)}≤M_ρ||Lw||_{H^-1(Ω)}. Therefore

    ||w||_H¹≤C_*||Lw||_{H^-1(Ω)},
    C_*=√2 M_ρ/δ.                                    (4.3)

Conversely ||Lw||_{H^-1(Ω)}≤max{1,k²}||w||_H¹.

The test space in (4.3) is H¹_0(Ω), not tests vanishing on an internal wall. A resonant shell eigenfunction extended by zero has its nonzero wall distribution in Lw, and so does not contradict (4.2). This is an inverse estimate on the compactly supported RANGE of L only. It does not assert surjectivity for arbitrary sources, invert an interior real-frequency layer map, or bound all moving-obstacle outgoing resolvents.

## 5. The joint recovery estimate and a definite cost

Choose K and Ω once, large enough to contain h, all small collars and all allowed corrections. Apply (4.3) to e=z−f in (1.3). For the COMPLETE nonradiating difference debt,

    ||z_1−z_2−(h−v_1+v_2)||_H¹
                ≤C_*||D||_{H^-1(Ω)}.                (5.1)

Thus control of the source debt is quantitatively equivalent to recovering the actual compact relative field, not just its radiating moments. In particular

    ||z_1||²_H¹+||z_2||²_H¹
      ≥(1/2)[||h−v_1+v_2||_H¹
                         −C_*||D||_{H^-1(Ω)}]_+².    (5.2)

The parallelogram inequality and the reverse triangle inequality prove (5.2). If the widths satisfy (2.4), then v_j→0. Consequently any such recovery with ||D||→0 pays

    liminf (||z_1||²_H¹+||z_2||²_H¹)
                         ≥(1/2)||h||²_H¹>0          (5.3)

for a hypothetical distinct pair.

For unrestricted compact H¹ corrections, the exact minimum for D=0 is
||h−v_1+v_2||²_H¹/2, attained by z_1=f/2, z_2=−f/2. These particular halves need not vanish in their own materials. They are a norm calibration only, not legitimate own-wall physical replacements. The next two sections treat corrections with actual material constraints and give a different concrete construction.

Neither (5.2) nor (5.3) gives a geometry-independent positive lower bound over all hypothetical pairs: h and its norm belong to the fixed actual pair.

## 6. Specified class A: corrections confined to shrinking wall collars

Let A_ε be the union of the two own-fluid collars, with maximum thickness tending to zero. It has volume tending to zero. Allow z_j to be any compact H¹ functions supported in the closure of A_ε, with no bound on their magnitude, no independence assumption, and no prescribed relation between their tangential oscillations. Each v_j is supported in the same set.

Outside A_ε the error e=v_1−v_2+z_1−z_2−h is exactly −h, with the same weak gradient. Therefore (4.3) gives the explicit residual floor

    ||D||_{H^-1(Ω)}
      ≥C_*^(-1)||h||_{H¹(Ω\closure(A_ε))},          (6.1)
    liminf ||D||_{H^-1(Ω)}
      ≥C_*^(-1)||h||_H¹>0.                          (6.2)

The limit follows from absolute continuity of the integral of |h|²+|∇h|² and |A_ε|→0. A smooth compact wall union has zero volume even at crossings and common patches. No noncritical-wall restriction is used.

This is stronger than a statement that a chosen independent ansatz fails: it allows complete coupling and arbitrary amplitudes within the explicitly specified shrinking-support class. It does NOT rule out a correction whose support spans the relative field. It also does not use v_j→0, so rapidly changing tangential widths cannot evade (6.2) while their entire supports still shrink to the walls.

## 7. Specified class B: an exact coupled recovery spanning the relative field

We now test a different correction, rather than extrapolating (6.2).

Take nested balls B_{R_1} compactly contained in B_{R_2}, with B_{R_1} containing both complete materials, supp(h), and every sufficiently small own-wall collar. Choose real χ_0∈C_c^∞(B_{R_2}), equal to one on B_{R_1}. Its entire transition annulus lies in the common unbounded fluid E. Define

    z_j=(χ_0−η_j)u_j=χ_0u_j−v_j.                    (7.1)

Each z_j is compact H¹, is zero in its own material, and is even zero near its own complete wall. Thus it is a mathematical correction preserving that Dirichlet wall. It vanishes at infinity and does not add an incident field or change the coefficient-one plane there. It uses the actual own U_j wherever needed, including hidden fluid.

Since χ_0h=h, the difference is

    z_1−z_2=h−v_1+v_2=f,  D=0.                      (7.2)

This is exact for each thickness, not an asymptotic cancellation. Its norm has the finite bound

    (Σ_j||z_j||²_H¹)^(1/2)
       ≤(Σ_j||χ_0u_j||²_H¹)^(1/2)
                            +(Σ_j||v_j||²_H¹)^(1/2). (7.3)

For widths satisfying (2.4), its squared cost tends to Σ_j||χ_0u_j||²_H¹. The complete source debt on each wall, however, is

    B_j=C_j+Lz_j=[L,χ_0]u_j
       =2∇χ_0·∇U+(Δχ_0)U=:T_0                    (7.4)

on that annulus, and zero elsewhere. It is the SAME source for j=1,2 because equality of the actual fields is used only in E. In particular the difference debt is paid, but the common source is not deleted.

For every entire Helmholtz φ,

    <T_0,φ>=−∫_{Γ_j}q_j conj(φ).                    (7.5)

Indeed L(χ_0u_j)=μ_j+T_0 and χ_0u_j is compact. In the FF4 normalization,

    <T_0,exp(ikω·x)>=F(ω),
    Im<T_0,p>=k||F||²_{L²(S²)}/(16π²)>0.            (7.6)

The optical identity and nonzero F are accepted edce6d1507222d53 components, at the same coefficient-one incidence. These are mathematical tests, not added measurements. For a fixed smooth ρ_0 equal to one near the sources and annulus,

    ||T_0||_{H^-1(Ω)}
        ≥|F(d)|/||ρ_0p||_{H¹_0(Ω)}>0.              (7.7)

There is a direct check on the physical interpretation. If one removes the recovered compact fields, the two modified totals become

    u_j−(v_j+z_j)=(1−χ_0)u_j,
    L[(1−χ_0)u_j]=−T_0.                            (7.8)

They have the same incident coefficient, the same far field and zero own-wall values, but they solve a FORCED equation in the annulus. They cannot be inserted as source-free solutions into C043 or an exterior uniqueness theorem. The retained source (7.4) is exactly what distinguishes this legitimate mathematical recovery from an assumed free test recovery.

The full polynomial source moments here are also retained:
<T_0,1>=k²∫χ_0u_j−∫Γ_jq_j,
<T_0,x_r>=k²∫x_rχ_0u_j−∫Γ_jx_rq_j, with the quadratic formula from §3. The fact that either j gives the same expression follows from Lh=μ and χ_0h=h, not from vanishing of either complete wall source.

## 8. Exact minimum cost while preserving both own materials

The preceding construction is explicit but need not minimize the correction norm. The following variational formula makes the joint choice concrete, without using a Helmholtz inverse or dropping any hidden component.

Fix a ball B_R containing all supports with a margin, and let X=H¹_0(B_R), extended by zero, with its ordinary H¹ norm. Put

    X_j={z∈X:z=0 almost everywhere in D_j}.
    m(f)=inf{(||z_1||²+||z_2||²)^(1/2):
                         z_j∈X_j, z_1−z_2=f}.       (8.1)

For the actual f=h−v_1+v_2 the constraint is nonempty by (7.1). Define the closed affine space

    A_f={a∈X:a=−f/2 on D_1, a=f/2 on D_2}.          (8.2)

The values agree on the material intersection because f=0 there. The change of variables z_1=a+f/2, z_2=a−f/2 is a bijection between (8.1) and (8.2). Thus

    m(f)²=(1/2)||f||²_H¹+2 min_{a∈A_f}||a||²_H¹.    (8.3)

A closed nonempty affine subspace of a Hilbert space has a unique closest point a_f: a minimizing sequence is Cauchy by the parallelogram identity and its limit lies in the closed space. Differentiating its norm along permissible variations gives the exact weak equation

    ∫[∇a_f·∇conj(b)+a_f conj(b)]=0
               for every b∈X_1∩X_2.                (8.4)

In particular (−Δ+1)a_f=0 on every component of
B_R\(closure(D_1)∪closure(D_2)), including the hidden common fluid, with the material values in (8.2) and zero outer trace understood in the H¹ sense. Equation (8.4) is the full weak specification even at crossing or touching walls. The coercive operator here defines a mathematical norm minimizer; it is not a nonresonance assumption for the physical Helmholtz problem.

For the actual anisotropic family, write m_ε=m(h−v_1+v_2) and m_0=m(h). The latter feasible set is nonempty using χ_0u_j. Adding or subtracting the pair (v_1,v_2), which belongs to X_1×X_2, proves both inequalities in

    |m_ε−m_0|≤(||v_1||²_H¹+||v_2||²_H¹)^(1/2).     (8.5)

Therefore, for fixed a_j and ε→0,

    m_ε=m_0+O(sqrt(ε)),   m_0≥||h||_H¹/√2>0.        (8.6)

This is an actual optimum in a stated coupled class, not a desired small constant introduced by definition: existence, unique minimizer, its complete equation, an explicit feasible upper bound, a strict fixed-pair lower bound and the limiting rate have all been proved.

For ANY exact recovery in this compact class, not only (7.1), B_1=B_2=:B. Pairing L(v_j+z_j)=μ_j+B with entire Helmholtz tests gives (7.5)–(7.6) with B in place of T_0. Consequently optimizing the H¹ norm cannot make the common source disappear. If an additional compact correction b were required to satisfy Lb=−B, its pairing with p would be zero, contradicting <B,p>=F(d)≠0. This last obstruction is confined to compact common corrections; it is not a claim excluding other weighted, noncompact or nonlocal proof methods.

## 8A. A stronger positive recovery: all filled states, with vanishing WEIGHTED cost

The H¹ lower cost in §5 must not be confused with the field-weighted cutoff energy. We now prove an actual positive recovery in the latter metric, using a different jointly chosen correction. This addition followed the self-check of that distinction.

Use accepted f8b1ea68664329c2, statement part 1 and the complete carrying proof §1, at its GENERAL original-pair scope. Define

    O_j=G_j\\closure(E),   w_j=1_{O_j}U_j.

The accepted entrance says O_j is bounded, w_j∈H¹_0(O_j), its extension has gradient 1_{O_j}∇U_j, and its full weak Dirichlet Helmholtz equation holds. No special crossing collar is required. Every hidden common-fluid component is included with its own U_j. In our notation

    w_1−w_2=h,   ||∇w_j||²_2=k²||w_j||²_2.             (8A.1)

The equality follows by splitting into E, the two material differences, the common material and ALL bounded common-fluid components; the original wall union has zero volume. The same accepted proof establishes ∂O_j⊂Γ_1∪Γ_2, and the globally zero-extended u_j is Lipschitz on an enclosing ball with u_j=0 on ∂O_j. Thus, writing r_j(x)=dist(x,R³\\O_j),

    |U_j(x)|≤C r_j(x)  on O_j.                         (8A.2)

This uses zeros on the complete actual interface, not division by U_j. Empty O_j contributes zero in all formulas below.

Choose fixed positive smooth functions b_j(x), bounded above and away from zero with bounded first derivatives near the bounded sets O_j. They may vary tangentially and may be chosen from the full pair jointly. Let θ be real, zero for s≤1 and one for s≥2, with 0≤θ≤1, and put

    ζ_{j,ε}(x)=θ(r_j(x)/(ε b_j(x)))  on O_j,
    ζ_{j,ε}=0 outside O_j,
    w_{j,ε}=ζ_{j,ε}u_j.                               (8A.3)

Each ζ_{j,ε} is a compact Lipschitz multiplier supported strictly inside O_j. Its derivative is supported in a strip of width Cε along ∂O_j and is bounded by C/ε. Since ∂O_j lies in the union of the two fixed smooth compact walls, that strip has volume O(ε), even when the walls cross, touch or coincide. This follows by covering the union with its two ordinary tubular neighborhoods; no regularity of ∂O_j is assumed.

Equations (8A.2)–(8A.3) give the concrete estimates

    E_j(ζ_{j,ε}):=∫_{G_j}|U_j|²|∇ζ_{j,ε}|²≤Cε,
    ||w_{j,ε}−w_j||_H¹≤C sqrt(ε).                    (8A.4)

For the second bound, the gradient error is the sum of
(1−ζ_{j,ε})1_{O_j}∇U_j and −U_j∇ζ_{j,ε}; both are bounded on that strip, so their squared L² norms are O(ε). The L² value error has at least the same bound. These estimates include every critical zero and every bounded component. The constants concern this fixed actual pair and fixed b_j.

Return to the original anisotropic collars η_{j,ε} of §2 and take the JOINT corrections

    z_{j,ε}=w_{j,ε}−v_{j,ε}
            =(ζ_{j,ε}−η_{j,ε})u_j.                  (8A.5)

They vanish in their own materials, have zero traces on their complete own walls, and are compact. Thus the coefficient-one plane at infinity is unchanged. They are not confined to thin collars: their bulk limits are the complete w_j. For fixed positive a_j in ℓ_j=εa_j, their OWN field-weighted costs satisfy

    Σ_j E_j(ζ_{j,ε}−η_{j,ε})
        ≤2Σ_j[E_j(ζ_{j,ε})+E_j(η_{j,ε})]≤Cε.        (8A.6)

Nevertheless they recover the full NONRADIATING difference quantitatively:

    D_ε=C_{1,ε}−C_{2,ε}+L(z_{1,ε}−z_{2,ε})
       =L(w_{1,ε}−w_{2,ε}−h),
    ||D_ε||_{H^-1(Ω)}≤C sqrt(ε).                     (8A.7)

This is an explicit positive recovery estimate with arbitrary ambient tests. It is not an assumed recovery property. More general anisotropic widths can be used by retaining their actual E_j(η_j) in (8A.6); the cancellation in (8A.7) is independent of those v_j.

Equivalently, for every sufficiently small tolerance τ>0, choose ε=(τ/C_D)² using a fixed positive upper-bound constant C_D from (8A.7). The concrete corrections then satisfy ||D_ε||_{H^-1}≤τ and ΣE_j(ζ_{j,ε}−η_{j,ε})≤Cτ². This is an existence estimate for this specified coupled construction, not an inequality claimed for arbitrary corrections or sources.

The complete individual source debts are

    B_{j,ε}=C_{j,ε}+Lz_{j,ε}=Lw_{j,ε}−μ_j,
    B_{j,ε}→B:=Lw_j−μ_j  strongly in H^-1(Ω),
    Lw_1−μ_1=Lw_2−μ_2.                              (8A.8)

There are no omitted nonsmooth-distance terms. The full distributional source of w_{j,ε} on its own fluid is

    Lw_{j,ε}=2∇ζ_{j,ε}·∇U_j+U_j div(∇ζ_{j,ε}),     (8A.9)

where the divergence is a DISTRIBUTION. The second term includes all cut-locus/interface contributions of the distance function. Its product with U_j is well defined on the transition support, a positive distance from the own wall for each ε. Equivalently, and for all ambient tests without a smoothness assumption on the distance,

    <B_{j,ε},ψ>=−∫∇w_{j,ε}·∇conj(ψ)
                    +k²∫w_{j,ε}conj(ψ)−∫_{Γ_j}q_jconj(ψ).
                                                               (8A.10)

This exact pairing retains the entire source. The complete polynomial moments from §3 apply with w_{j,ε} replacing v_j. In particular their limits are

    <B,1>=k²∫w_j−∫_{Γ_j}q_j,
    <B,x_r>=k²∫x_rw_j−∫_{Γ_j}x_rq_j,
    <B,x_rx_s>=2δ_rs∫w_j+k²∫x_rx_sw_j
                                      −∫_{Γ_j}x_rx_sq_j.       (8A.11)

Neither wall's contribution is removed; the equality of the two expressions is exactly (8A.1) with Lh=μ. For every ε and every entire Helmholtz test, compactness gives

    <B_{j,ε},exp(ikω·x)>=F(ω),
    <B,p>=F(d),   Im<B,p>=k||F||²/(16π²)>0.           (8A.12)

Hence B is a nonzero common source supported on the complete original wall union, with norm bounded below by the plane-test expression in (7.7). It is not a vanished remainder. Globally define g=1_EU and zero outside E. The accepted filled decomposition gives u_j−w_j=g in H¹_loc, and therefore

    Lg=−B.                                          (8A.13)

This precisely identifies the remaining source of the exposed common exterior without imposing smoothness on ∂E. Hidden own fields remain in w_j; they were not set equal in order to derive (8A.13).

Finally, the exact real-multiplier identity (2.3) for the coefficients ζ_{j,ε}−η_{j,ε} shows why (8A.6) is consistent with the positive H¹ cost:

    Σ_j||z_{j,ε}||²_H¹→Σ_j||w_j||²_H¹
                         =(1+k²)Σ_j||w_j||²_2>0,              (8A.14)

while their gradient-minus-k²-mass energies tend to zero. Those limiting states are the FULL resonant Dirichlet fields, not modes one may drop. This construction pays the nonradiating difference at vanishing weighted cost but does not pay the common source required for a source-free C043 comparison.

## 9. Recovered original candidate, unpaid step and physical consumer

The original H1 manuscript's §§7–8 are preserved, including their finite actual-source sufficient condition. With e_D=u_D−p=−S_kq globally, center o, θ_o=(x−o)/|x−o|, and

    A_o=||e_D||_6+||(1−d·θ_o)e_D||_6,
    B_o=k^(-1)||(d·∇−ik d·θ_o)e_D||_2,
    V_*(k)=6π²(3/5)^(3/2)k^(-3),

that UNVERIFIED body proves the conditional inequality
A_o+B_o/V_*^(1/3)<V_*^(1/6) sufficient for uniqueness, using the complete C043 restriction mechanism, and checks its small-capacity entrance. It does not prove that arbitrary original CB obstacles satisfy the inequality or that its class strictly contains C043's existential capacity class. Recovery of that saved complete body is provenance work, not new acceptance or a new theorem claim.

The new two-wall conclusion is quantitative: ambient recovery of the nonradiating difference requires recovering h itself, with the H¹ lower cost (5.2), and the collar-confined class has the residual floor (6.2). Allowing the full interaction region gives exact recovery (7.1) and the attained H¹ optimum (8.3)–(8.6). More strongly, the concrete filled-state corrections (8A.5) have field-weighted cost O(ε) and ambient difference debt O(sqrt(ε)). Their full resonant bulk states explain the positive limiting H¹ cost. The mandatory common source and all its radiation moments survive.

The first unpaid step toward a C043 upgrade is an independently proved, physically applicable estimate converting such a coupled recovery into the arbitrary-test outgoing comparison with the full common forcing retained. In the explicit class above, that requires controlling B against those tests while its fixed nonzero pairing <B,p>=F(d) remains. Merely knowing that B_1−B_2=0 or that μ is nonradiating supplies no such estimate. A concrete next input would be a specified noncompact/outgoing recovery class together with its full infinity flux and an estimate for this common source; or a source-specific bound on the recovered original criterion's A_o,B_o. Neither is asserted here.

All N/X/CB/SC statuses remain OPEN. No original wall, hidden fluid, source zero or resonant kernel has been removed. No physical pair, root, donor or new incidence has been constructed.
