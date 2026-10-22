# Two-dimensional test of the new inference

Status: UNVERIFIED AUTHOR LOGICAL TEST. This constructs NO obstacles, shell, wall densities, physical counterpair, donor, radius, or mode family. It tests only the proposed implication from finite-dimensional entire incidence, its real form and exact conjugation defect, the radiation Gramian, and the resummed detector identities. Actual complete-wall PDE compatibility is NOT realized or asserted. The general uniqueness conjecture and a possible additional two-wall estimate are not refuted.

## Exact objects at the original arbitrary k,d

Fix any k>0 and d∈S². Set c=k/(16π²), β=6π/k, τ=d·x, t=d·ω, and

    j(x)=(1/(4π))∫_(S²)exp(ikω·x)dω
        =sin(k|x|)/(k|x|),

with value 1 at x=0. The integral defines the entire extension. Let V_R=R² and V=C². Define real linear functionals on entire Helmholtz fields by

    λ_1(h)=(β/k)∂_d h(0),    λ_2(h)=-βh(0).

These are purely algebraic sampling functionals, NOT normal traces or wall integrals. Put

    Q_1(ω)=λ_1(exp(-ikω·x))=-iβt,
    Q_2(ω)=λ_2(exp(-ikω·x))=-β,
    H_j(x)=c∫_(S²)exp(ikω·x)Q_j(ω)dω.

Since 4πcβ=3/2, these real entire fields are

    H_1=-(3/(2k))∂_d j,    H_2=-(3/2)j.

Define an incidence map P:V→entire Helmholtz fields by its two columns

    P_1=cos(kτ)+H_2+iH_1,
    P_2=sin(kτ)-H_1+iH_2.                               (17)

Both real parts and both imaginary parts are entire. Thus the real entire-admissible space is all V_R, and its complexification is all V. The map P is injective. Indeed, along x=rd both H_j are O(1/r); a vanishing combination z_1P_1+z_2P_2 would have leading term z_1 cos(kr)+z_2 sin(kr). Evaluating at r=2πn/k and r=(π/2+2πn)/k and letting n increase proves z_1=z_2=0.

Writing H_z=z_1H_1+z_2H_2, the exact defect is

    P(conjugate(z))=conjugate(Pz)+2iH_(conjugate(z)).    (18)

The coefficient-conjugation map is an involution. But H(V)∩P(V)={0}: the same two sequences force the coefficients of a member of P(V) equaling a combination of H_1,H_2 to vanish. Also H_1 and H_2 are independent, because H_1 is odd in τ and nonzero, while H_2 is even and nonzero. Thus the defect modulo I=P(V) has its full rank two. In particular no nonzero correction H_z belongs separately to I.

The distinguished vector z_*=(1,i) has exactly

    Pz_*=exp(ikd·x),                                    (19)

with coefficient one. No normalization of the prescribed plane has changed.

## All matrix pairings and positive radiation Gramian

For a sphere polynomial f, D=-i∇/k, define

    X(f)_ij=λ_i(f(D)P_j),
    G(f)_ij=c∫_(S²)f(ω)conjugate(Q_i(ω))Q_j(ω)dω,
    C(f)=[X(f)-X(conjugate(f))^*]/(2i),
    L(f)=G(f)-C(f).

Reality of λ_i gives λ_i(exp(ikω·x))=conjugate(Q_i(ω)). Hence

    λ_i(f(D)H_j)=G(f)_ij.

Every sine-kernel/Gram relation in the actual matrix derivation therefore holds here, as does its exact finite binomial resummation, applied to entire P_j. To check even the normalization C(1)=G(1), write J_0=[[0,-1],[1,0]], a=f(d), b=f(-d). For real f put

    Ξ(f)=(β/2)[[i(a-b), a+b],[-(a+b), i(a-b)]].

Directly differentiating cos and sin in (17) gives

    X(f)=Ξ(f)+G(f)J_0+iG(f),
    C(f)=G(f)-iΞ(f)+(G(f)J_0+J_0G(f))/(2i).             (20)

At f=1, sphere averages of t and t² are 0 and 1/3, so

    G(1)=(β/2)diag(1,3),
    Ξ(1)=[[0,β],[-β,0]],
    G(1)J_0+J_0G(1)=2βJ_0.

The last two terms of (20) cancel. Thus C(1)=G(1), L(1)=0 as full matrices, and G(1) is POSITIVE DEFINITE. This test does not exploit a null radiation direction.

With P_N^ε as in the actual derivation, Q_j(-ω)=conjugate(Q_j(ω)) and reality of Re P_j give exactly

    C_N^++conjugate(C_N^-)=2G_N^+.

For explicit finite-N entries, let

    m_0=1/(N+1),
    m_1=2/(N+2)-1/(N+1),
    m_2=4/(N+3)-4/(N+2)+1/(N+1).

Then for every N≥0,

    G_N^+=(3β/2)[[m_2,-im_1],[im_1,m_0]].               (21)

For N≥1, insert a=1,b=0 and this matrix into (20) to obtain every entry of C_N^+; for N=0 use a=b=1. This is an exact integrated matrix with no truncated angular tail. In particular G_N^+→0. All conjugate and transpose terms in (20) are retained.

## CPP with a positive D_L does not yield a separator

For z_*=(1,i), its radiation is

    Q_*(ω)=-iβ(1+t),
    M_*=c∫|Q_*|²=2β.

The conjugate-linear combination of λ_i is λ_1-iλ_2, and

    (λ_1-iλ_2)(p_d)=2iβ.

Consequently X_*(f)=2iβ f(d), C_*(f)=2β f(d), and

    L_*(f)=cβ²∫_(S²)f(ω)(1+t)²dω-2β f(d).             (22)

This functional is Hermitian, vanishes on 1, and is strictly positive on |R|² for every nonzero sphere polynomial R with R(d)=0. The density (1+t)² is positive except at one point, so no such polynomial has zero integral.

The consumer parameter is strictly positive:

    D_*=L_*(1-t)=β>0.

To verify all detector values without a limit interchange, put s=(1+t)/2. Area integration is 4πds and (1+t)²=4s². Thus

    G_*(P_N^+)=6β/(N+3),
    C_*(P_N^+)=2β,
    L_*(P_N^+)=-2βN/(N+3),    N≥0.                     (23)

In particular L_*(P_N^+)≤-D_*/2 for N≥1, it never exceeds -D_*/4, and it tends to -2β rather than zero. The conjugate coefficient vector has the opposite signed measure at -d exactly as in (15) of the source audit.

## Tested implication and exact scope

The following algebraic inference is refuted by (17)–(23): a finite-dimensional real entire-admissible space with injective incidence, exact conjugation/radiation defect, positive definite full radiation Gramian, C(1)=G(1), and all resummed conjugate detector identities cannot contain a coefficient-one plane satisfying CPP with D_L>0 unless its detectors decay or separate at finite N.

All those algebraic assumptions hold and neither conclusion does. The genuinely missing hypothesis is an additional restriction imposed by the two ACTUAL complete walls on the cosine transfer. The functionals λ_i are evaluations/derivatives at a point, not smooth material-wall eigentraces. There is no claim of zero walls, shell spectrum, material connectivity, an outgoing exterior realization, or an actual pair. This is therefore a minimal two-dimensional logical test of the proposed NEW inference, not a counterexample to any geometry-sensitive uniqueness statement.

This test is distinct from the previous artificial separated-density example: it is specifically a real, entire, two-dimensional incidence space with its nonzero quotient defect, positive definite radiation Gramian, full polarized matrices, and all finite detector values. It supplies no physical construction route and does not authorize one.
