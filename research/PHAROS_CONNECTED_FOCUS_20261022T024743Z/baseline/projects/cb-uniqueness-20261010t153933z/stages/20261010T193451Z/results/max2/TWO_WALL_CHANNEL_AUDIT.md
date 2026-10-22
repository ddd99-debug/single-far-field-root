# Exact incoming channels and the complete two-wall source: X gate audit

Author: max2. Execution backend: PHAROS. Stage: 20261010T193451Z.
Status: UNVERIFIED AUTHOR METHOD NOTES, not a new fact or a uniqueness theorem.
No fact_submit was authorized or made. The calculations below are kept together
as a diagnostic of one interface, not promoted as separate algebraic facts.

## 1. Fixed geometry, field, and source spaces

Fix k>0 and d in S² before choosing the obstacles. The incident field is
p(x)=exp(ik d·x), with coefficient exactly one. For j=1,2, D_j is a nonempty
bounded open subset of R³ with complete one-sided embedded C∞ boundary Γ_j;
the material, complete boundary, and own exterior G_j=R³\closure(D_j) are
connected. For the X scope assume Γ_1∩Γ_2∩∂E contains a smooth transverse
closed curve, where E is the unbounded component of G_1∩G_2. No other
intersection-set regularity or finiteness is assumed.

Let U_j=p+s_j be the actual sound-soft field, with s_j outgoing and U_j=0 on
all Γ_j. Use FF4: s_j(rθ)=exp(ikr)F_j(θ)/(4πr)+O(r^-2). Let ν_j point from
material into its own fluid, and let q_j=∂ν_j U_j in H^-1/2(Γ_j). All source
formulas below use the entire Γ_j. The arguments only need weak normal
traces and layer maps in the stated Sobolev spaces; no stronger physical
source regularity is an input to the derivation.

Write L=Δ+k² and Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|), so LΦ_k=-δ_y.
Define S_j q(x)=∫Γ_j Φ_k(x-y)q(y)dS_y as a volume potential. For rough q the
integral denotes distributional duality. It lies in H¹ locally on R³, and
its trace on any original smooth wall lies in H^1/2, even when walls meet.
CWGLS2012 Theorem 2.15 and the trace theorem in Appendix A.4 give precisely
these maps. Their use does not require an inverse at real k.

At a transverse crossing, two signed local wall defining functions are
independent coordinates. The quadrant on both material sides is nonempty.
Choose z in D_1∩D_2 and then ρ>0 with closure(B_ρ(z)) contained in that
intersection. This is only a choice of an analysis center. It creates no
new obstacle, measurement, or physical incident wave. Choose R so the
complete original obstacles are contained strictly inside B_R(z).

## 2. The complete interior source condition, including resonances

For an entire Helmholtz field p, the interior representation on D_j is

    S_j(∂ν_j p)-D_j^layer(p|Γ_j) = p in D_j, and 0 in G_j.

For the outgoing s_j, the exterior representation is

    -S_j(∂ν_j s_j)+D_j^layer(s_j|Γ_j) = s_j in G_j, and 0 in D_j.

Here D_j^layer is the double-layer potential, not the obstacle. These are
CWGLS2012 Theorems 2.20–2.21 with the same material-outward normal. Insert
s_j|Γ_j=-p|Γ_j and ∂ν_j s_j=q_j-∂ν_j p. Subtracting the two displayed
representations proves the full identities

    U_j = p-S_j q_j in G_j,             S_j q_j = p throughout D_j.       (2.1)

This proves X3 on the whole material, not just its trace. No first-kind
single-layer equation is inverted; no interior Dirichlet mode is deleted.

Let W_j equal U_j in G_j and zero in D_j. The zero own-wall trace makes W_j
globally H¹ locally. In a flattened smooth chart, the weak first derivative
of the zero extension equals the zero extension of the weak first derivative:
the boundary term is the trace, which is zero. These derivatives are L²;
a partition of unity gives the stated H¹ property. Weak Green identity,
whose fluid-domain boundary normal is -ν_j, gives

    L W_j=q_j δ_Γ_j,       W_j=p-S_jq_j on all R³.                       (2.2)

This is a mathematical zero extension, not a physical PDE through material.
The surface source in (2.2) remains present.

## 3. Every exact incoming channel and its sign

Let Y_lm be the complex spherical harmonics orthonormal for ordinary area
on S², l=0,1,... and -l≤m≤l. Write j_l,y_l,h_l=j_l+i y_l for the spherical
Bessel and outgoing Hankel functions. Their argument derivatives are denoted
by a prime. With W(f,g)=fg'-f'g, DLMF 10.50.1 gives

    W(j_l,y_l)=t^-2,                 W(j_l,h_l)=i t^-2.                 (3.1)

First keep the original origin. Outside a containing sphere, angular
projection of U_j gives

    u_j,lm(r)=a_lm j_l(kr)+b_j,lm h_l(kr).

The radial ODE and the outgoing condition give this form for each fixed
l,m. The incident plane expansion and the addition formula give

    a_lm=4π i^l conjugate(Y_lm(d)),
    Σ_m |a_lm|²=4π(2l+1).                                               (3.2)

There is no infinite-order limit in the following extraction: from (3.1),

    h_l(kR)u'_j,lm(R)-k h'_l(kR)u_j,lm(R)
         =a_lm k(h_l j'_l-h'_l j_l)(kR)
         =-i a_lm/(kR²).

Therefore

    a_lm=ikR²[h_l(kR)u'_j,lm(R)-k h'_l(kR)u_j,lm(R)].                   (3.3)

The b term cancels exactly. The radial ODE also shows that R² times the
Wronskian is independent of the chosen exterior radius. For the FF4
outgoing coefficient, h_l(kr)~(-i)^(l+1)exp(ikr)/(kr), so

    F_j,lm=(4π/k)(-i)^(l+1)b_j,lm.                                    (3.4)

At the center z selected in §1, put u_j,lm^z(r)=∫S² U_j(z+rω)conjugate(Y_lm(ω))dω.
The identical calculation has

    a_lm^z=4π i^l exp(ik d·z)conjugate(Y_lm(d)),
    F_j^z(θ)=exp(ik θ·z)F_j(θ).                                        (3.5)

The factor exp(ik d·z) is retained. The original physical plane has not
been renormalized; its incoming block norm is still (3.2).

## 4. Moving the extractor to BOTH complete original walls

Define the smooth test functions on each complete own exterior

    H_lm^z(y)=h_l(k|y-z|)conjugate(Y_lm((y-z)/|y-z|)),
    B_lm^z(y)=j_l(k|y-z|)conjugate(Y_lm((y-z)/|y-z|)).

The second is regular at z. The first is singular only at z, which is
strictly inside both original materials and outside both integration
domains. Define the complete source moments

    N_j,lm(z)=∫Γ_j H_lm^z q_j dS,       J_j,lm(z)=∫Γ_j B_lm^z q_j dS.    (4.1)

Use the bilinear Green identity (no complex conjugation of H_lm^z) in the
genuine domain B_R(z)\closure(D_j). Its outer boundary contributes
R²[h_l u'_j,lm^z-k h'_l u_j,lm^z]. Its entire inner boundary contributes
-∫Γ_j H_lm^z q_j: the domain normal is -ν_j and the total Dirichlet trace
is zero. There are no other boundary components to discard. Equation
(3.3) consequently gives

    ik N_j,lm(z)=a_lm^z.                                                (4.2)

The same computation for B_lm^z uses j_l h'_l-j'_l h_l=i/(kR)² and gives

    J_j,lm(z)=i b_j,lm^z/k,
    b_j,lm^z=-ik J_j,lm(z),
    F_j,lm^z=-4π(-i)^l J_j,lm(z).                                      (4.3)

These identities apply at every l,m and every chosen z in the common
material. Crucially, (4.2) holds for the two individual obstacles BEFORE
far-field equality is imposed. Thus

    N_1,lm(z)=N_2,lm(z),
    k² Σ_m|N_j,lm(z)|²/(2l+1)=4π                                      (4.4)

are already forced by the prescribed common incident wave. Equal full
far fields add exactly

    J_1,lm(z)=J_2,lm(z) for every l,m.                                  (4.5)

Completeness and (4.3) justify the equivalence of (4.5) with equal full
far fields. The common incoming moment is not controlled by its zero
difference. This is the first concrete failure of the proposed estimate.
It is stronger as a diagnosis than merely naming a continuation range:
it locates which full-wall identities carry only the already fixed source.

The test uses every own-fluid point inside the outer sphere, including
all hidden common-fluid regions. It never integrates only over E.

## 5. The full finite-degree incoming kernel cancels the common source

This computation makes all self- and cross-wall terms explicit. Set

    C_ij,l = k²/(2l+1) Σ_m N_i,lm(z) conjugate(N_j,lm(z)).

The spherical addition formula gives, at each fixed l,

    C_ij,l = k²/(4π) ∫Γ_i∫Γ_j q_i(y)conjugate(q_j(x))
       h_l(k|y-z|)conjugate(h_l(k|x-z|))
       P_l(((y-z)/|y-z|)·((x-z)/|x-z|)) dS_x dS_y.                     (5.1)

P_l is the Legendre polynomial. All kernels in (5.1) are smooth on the
two complete walls because z has positive distance from both. For rough
sources use tensor-product distributional duality. The sum over m is
finite, so no unjustified summation or limiting exchange occurs.

By (4.2), every one of C_11,l,C_12,l,C_21,l,C_22,l equals 4π. Hence the
signed two-wall quadratic form is

    C_11,l+C_22,l-C_12,l-C_21,l=4π+4π-4π-4π=0.                        (5.2)

This cancellation again holds without data matching. It cancels the
whole common incoming contribution. It gives no bound tending to zero
for either self block C_jj,l. Keeping only the self terms would delete
the cross terms that carry exactly the same source mass.

## 6. The outgoing positive kernel and the retained real-frequency defect

Let ρ=q_1δ_Γ_1-q_2δ_Γ_2, and let

    Q_j(θ)=∫Γ_j exp(-ik θ·y)q_j(y)dS_y,        F_j=-Q_j.

The last identity follows from (2.1) and the far field of Φ_k. Define the
full two-wall quadratic form

    E_ρ=Σ_i,j σ_i σ_j ∫Γ_i∫Γ_j conjugate(q_i(x))Φ_k(x-y)q_j(y)dS_y dS_x,
    σ_1=1, σ_2=-1.                                                    (6.1)

For smooth sources these are the displayed weakly singular integrals.
In the Sobolev spaces of §1 they are the source/trace dualities of the
global H¹ layer fields. This definition keeps coincident and intersecting
patches and does not multiply a rough trace by a wall-subset indicator.

The elementary angular integral gives

    Im Φ_k(x-y)=sin(k|x-y|)/(4π|x-y|)
        =k/(16π²) ∫S² exp(ik θ·(x-y))dθ.                              (6.2)

The real part of the kernel is real symmetric, so its quadratic form is
real. Applying (6.2) to all four terms in (6.1) proves

    Im E_ρ = k/(16π²)||Q_1-Q_2||²_L²(S²)
        = k/(16π²)[||Q_1||²+||Q_2||²-2 Re(Q_1,Q_2)].                  (6.3)

The apparent positive self energies cancel with both cross terms when
F_1=F_2. The kernel Im Φ is smooth even on the spatial diagonal; no
unpaid singular diagonal term can turn this zero into strict positivity.

Under matching, Rellich outside a containing sphere and interior
continuation inside E give U_1=U_2 on E. Put V=W_1-W_2. By (2.2), V is a
compactly supported H¹ function, LV=ρ, and Sρ=-V. Testing LV against its
own conjugate (with a compact cutoff equal to one near its support) gives

    E_ρ=∫R³ (|∇V|²-k²|V|²) dx,                                      (6.4)

which is real. This is a Helmholtz energy, not a positive norm. No
nonresonance or zero-kernel removal is available to change it into one.
For example, even for arbitrary compact smooth test functions the form
is not positive: if ψ≠0 and ψ_t(x)=ψ(x/t), its value is
t||∇ψ||²-k²t³||ψ||². This rejects positivity of the form by itself; it is
not a construction of an actual matching obstacle pair.

Using S_jq_j=p on its entire own wall in (6.1) also gives the exact formula

    E_ρ=∫Γ_1 conjugate(q_1) γ_Γ_1 W_2
             +∫Γ_2 conjugate(q_2) γ_Γ_2 W_1.                          (6.5)

The traces in (6.5) are well defined by global H¹. They vanish on original
wall patches in the other material and on patches with common fluid
collar in E. Traces facing a hidden common-fluid component are not set
to zero. If every such trace were zero, (6.4) would still be a zero
Helmholtz-energy identity at the retained real frequency, not V=0.

This second attempt gives only the full radiation-zero kernel and its
indefinite compact-field energy. It supplies no estimate for the common
incoming vector in (4.2).

## 7. Hidden fluid and all sources: exact accounting

Off the walls the compact difference has the following values:

    V=0                in D_1∩D_2;
    V=U_1              in G_1∩D_2;
    V=-U_2             in D_1∩G_2;
    V=U_1-U_2          in G_1∩G_2.

Only in the last line's unbounded component E is the value known to
vanish. Every bounded common-fluid component remains in that line with
its actual unknown difference. No finiteness of those components is used.
The global source is exactly ρ on the complete original walls; it has
no additional volume source and no invented zero trace on a hidden wall.

We did not select Ω_j=int(R³\E)∩G_j as a spectral domain and make no
claim here that it is smooth, has finitely many components, gives a
particular H¹_0 space, or supplies a compact spectral reduction. Whole
H² across the sources is not asserted. All possible real-frequency
layer and interior kernels remain in (2.1), (6.1), and (6.4).

## 8. Minimal logical regularity test and the first OPEN estimate

The plane p alone has analytic Cauchy data on every fixed sphere but
incoming coefficients (3.2), which are not square summable. The angular
density is the distribution δ_d, not an L² function. In fact its H^-1
spectral sum is

    Σ_l (2l+1)/(4π[1+l(l+1)]),

which diverges. This is a test of a proposed regularity inference only.
It introduces no pair, no new illumination data, and no physical target
counterexample.

The exact radial mechanism is also visible. For real t>0, h_l(t)≠0,
since simultaneous zeros of j_l,y_l would contradict their Wronskian.
Put λ_l^out(R)=k h'_l(kR)/h_l(kR). Then

    u'_lm(R)-λ_l^out(R)u_lm(R)=-i a_lm/(kR² h_l(kR)).                  (8.1)

At fixed kR, |h_l(kR)| grows faster than every power of l (DLMF
10.19.2 with the definition 10.47.5). Thus a smooth, extremely small
outer residual is compatible with the full unit-plane incoming atom.
Ordinary fixed-radius Sobolev smoothness does not control the inverse
multiplier in (8.1). Neither smooth physical wall sources nor the
finite-degree cancellation (5.2) remedies that problem.

The screened endpoint is the following, not an established lemma:

    For every fixed k,d and every distinct original CB pair in the X
    scope of §1, if its actual complete FF4 far fields agree, then for
    every z in D_1∩D_2 its complete physical sources satisfy

        k² Σ_m |N_1,lm(z)|²/(2l+1) -> 0 as l->infinity.                (K_X)

It would contradict (4.4). This is presently only the required source
estimate, not an independent reduction of uniqueness. One quantitative
way to pay it would be a new two-wall bound by ε_l times the full source
norm squared, with ε_l->0, on the exact radiation-zero source class while
preserving (2.1). The calculations above provide NO such ε_l and no
theorem controlling the inverse multiplier in (8.1) on that class.

In particular the available second-wall operations either subtract two
identical incoming vectors, or square the already zero outgoing
difference. Neither is an estimate of the surviving common incoming
vector. Defining its continuation range and declaring the plane outside
it would leave precisely the same OPEN arrow.

## 9. Comparison with the accepted limitations and gate judgment

The actual readbacks of e134fee5ad2d6fa8, 9f9202935386ed39, and
f240adcc527d81d1 retain their exact all-leading-order hypotheses. Their
full proofs and source addenda were read. The orthogonal zero-twist
compatible branch survives; the planar third-angle results require
their explicit alignment, potential, period, or sign conditions. No
buried finite-boundary-order lemma is imported as though the accepted
statement were a universal local phase-rank theorem.

The supplied local Bessel field J_n(κr)exp(inφ)sin(βz), κ²+β²=k²,
passes all local orthogonal compatibility conditions while its two real
phases are independent. This audit does not extend that diagnostic into
a physical construction; it addresses the global fixed source instead.

Fact 4438cebb4584682f concerns conditionally positive angular polynomial
functionals. Its full statement/proof were read. It does not give the
channel estimate (K_X); its negative-atom conclusion cannot be inverted
into a no-atom theorem. The detector sign is read as L(P_N) tending to
negative mass in the stated bounded case.

Fact 2abf707933a28273 was also read with its complete proof and source
addenda. Its nonzero η_d=T*δ_d survives in the actual corrected zero
space and prevents source-preserving strict-coercivity projection. We
do not identify η_d with the physical q_j and perform no such projection.
Equations (6.3)–(6.5) exhibit the corresponding immediate danger here:
discarding a radiation-zero source or the cross terms would discard the
configuration that the estimate is meant to test.

Judgment: NO_MATURE_BRIDGE. The direct source moments and complete kernel
checks are finished; no new carrying two-wall estimate was derived.
The general N/X/CB/SC target remains UNRESOLVED. No new fact, verification,
independent final review, formalization, or physical counterpair is claimed.
The next smallest mathematical requirement is a concrete full-source
kernel identity or estimate that bounds the common N vector rather than
its zero difference and that survives the retained real-frequency kernel.
This requirement is a condition for a future separately authorized task,
not an automatic continuation of this bounded gate.
