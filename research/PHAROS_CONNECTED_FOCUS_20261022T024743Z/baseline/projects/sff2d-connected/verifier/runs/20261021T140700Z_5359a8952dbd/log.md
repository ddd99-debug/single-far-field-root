started_at_utc: 2026-10-21T14:07:00.612709+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15ec9-6e37-7bd0-95e2-609896171ca0
--------
user
Run_id: 20261021T140700Z_5359a8952dbd. Statement: Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.. Proof:
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)

### B. The exact external current input and its scope

Only two fixed planar bodies are used. For a fixed smooth strictly
convex body B with everywhere positive curvature, let (q_B(κ,α,x))
be the actual outgoing Dirichlet total-field normal derivative for
the coefficient-one plane wave (e^{i\kappa\alpha\cdot x}), and put

    V_B(κ,α,x)=κ^(-1) exp(-iκα·x) q_B(κ,α,x).

The source result used is Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1 (2.12), in its incidence-direction-explicit form; the
published source is *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*,
Numer. Math. 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
Theorem 2.1 and Corollary 2.1. Its global planar extension and illuminated
normalization are read in Domínguez--Graham--Smyshlyaev, *A hybrid
numerical-asymptotic boundary integral method for high-frequency acoustic
scattering*, Numer. Math. 106 (2007), 471--510, DOI
10.1007/s00211-007-0071-4, Theorem 5.1, Corollary 5.3, and the full proof
on pp.493--498, in particular (5.13)--(5.15).

The complete portion used, in the preceding normalization, is the following
conservative form of the planar expansion. For nonnegative integers P,Q,m,
and κ>=1,

    V_B = Σ_(p=0)^P Σ_(q=0)^Q
        κ^(-1/3-2p/3-q) b_pq(α,x) Ψ^(p)(κ^(1/3)Z(α,x))
        + R_PQ,
    |∂_s^m R_PQ| <= C_PQm (1+κ)^[-μ_PQ+m/3],
    μ_PQ=min{2(P+1)/3,Q+1}.                              (11)

Here s is arclength on the fixed B. Constants are uniform in α and x;
the coefficients are smooth on this compact parameter set. This is the
normalized remainder in DGS07 Corollary 5.3 (5.7)--(5.8). ER06 Theorem
2.1 retains α explicitly in b_pq, Z and the current remainder, with
constants independent of α. Its stronger printed remainder is not needed
here. ER09 Theorem 2.1, Corollary 2.1 and Remark 2.1 give a published
symbol formulation consistent with the weaker bound (11).

The planar global extension in DGS07 is a matching construction, not
an extra shape theorem. On the illuminated overlap it imposes (5.15),
beginning with d_0=a_0 b_00 Z and d_0=2iα·ν, and then uses smooth
cutoffs. On a fixed body the overlaps can be chosen in normal angle
relative to α. They stay a fixed distance from glancing, so Z stays
bounded away from zero there; compactness of α in S^1 bounds the
smooth coefficients and the divisions in that matching construction.
In deep shadow any smooth continuation of the coefficients is allowed,
since the exact current and the Airy terms have arbitrary algebraic
decay on compact shadow subsets. These are the incidence-uniform
fixed-body estimates stated by ER06, read with the published planar
extension and the positive-curvature assumption of ER09.

The function Z has simple
zeros at the two glancing points, is positive on α·ν<0 and negative
on α·ν>0. The entire function Ψ has a differentiable asymptotic
expansion (a_0 z+a_1z^{-2}+a_2z^{-5}+\cdots) at positive infinity,
with (a_0\ne0), and decays faster than any power with its derivatives
at negative infinity. The exact leading illuminated coefficient is
2iα·ν. Thus (a_0b_{00}Z=2i\alpha\cdot\nu) on the illuminated
side. On fixed compact illuminated subsets the expansion is a classical
inverse-κ expansion with all fixed arclength derivatives, starting with
2iα·ν. On fixed compact shadow subsets it is smaller than every
power of κ, again with all fixed arclength derivatives.

The preprint discusses a simple integral equation away from its interior
resonances. That is not a physical hypothesis here: ER09 pp.277--278
defines the actual exterior field and provides the combined-field
equation (2.6); the asymptotic source comes from the exterior Dirichlet
construction. The outward normal, incident coefficient and dimension
therefore agree with those in the statement for every positive κ.

No assertion of uniformity over changing shapes is imported. Rotations
and scales are reduced exactly to α and κ on B_+ or B_-.
No exponentially relative shadow remainder, source-distance limit or
shape derivative of a remainder is used.

### C. Integrated force error is smaller than the uniform current error

Let (V_0=2i\min(\alpha\cdot\nu,0)), and let (r(x)) be arclength
distance to the nearer glancing point on the fixed body. The simple
zeros of Z and its smooth dependence on α imply, in fixed glancing
charts, (|Z|\asymp r) uniformly in α. Off these charts both distances
are bounded below. The positive-end expansion of Ψ and its negative
decay give, for real z,

    |Ψ(z)-a_0 max(z,0)| <= C(1+|z|)^(-2).

Take P=1,Q=0 in the already normalized formula (11). It reads

    V_B=κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
         +κ^(-1)b_10 Ψ'(κ^(1/3)Z)+R_10,
    |∂_s^m R_10|<=C_m κ^(-1+m/3).

The p=1 term is O(κ^(-1)) because Ψ' is bounded on the real axis;
the retained remainder is also O(κ^(-1)). No O(κ^(-4/3)) remainder
is needed. Subtracting the leading illuminated term a_0b_00 Z and
using the displayed bound on Ψ gives

    |V_B-V_0| <= C[κ^(-1)
          + κ^(-1/3)(1+κ^(1/3)r)^(-2)].                 (12)

This also follows from DGS07 by retaining its p=1 term; it does not
mistake that paper's coarser P=Q=0 remainder for an O(κ^(-1)) bound.

On either side of glancing (|V_0|\le Cr). With (R=V_B-V_0),

    ||V_B|^2-|V_0|^2| <= 2|V_0||R|+|R|^2.

The κ^(-1) contribution integrates to O(κ^(-1)). The only logarithmic
term is bounded by a constant times

    κ^(-1/3) ∫_0^c r(1+κ^(1/3)r)^(-2) dr
      =κ^(-1) ∫_0^(cκ^(1/3)) u(1+u)^(-2) du
      <= C log(2+κ)/κ.

The square term integrates to O(κ^(-1)), since

    κ^(-2/3) ∫_0^c(1+κ^(1/3)r)^(-4)dr <= Cκ^(-1).

It follows that

    ∫_(∂B) ||V_B|^2-4 min(α·ν,0)^2| ds
       <= C log(2+κ)/κ.                                (13)

In particular multiplication by either bounded component of ν preserves
this error. These are trace-pressure errors; they contain no discarded
real-phase oscillatory term, because tr(QQ^T)=|q|^2 exactly.

### D. Complex backscatter, including its phase and remainder

The same expansion gives

    ||V_B||_∞+||∂_s V_B||_∞ <= C,
    ||∂_s^2 V_B||_∞ <= Cκ^(1/3).                      (14)

For example twice differentiating κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
gives terms bounded by C, C, and Cκ^(1/3), using
|Ψ(z)|<=C(1+|z|), |Ψ'(z)|<=C and |Ψ''(z)|<=C.
The p=1 term and R_10 have smaller second-derivative bounds. The
zero and first derivatives are bounded by C. Smooth bounded changes
between arclength and normal angle preserve these estimates.

Let F_B(v;α,κ) denote the far field at observation direction v for the
actual total field on B at frequency κ and incident direction α.
The outgoing kernel is Φ_κ(y,x)=(i/4)H_0^(1)(κ|y-x|).
Its large-|y| expansion is

    Φ_κ(rv,x)=c_κ r^(-1/2) exp(iκr) exp(-iκv·x)+O(r^(-3/2)).

Green's formula for the exterior total field, with zero boundary trace
and the material-to-fluid normal, gives the scattered field
minus the single-layer potential of q_B. Thus the exact
two-dimensional far-field representation, in the convention
(F=\lim_{r\to\infty}\sqrt r e^{-i\kappa r}s(r\theta)), is

    F_B(-α;α,κ)
      =-c_κ κ ∫_(∂B) exp(2iκα·x)V_B ds,
    c_κ=exp(iπ/4)/sqrt(8πκ).                       (15)

There are precisely two stationary points of α·x on a positive-curvature
convex wall. Choose smooth cutoffs about the front and back with fixed
normal-angle widths, uniformly in α. The back is in fixed deep shadow,
so its integral is O(κ^(-N)) for arbitrary N. At the front (x_f),
the phase has second arclength derivative 1/ρ_f>0, and the illuminated
expansion gives

    ∫_front exp(2iκα·x)V_B ds
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.
Its second u derivative is O(K^(1/3)). The other factors have uniformly
bounded C^1 norms for (0\le t_0\le T, |a|=1). One integration by
parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
Thus γ_(j,±)=m_(j,±)/2 is the limit in (8).

The entire Ψ is not identically zero because its positive-end leading
coefficient a_0 is nonzero. Since b and z are nonzero, A_(j,±) cannot
vanish on an interval. A nonnegative smooth nonzero χ is positive on
some interval, so the integral (24) is strictly positive. The exponential
weight is uniformly bounded above and below on the fixed support for
the compact (t_0,a) parameter set. It follows that m has a positive
minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
the uniform smallest-eigenvalue lower bound in (8), completing the proof.

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json.
codex
I’ll use the sequential-verification, reference-checking, and report-synthesis skills to check the proof and its sources, then write the verdict JSON to the requested path.
exec
/bin/bash -lc "pwd && rg --files -g 'AGENTS.md' -g 'SKILL.md' .agents /home/ddd/src/Pharos/agents/skills/verify /home/ddd/src/Pharos/runtime/projects/sff2d-connected 2>/dev/null" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/history-preservation-20261021/archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat ../fact_graph/facts/f6548348a72fbee7.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f6548348a72fbee7
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "local-R017-P002", "authors": ["Rethlas R017 P002 author"], "title": "P002 — spatial exponential conjugation on the actual two-wall field", "year": 2026, "cited_for": "Historical provenance of matched finite-weight pressure and outer nonzero-trace terms, reconstructed in full here; no arXiv identifier or native predecessor.", "paper_id": "local-R017-P002", "sha256": "3ea27cdb59c6107c66af1f783d04c115a148f521a9918a823c9d89416e5e2e9c", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/P_002/P002/PERSONAL_DERIVATION.md", "theorem_id": "Sections 3-4"}, {"key": "local-R017-MAIN003", "authors": ["Rethlas R017 MAIN003 author"], "title": "R017 MAIN003 — actual-source adjudication after the nonleading challenge", "year": 2026, "cited_for": "Historical full actual-source mismatch correction; present proof derives its stress formulation rather than relying on author status.", "paper_id": "local-R017-MAIN003", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md", "theorem_id": "Section 3, equations (3.6)-(3.8)"}, {"key": "local-R001-FULL-SOURCE", "authors": ["Rethlas CB2D R001 main author"], "title": "二维完整原源的平移—旋转辐射矩阵严格性", "year": 2026, "cited_for": "Historical source/force normalization, independently recomputed in the submitted proof for F_new=c_k F_old.", "paper_id": "local-R001-FULL-SOURCE", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/input/references/R001_FULL_SOURCE.md", "theorem_id": "二维完整源常数、光学定理与前向费用"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^2. Let D and Omega be nonempty bounded connected open subsets of R^2 with C-infinity one-sided embedded boundaries, connected complete boundaries and connected complete exteriors. Assume closure(D) is contained in Omega. Set Gamma=boundary(D), Sigma=boundary(Omega), and A=Omega\closure(D). For j in {D,Omega}, let U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: (Delta+k^2)U_j=0 in G_j=R^2\closure(j), U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld condition. The two problems use the same coefficient-one incident plane wave. Let nu_j point from j into G_j, let q_j=partial_nu_j U_j, and let Q_j=(Re q_j,Im q_j)^T. Let

    F_j(theta)=lim_(r->infinity) sqrt(r) exp(-ikr) s_j(r theta),
    c_k=exp(i*pi/4)/sqrt(8*pi*k),
    M_j=int_(S^1) (d-theta)|F_j(theta)|^2 dtheta.

The measure dtheta is ordinary angular arclength. For each real tau and a in S^1 define the real symmetric matrix

    P_j(tau,a)=int_(boundary j) exp(2tau a.x)(a.nu_j)Q_j Q_j^T ds,
    DeltaP(tau,a)=P_Omega(tau,a)-P_D(tau,a).

Allowing negative tau here only extends the mathematical weight; it changes no physical field. For a real symmetric 2 by 2 matrix B define

    tr(B)=B_11+B_22,
    chi(B)=B_11-B_22+2i B_12.

Let H=(Re U_D,Im U_D)^T on closure(A). On Sigma choose either smooth unit tangent ell and the corresponding arclength derivative partial_s, and put

    T=H|Sigma, N=partial_nu_Omega H|Sigma,
    Q=Q_Omega, S=partial_s T,
    xi=a.x, alpha=a.nu_Omega, beta=a.ell.

For this a set

    S_a=2(partial_a H)(partial_a H)^T
          -sum_(m=1)^2 (partial_(x_m)H)(partial_(x_m)H)^T+k^2 HH^T  on A,
    E_a=alpha(NN^T-QQ^T-SS^T+k^2 TT^T)+beta(NS^T+SN^T)  on Sigma.

Reversing ell changes both beta and S, so E_a does not depend on that choice. Matrix integrals below are entrywise. Write B positive definite (respectively semidefinite) if b^T B b>0 (respectively >=0) for every nonzero real b.

Then the following exact reduction holds.

1. The complete zero-weight matrix has the two encodings

       tr P_j(0,a)=-2k^2 a.M_j,
       chi P_j(0,a)=-2ik(a.d) F_j(-d)/c_k.                 (1)

   Consequently the condition

       DeltaP(0,a)=0 for every a in S^1                 (Z)

   is equivalent to the following four real scalar equalities:

       F_Omega(-d)=F_D(-d),    M_Omega=M_D.              (2)

   It is also equivalent to DeltaP(0,e_1)=DeltaP(0,e_2)=0 for the two standard coordinate unit vectors. No assertion of compatibility or incompatibility of (2) with strict nesting is included.

2. For every real tau, with no condition (Z),

       DeltaP(tau,a)=2tau int_A exp(2tau xi) S_a dx
                       -int_Sigma exp(2tau xi) E_a ds. (3)

   In particular, DeltaP(0,a)=-int_Sigma E_a ds. Under (Z), for every nonzero real tau,

       DeltaP(tau,a)/(2tau)
          =int_A exp(2tau xi) S_a dx
             -int_Sigma rho_tau(xi) E_a ds,             (4)
       rho_tau(t)=(exp(2tau t)-1)/(2tau).

   Thus under (Z), positive definiteness at a specified tau>0 is exactly positive definiteness of the right-hand side of (4), with the actual traces T,N,Q,S retained.

3. Define the first pressure-moment matrix

       K(a)=int_Sigma (a.x)(a.nu_Omega)Q_Omega Q_Omega^T ds
                 -int_Gamma (a.x)(a.nu_D)Q_D Q_D^T ds. (5)

   Its exact bulk and boundary expression, even without (Z), is

       K(a)=int_A S_a dx-int_Sigma xi E_a ds.           (6)

   Under (Z),

       DeltaP(tau,a)=2tau K(a)+O(tau^2)                 (7)

   in matrix operator norm as tau tends to zero. For each fixed a put m(a)=tr K(a) and z(a)=chi K(a). The eigenvalues of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. Therefore:

   - if DeltaP(tau,a) is positive definite for every tau>0, then m(a)>=|z(a)|;
   - if m(a)>|z(a)|, then DeltaP(tau,a) is positive definite for all sufficiently small tau>0;
   - if m(a)<|z(a)|, there is one nonzero real phase vector b for which b^T DeltaP(tau,a)b<0 for all sufficiently small tau>0.

   The first case gives only a necessary condition. Under (Z) adding any real constant to xi in (5) does not change K(a).

4. The stronger condition T=0 on the entire Sigma gives

       DeltaP(tau,a)=4tau int_A
          partial_a(exp(tau a.x)H)
          partial_a(exp(tau a.x)H)^T dx,
          tau>0, a in S^1,                              (8)

   and this matrix is positive definite. Condition (Z) alone is used only to cancel int_Sigma E_a in (4); no conclusion T=0 or sign for the remaining spatial moment is asserted.

These statements retain all physical source modes and require no spectral multiplicity, nonresonance, convexity, source nonvanishing at points, or equality of the full far fields.

## proof
### A. Complete outgoing Green pairings and the four zero-weight observables

We first compute in the stated far-field convention, for one of the two actual obstacles, denoted j. Its material normal is nu and its source is q. The outgoing fundamental solution is

    Phi_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Delta_x+k^2)Phi_k(x,y)=-delta_y(x).

Its large-distance expansion for y in a fixed compact set is

    Phi_k(r theta,y)=c_k r^(-1/2)exp(ikr)exp(-ik theta.y)+O(r^(-3/2)),

with differentiated expansions uniform in theta and y on the compact source wall. The exterior Green representation for a smooth outgoing solution z with boundary value f=z|boundary(j) and material-normal derivative g=partial_nu z is

    z(x)=int_(boundary j)[f(y)partial_(nu_y)Phi_k(x,y)-Phi_k(x,y)g(y)]ds_y.

This follows by Green's second identity between the material wall and a large circle, with the small circle around x retained to use the sign (Delta+k^2)Phi=-delta. The outer-circle terms cancel for two outgoing functions as its radius tends to infinity. Hence if H_z is the far field of z,

    H_z(theta)/c_k=int_(boundary j)
            [-ik(theta.nu)f-g]exp(-ik theta.y)ds_y.      (9)

For the actual field, the same representation and the interior Green identity for the entire plane p give U_j=p-int Phi_k q, and consequently

    F_j(theta)/c_k=-int_(boundary j)exp(-ik theta.y)q(y)ds_y.

The compact-wall representations justify the outgoing field expansions and their first derivatives used below. They involve the complete density, without an angular truncation.

At the material wall the scattered field s_j has value -p. Apply Green's identity to z and s_j, both outgoing. The boundary pairing equals the pairing on a large circle with outward radial normal. On that circle the leading terms in z partial_r s_j-s_j partial_r z cancel. The remainders are O(r^(-2)) before arclength integration, and their integrals tend to zero. Thus

    int_(boundary j)(f partial_nu s_j-s_j g)ds=0.

Using s_j=-p and q=partial_nu p+partial_nu s_j, we obtain

    int f q=int(f partial_nu p-p g)=H_z(-d)/c_k.        (10)

The last equality is (9) at theta=-d.

For the pairing with conjugate(s_j), the large-circle integral instead has limit

    lim_(R->infinity) int_(|x|=R)
           [z partial_r conjugate(s_j)-conjugate(s_j)partial_r z]ds
        =-2ik int_(S^1) H_z(theta)conjugate(F_j(theta))dtheta.

Indeed the two differentiated leading factors are -ik and +ik, the product of the two r^(-1/2) amplitudes cancels the arclength factor R, and the integrated remainders tend to zero. Green's identity on the exterior truncation has inner normal -nu, so the material-normal pairing equals this circle limit. Since conjugate(s_j)=-conjugate(p) at the material wall, (9) at theta=d then gives

    int f conjugate(q)=H_z(d)/c_k
                 -2ik int_(S^1)H_z conjugate(F_j).      (11)

Every integral without an indicated boundary in (10)-(11) is over boundary(j). This calculation fixes the normalization and both signs directly.

For a real unit a, use the outgoing field

    z=(partial_a-ik(a.d))s_j
      =(partial_a-ik(a.d))U_j.

The second equality holds because this differential operator annihilates the original p. On the material wall U_j=0 and its tangential derivative is zero, so f=(a.nu)q. Differentiating the complete compact-source representation at infinity shows

    H_z(theta)=ik(a.(theta-d))F_j(theta).

Substituting this expression in (11) gives

    int_(boundary j)(a.nu)|q|^2 ds
        =2k^2 int_(S^1)(a.(theta-d))|F_j(theta)|^2dtheta
        =-2k^2 a.M_j.

Substituting it in (10) gives

    int_(boundary j)(a.nu)q^2 ds=-2ik(a.d)F_j(-d)/c_k.

The trace of Q_j Q_j^T is |q|^2, and its chi-encoding is q^2. This proves (1).

For any real symmetric B, direct solution for its three entries gives

    B=(1/2)[[tr(B)+Re chi(B), Im chi(B)],
             [Im chi(B), tr(B)-Re chi(B)]].             (12)

Consequently B=0 if and only if both encodings vanish. From equality of the traces for all a we get M_Omega=M_D. Taking a=d in equality of chi gives F_Omega(-d)=F_D(-d), because k and c_k are nonzero. Conversely (2) makes both encodings of DeltaP(0,a) zero for every a. Finally P_j(0,a) is linear in the two components of a, so the two coordinate directions are equivalent to all directions. This proves part 1.

### B. The actual mismatch stress and its centered exponential moment

Fix a real column vector b=(b_1,b_2)^T and put h=b^T H on A. It solves (Delta+k^2)h=0. Write t=b^T T, n=b^T N, q=b^T Q, and s=b^T S on Sigma. These are real scalar functions. This use of real phases makes no outgoing assertion about h by itself.

Define a two by two tensor in the spatial coordinate indices i,j by

    sigma_ij(h)=2(partial_i h)(partial_j h)
                   -delta_ij(|grad h|^2-k^2 h^2).

Here delta_ij is the Kronecker symbol. Differentiating and summing over i yields

    sum_i partial_i sigma_ij(h)
       =2(Delta h)(partial_j h)
           +2 sum_i(partial_i h)(partial_i partial_j h)
           -2 sum_i(partial_i h)(partial_j partial_i h)
           +2k^2 h(partial_j h)=0.                     (13)

For a constant unit a and an outward domain normal n_A, its traction contracted with a is

    a.sigma(h)n_A
       =2(partial_a h)(partial_(n_A)h)
              -(a.n_A)(|grad h|^2-k^2 h^2).             (14)

The boundary of A has n_A=-nu_D on Gamma and n_A=nu_Omega on Sigma. At Gamma the Dirichlet value h is zero and its tangential derivative is zero, so (14) is

    -(a.nu_D)(b^T Q_D)^2.

At Sigma, grad h=nu_Omega n+ell s and partial_a h=alpha n+beta s. Substitution in (14) gives

    alpha(n^2-s^2+k^2t^2)+2beta n s
       =alpha q^2+b^T E_a b.                           (15)

This explains all terms in E_a, including the actual normal difference, the tangential derivative, and their cross products. In particular n-q is the real phase of the actual normal difference, rather than a freely prescribed density.

Apply the divergence theorem to the vector with components

    exp(2tau a.x) sum_j sigma_ij(h)a_j.

Using (13), its divergence is

    2tau exp(2tau a.x) sum_(i,j) a_i sigma_ij(h)a_j
       =2tau exp(2tau a.x)[2(partial_a h)^2-|grad h|^2+k^2h^2]
       =2tau exp(2tau a.x)b^T S_a b.

The two boundary expressions were computed in (15) and at Gamma. The resulting equality is

    b^T DeltaP(tau,a)b+int_Sigma exp(2tau xi)b^T E_a b ds
       =2tau int_A exp(2tau xi)b^T S_a b dx.

It holds for every real b. Every matrix in this identity is symmetric, and a symmetric matrix with zero quadratic form for every b has zero entries (test the two coordinate vectors and their sum). Therefore (3) holds as a matrix identity for every real tau, including zero. Under (Z), its zero value says int_Sigma E_a=0. Subtract that integral in (3), divide by 2tau, and obtain (4). No exterior limit or weighted outgoing cap occurs in this bounded-domain argument.

For specificity about the physical mismatch, let T_c=U_D|Sigma and let z=U_D-U_Omega on G_Omega. Its incident parts cancel, so z is outgoing; z|Sigma=T_c and partial_nu_Omega z=partial_nu_Omega U_D-q_Omega. If Lambda_out denotes the exterior Dirichlet-to-Neumann map for this actual outer obstacle and the same k, then the latter complex normal difference is Lambda_out T_c. Thus the vectors N-Q in E_a retain precisely the physical response to T_c. No interior inverse or nonresonance is used.

### C. The first moment and the small-weight criterion

Use the same divergence-free stress (13) with the weight xi=a.x, whose gradient is a, instead of the exponential weight. Its volume integral is int_A b^T S_a b. Its two boundary terms are b^T K(a)b+int_Sigma xi b^T E_a b. Polarization gives (6).

All walls and closure(A) are compact and all integrands are smooth. The exponential series therefore converges absolutely and uniformly for tau in any bounded complex disk, after multiplication by each matrix entry. Termwise integration in the defining wall formula is justified. In particular

    DeltaP(tau,a)=DeltaP(0,a)+2tau K(a)+O(tau^2).

For example, let L bound |a.x| on the two walls. The scalar remainder bound

    |exp(2tau a.x)-1-2tau(a.x)|
        <=2tau^2 L^2 exp(2|tau|L)

and the finite integrals of |q_D|^2 and |q_Omega|^2 bound the matrix operator norm of the integrated remainder. This proves (7) under (Z). Formula (6) also follows as the limit of (4), since rho_tau(xi) tends uniformly to xi.

Equation (12) shows that the characteristic roots of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. If DeltaP(tau,a) is positive definite for every positive tau, the norm limit DeltaP(tau,a)/(2tau)->K(a) has nonnegative quadratic form on every real b. Thus the smaller eigenvalue is nonnegative, which is m(a)>=|z(a)|. If the smaller eigenvalue is strictly positive, the norm estimate in (7) shows that DeltaP(tau,a)/(2tau) retains a strictly positive smaller eigenvalue for sufficiently small positive tau. If the smaller eigenvalue is negative, choose a real unit eigenvector b of K(a) for that eigenvalue. Equation (7), divided by 2tau, makes b^T DeltaP(tau,a)b negative for all sufficiently small positive tau. These prove the three alternatives. Replacing xi by xi+c in (5) adds c DeltaP(0,a), proving the final assertion of part 3.

### D. Exactly where the stronger matched-trace identity enters

Suppose T=0 on all of Sigma. The outgoing difference z=U_D-U_Omega in G_Omega has zero Dirichlet data. It is zero there: Green's identity on the exterior truncation gives zero imaginary flux at its outer circle; the outgoing expansion makes its limiting imaginary flux k times the squared L2 norm of its far field. Its far field therefore vanishes. Expanding z outside an enclosing circle in the complete outgoing Fourier-Hankel series, each far-field Fourier coefficient is a nonzero scalar times its corresponding outgoing expansion coefficient, so all coefficients vanish. Continuation of the homogeneous Helmholtz solution in the connected exterior gives z=0. In particular N=Q. Also S=0, and hence E_a=0.

For any real b, h=b^T H now has zero trace on both complete walls. Put xi=a.x and v=exp(tau xi)h. Multiplication of its Helmholtz equation by exp(2tau xi)h followed by integration by parts gives

    int_A exp(2tau xi)(|grad h|^2-k^2h^2)
        =-2tau int_A exp(2tau xi)h partial_a h.          (16)

The divergence theorem applied to a exp(2tau xi)h^2 has zero boundary term, and gives

    int_A exp(2tau xi)h partial_a h
        =-tau int_A exp(2tau xi)h^2.                   (17)

Inserting (16)-(17) in the scalar contraction of int_A exp(2tau xi)S_a shows

    int_A exp(2tau xi)[2(partial_a h)^2-|grad h|^2+k^2h^2]
        =2 int_A |partial_a(exp(tau xi)h)|^2.

Combine this equality with (3) and E_a=0. It proves (8) after polarization.

For strictness, first h is nonzero for each nonzero b. If it vanished on A, real analyticity and connectedness of G_D would make it zero throughout G_D. Real analyticity here follows, for example, by the harmonic lift exp(kt)h(x) in one extra real variable. Choose e perpendicular to d and a real number zeta such that b_1 cos(k zeta)+b_2 sin(k zeta) is nonzero. Along x=zeta d+R e as R tends to infinity, the incident real phase equals that nonzero constant, whereas the scattered real phase tends to zero. This contradicts h=0 in G_D.

If the quadratic form on the right of (8) vanished for a nonzero b, the directional derivative partial_a v would be zero in A. The zero extension of v from A belongs to H1(R^2), has compact support and has no boundary contribution in its first weak derivative, since v has zero value trace on both walls. Its derivative in direction a would therefore be zero on all R^2. On almost every line parallel to a, this H1 function is a one-dimensional Sobolev function with derivative zero, hence constant; compact support makes that constant zero. Thus v=0 and h=0, a contradiction. This proves strict positivity and completes the theorem.


Provenance only, with all relevant identities reconstructed in this proof: local-R017-P002, sections 3-4, originally proves the zero-trace exponential pressure identity; local-R017-MAIN003, section 3, records the full unmatched T,J,T_s correction; local-R001-FULL-SOURCE records the old normalization F_old=F_j/c_k and the corresponding source and force pairings. These unpublished historical sources are not invoked as verified predecessors.

## intuition
The exact zero-weight phase rows are four real far-field conditions. Substituting them into the complete actual-field stress identity cancels only the zeroth mismatch moment, exposing the first pressure moment and its precise positivity test. No physical independence or existence claim is made.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The support-function calculations and the limiting Jacobian in Section A check out. I also checked the cited fact: its pressure identities match this proof’s conventions, and its statement contains no unproven narrowing premise. I’m now checking the high-frequency current estimates against the cited papers.
web search: 
web search: Ecevit Reitich Theorem 2.1 (2.12) strictly convex obstacle normalized current k^(-1) exp(-ik alpha dot x) q expansion b_pq Psi derivatives Z remainder uniform alpha ...
web search: 
web search: "Dominguez" "Graham" "Smyshlyaev" "2007" "pdf" ...
web search: 
web search: https://people.bath.ac.uk/masigg/publications/preprints/DoGrSm06.pdf
web search: 
web search: "DoGrSm06.pdf" ...
exec
/bin/bash -lc "curl -L --max-time 30 -s 'https://www.mis.mpg.de/de/publications/preprint-repository/article/2006/issue-137' | rg -o 'href=\"["'^"]+"'"' | rg 'pdf|files-www'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1865ms:
href="https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"
href="https://files-www.mis.mpg.de/mpi-typo3/bibtex/57206.bib"

web search: 
web search: "hybrid" "Smyshlyaev" "0071" pdf ...
web search: 
exec
/bin/bash -lc "curl -L --fail --max-time 30 -s 'https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf' | pdftotext -layout -f 1 -l 8 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
web search: "Domínguez" "Smyshlyaev" "Theorem 5.1" pdf ...
 succeeded in 2843ms:
        Max-Plan k-Institut
         für Mathematik
   in den Naturwissenschaften
              Leipzig




  Analysis of Multiple Scattering Iterations for
     High-frequency Scattering Problems.
         I: The Two-dimensional Case


                               by

                Fatih Ecevit, and Fernando Reitich

Preprint no.: 137                                    2006
  ANALYSIS OF MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY
        SCATTERING PROBLEMS. I: THE TWO-DIMENSIONAL CASE

                                      FATIH ECEVIT AND FERNANDO REITICH


        Abstract. We present an analysis of a recently proposed integral-equation method for the solution of
        high-frequency electromagnetic and acoustic scattering problems that delivers error-controllable solutions in
        frequency-independent computational times. Within single scattering configurations the method is based on
        the use of an appropriate ansatz for the unknown surface densities and on suitable extensions of the method
        of stationary phase. The extension to multiple-scattering configurations, in turn, is attained through consid-
        eration of an iterative (Neumann) series that successively accounts for further geometrical wave reflections.
        As we show, for a collection of two-dimensional (cylindrical) convex obstacles, this series can be rearranged
        into a sum of periodic orbits (of increasing period), each corresponding to contributions arising from waves
        that reflect off a fixed subset of scatterers when these are transversed sequentially in a periodic manner.
        Here, we analyze the properties of these periodic orbits in the high-frequency regime, by deriving precise
        asymptotic expansions for the “currents” (i.e. the normal derivative of the fields) that they induce on the
        surface of the obstacles. As we demonstrate these expansions can be used to provide accurate estimates of
        the rate at which their magnitude decreases with increasing number of reflections, which defines the over-
        all rate of convergence of the multiple-scattering series. Moreover, we show that the detailed asymptotic
        knowledge of these currents can be used to accelerate this convergence and, thus, to reduce the number of
        iterations necessary to attain a prescribed accuracy.




                                                   1. Introduction
   The problem of simulating the behavior of wave-like processes has provided a particularly sustained,
demanding and motivating challenge for the development of efficient and accurate numerical methods since
the advent of computers. The classical issues present in most other applications, such as those related to
the environmental and/or geometrical intricacies of the media in which quantities of interest are defined, are
augmented in the context of wave propagation by the intrinsic complexities (i.e. oscillations) of the quantities
themselves. In the realm of acoustic or electromagnetic waves, which concerns the present paper, very efficient
methodologies have been devised, particularly in the last twenty years, to simulate their propagation in rather
complicated settings. These techniques can be based, for instance, on finite elements (see e.g. [17, 16, 28]
and the references therein), finite differences [25, 29] or boundary integral equations [8, 3, 10, 4], and they
can, today, effectively address these problems, with a high degree of accuracy, in domains that can span
tens or perhaps even a few hundred wavelengths. The very nature of these classical approaches, however,
limits their applicability at higher frequencies since the numerical resolution of field oscillations translates
in a commensurately higher number of degrees of freedom and this, in turn, can easily lead to impractical
computational times. Recently, a new approach that bypasses these limitations was proposed in [6] to deal
with single-scattering configurations, which was shown to deliver error-controllable solutions with a number
of operations that is frequency independent. The method was extended in [7] to iteratively include multiple
scattering effects and, again, each iteration (corresponding to a geometrical reflection in the limit of infinite
frequency) was shown to be attainable to within any prescribed accuracy with a computational cost that
does not increase with increasing frequency. Although every numerical experiment in [7] suggests that the
iterative procedure does converge spectrally (with varying rates), this issue was not explicitly addressed
and, perhaps more importantly, the dependence of the rate of convergence on the specific configuration
remains unknown. Here, we take on this very question as we develop a framework for the analysis of the
multiple-scattering iterations in the context of a set of smooth (convex) interacting scatterers.

  1991 Mathematics Subject Classification. Primary 65N38; Secondary 45M05, 65B99.
  Key words and phrases. Multiple scattering, high-frequency, integral equations, asymptotic expansions.
                                                              1
2                                          F. ECEVIT AND F. REITICH


    As we mentioned, our work is based on the recent developments of [6] which rely on a combination of a few
ideas to efficiently resolve the integral equation formulation of the scattering problem. First, as in previous
attempts (see e.g. [21, 20, 2, 13, 26]), the method resorts to high-frequency asymptotics (geometrical optics)
to pre-determine the phase of the unknown field variables, which reduces the problem to one of evaluating
slowly varying modulations. In contrast with prior work, however, the scheme rigorously accounts for the
sharp transitions that may be present in these slow envelopes (e.g. across shadow boundaries) and it further
uses novel quadrature formulas that result in frequency independent evaluations. More precisely, a second
element in the procedure consists of the use of appropriately refined grids to capture boundary layers, with
increasing densities in their vicinity but with a fixed, frequncy-independent overall number of nodes. The
integration scheme, finally, is based on the realization that the extraction of the phase from the unknown
fields has the additional implication of allowing for a complete determination of the phase of the integrands.
Indeed, as shown in [6], this characteristic enables the design of a method of “localized integration” around
critical points (i.e. singular and stationary points) which provides a mechanism for the evauation of the
integrals to any desired accuracy using a number of quadrature points that remians constant for arbitrarily
high wavenumbers k. Within single-scattering configurations (i.e. those wherein reflected rays do not return
to the scatterer) the results in [6] show that these prescriptions lead to a most efficient scattering     solver.
An actual proof that provides a rigorous upper bound for the operation count (of O k 1/9 ) to maintain
                                                                                                  
a prescribed accuracy with increasing frequency in the case of circular/spherical boundaries was recently
established in [14] for a p-version of a boundary element implementation of this approach. Also, the design
and implementation of a related methodology (also based on an appropriate “ansatz” and on suitably refined
discretizations) that is applicable to the treatment of convex polygons has been presented in [9]; in this
case, the main theoretical result guarantees that, within the framework proposed therein, the error in best
approximation of the surface current grows at most logarithmically in k.
    Work on the rigorous incorporation of multiple-scattering effects, on the other hand, reduces to that in [7].
A basic observation that is exploited in this work concerns a relation between an iterative solution procedure
for the integral equation and successive geometrical wave reflections in the limit of infinite frequency. More
precisely, the m-th term in the Neumann series solution of a suitable re-formulation of the integral equation
(cf. Sect. 2.3 below) can be shown to correspond to the contributions to the overall solution that arise from
waves that have, in the infinite-frequency limit, reflected precisely m times. As demonstrated in [7], the
relevance of this interpretation lies in the fact that it allows for the reduction of the full problem to the
iterated solution of single-scattering problems, to which the methods described above can be readily applied.
These guarantee that each successive reflection can be accounted for to any desired accuracy in times that do
not increase with increasing wavenumber, but they do not elucidate the relative size of these contributions
or their dependence on the geometrical configuration. Here we shed some light on precisely these issues. To
this end, we begin by showing that the aforementioned series can be rearranged into a sum of periodic orbits
(of increasing period), each corresponding to contributions arising from waves that reflect off a fixed subset
of scatterers when these are transversed sequentially in a periodic manner. Thus, these orbits constitute a
fundamental building block for the multiple-scattering effects, and we proceed to analyze their properties in
the high-frequency regime. Our approach is based on a derivation of precise asymptotic expansions for the
“currents” (i.e. the normal derivative of the total fields) that they induce on the surface of the obstacles.
As we demonstrate these expansions can be used to provide accurate estimates of the rate at which their
magnitude decreases with increasing number of reflections, which impacts the overall rate of convergence of
the multiple-scattering series. Moreover, we show that the detailed asymptotic knowledge of these currents
can be used to accelerate this convergence and, thus, to reduce the number of iterations necessary to attain
a prescribed accuracy. Finally, our theoretical developments are complemented by a variety of numerical
results that confirm the accuracy of the high-frequency expansions as well as the benefits of the proposed
acceleration strategies.
    The rest of the paper is organized as follows. In Sect. 2 we introduce the scattering problem and its integral
equation formulations (Sect. 2.1), and we review the basic ideas behind the methods of [6, 7] to resolve these in
the high-frequency regime (Sects. 2.2 and 2.3, respectively). Further, in Sect. 2.4, we derive a reformulation
of the multiple scattering series in the form of a sum of contributions arising from periodic orbits which
highlights the relevance of these paths. Periodic orbits are analyzed in Sects. 3 and 4, where we derive
asymptotic expansions for the currents induced on the surface of the obstacles and for the rate of decrease
                          MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                      3


of their amplitude as the number of reflections increases. The results of these analyses are exemplified in
Sect. 5. Sample evaluations of convergence rates and comparisons with the derived asymptotic formulas are
presented in Sect. 5.1. Finally, in Sect. 5.2 we introduce and illustrate a strategy to accelerate the evaluation
of the contribution of periodic orbits by incorporating the knowledge garnered from the considerations in
Sects. 3 and 4. These numerical results demonstrate the sharp characteristics of the analytical derivations,
and the practical consequences that they may have in evaluating high-frequency scattering returns.

                                                  2. Preliminaries
   In this section we collect some preliminary results that will provide the framework for the developments
that follow. We begin with a statement of the scattering problem and recall its integral equation formulation.
We then review some recently introduced methods for its solution at high frequencies that incorporate
multiple scattering effects; finally, we show that these effects can be fully accounted for through consideration
of periodic orbits.

2.1. The scattering problem and integral equations. We consider the problem of evaluating the scat-
tering of an incident (acoustic / electromagnetic) plane wave uinc (x) = eikα·x , |α| = 1, from a smooth
impenetrable obstacle K. Throughout this paper we concentrate on two-dimensional configurations for
which the relevant (frequency-domain) problem is modeled by the scalar Helmholtz equation
(2.1)                                 ∆u(x) + k 2 u(x) = 0,      x ∈ Ω = R2 \K,
where the scattered field u is required to satisfy the Sommerfeld radiation condition
                                                                   
                                                   x
(2.2)                               lim |x|1/2        , ∇u(x) − iku(x) = 0.
                                  |x|→∞           |x|
For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K (TE polarization in
electromagnetics)
(2.3)                                 u(x) = −uinc (x) = −eikα·x ,       x ∈ ∂K.
As will be clear from the derivations that follow, extensions to other boundary conditions are rather straight-
forward. The treatment of fully three-dimensional geometries and vector scattering models (e.g. Maxwell’s
equations) can be carried over with a similar strategy. For these latter cases, however, the actual derivations
are significantly more involved and the results display some distinct characteristics; their detailed discussion
is therefore left for future work.
    The problem (2.1)–(2.3) can be recast in the form of an integral equation in a variety of ways (see e.g. [11]).
For our purposes, a most convenient form is that derived from the Green identities
                                       Z                                   
                                              ∂u(y)                ∂Φ(x, y)
(2.4)                         −u(x) =               Φ(x, y) − u(y)            ds(y)
                                        ∂K    ∂ν(y)                 ∂ν(y)
and
                                            ∂uinc (y)
                                                                                   
                                                                         ∂Φ(x, y)
                                  Z
(2.5)                        0=                       Φ(x, y) − uinc (y)                ds(y)
                                   ∂K        ∂ν(y)                        ∂ν(y)
valid for all x ∈ Ω, where ν(y) denotes the vector normal to ∂K and exterior to K, and
                                                  i (1)
                                              Φ(x, y) =
                                                    H (k|x − y|)
                                                  4 0
is the outgoing Green function. Adding (2.4) and (2.5), and using (2.3), it follows that
                                          Z
(2.6)                            u(x) = −     Φ(x, y)η(y) ds(y), x ∈ Ω,
                                                  ∂K
where
                                                     ∂ u(y) + uinc (y)
                                                                      
(2.7)                                         η(y) =
                                                          ∂ν(y)
4                                            F. ECEVIT AND F. REITICH



          1
                                      1000                                      1000

          0
                                       500                                       500

         −1

                                         0                                         0
         −2

                                      −500                                     −500
         −3


                                     −1000                                     −1000
         −4
              −2   −1   0   1   2        0      1    2     3    4     5    6       0   1   2   3   4   5   6



                                        30
                                                                                1000
                                        25

                                        20                                       500

                                        15
                                                                                   0
                                        10

                                         5                                     −500


                                         0
                                                                               −1000
                                       −5
                                         0      1    2     3    4     5    6       0   1   2   3   4   5   6




         Figure 1. A single-scattering configuration: the incidence is a plane wave aligned with the
         x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution η
         to (2.8); bottom row: real and imaginary parts of η slow as defined in (2.9).

represents the total induced current in the electromagnetic case. Using (2.6), (2.7) and the jump relations
for the derivatives of single-layer potentials [11] we obtain the second-kind integral equation
                                        ∂G(x, y)                 ∂uinc (x)
                                    Z
(2.8)                       η(x) −                η(y) ds(y) = 2           , x ∈ ∂K
                                     ∂K ∂ν(x)                      ∂ν(x)
for the unknown current η, where we have set G = −2Φ. The solution of the integral equation (2.8) is not
unique when the wavenumber k is an internal resonance and thus, in practical implementations, a “combined
field” integral equation (CFIE) formulation is traditionally used [11]. However, the ideas that follow clearly
extend to the CFIE formulation and thus, for the sake of simplicity in presentation, we shall assume that
the wave number k is not an internal resonance and work with the integral equation (2.8).
2.2. High-frequency integral-equation method: single scattering [6]. As recognized in [6, 7], the
advantages of (2.8) over alternative formulations (e.g. such as those based on the “indirect approach” [11])
in the numerical simulation of high-frequency applications stem from the physical nature of the unknown
density η. Indeed, in the absence of multiple scattering, physical considerations suggest that the actual
current should oscillate in-sync with the incident radiation, which allows for the pre-determination of its
phase. More precisely, in this case, the current admits a factorization
(2.9)                                         η(x) = η slow (x) eikα·x ,
where η slow is “slowly oscillatory”, that is, its variations do not accentuate with increasing frequency and,
therefore, its numerical approximation demands a significantly reduced number of degrees of freedom (see
Figure 1). In fact, in case K is convex, a very precise form of (2.9) has been shown to hold [23], which
provides accurate descriptions for the behavior of the slow envelope in the illuminated and shadow regions
(2.10)                                ∂K IL = {x ∈ ∂K : α · ν(x) < 0}
(2.11)                                ∂K SR = {x ∈ ∂K : α · ν(x) > 0}
(see Figure 2), and for the transition between these through the shadow boundaries
                                     ∂K SB = {x ∈ ∂K : α · ν(x) = 0}.
                                  MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                              5




                                                 Reflected                            Penumbra
                                                   Rays


                              Incident                                                Deep
                                Rays                                                 Shadow



                                                 Reflected
                                                   Rays                               Penumbra




              Figure 2. The regions outside a convex object determined by an incident field.




Theorem 2.1 ([23]). If K is convex then, for all P, Q ≥ 0, the current η slow admits the representation
                                                         Q
                                                       P X
                                                       X
                 slow             slow
(2.12)       η          (x) = η          (x, k, α) =             k 2/3−2p/3−q bp,q (α, x)Ψ(p) (k 1/3 Z(α, x)) + RP,Q (k, α, x)
                                                       p=0 q=0

where the complex-valued functions bp,q and the real-valued function Z are smooth, and Ψ is entire in the
complex plane. Moreover, Z is positive in the illuminated region, negative in the shadow region, and vanishes
precisely to first order at the shadow boundary (see Figure 2). The function Ψ behaves asymptotically as
                                    ( P
                                         n        1−3p
                                         p=0 ap τ      + O(τ 1−3(n+1) ) as τ → ∞,
(2.13)                      Ψ(τ ) =          3
                                      c0 e−iτ /3−iτ β (1 + O(eτ c1 ))   as τ → −∞,

for some constants c0 and c1 > 0, where β = e−2πi/3 β1 and β1 is the right-most root of Ai. And the
remainder RP,Q satisfies
                              |Dxγ RP,Q (k, α, x)| ≤ CP,Q,γ (1 + k)− min{2P/3,Q+1/3}+1/3|γ|
for some constants CP,Q,γ .
   As was shown in [6], the representations (2.9), (2.12) can be used as the basis for an efficient (spectral)
numerical scheme for the solution of the scattering problem, which can deliver answers within any prescribed
accuracy in frequency-independent computational times. The procedure is based on the determination of
the slow envelope η slow which, from (2.8) and (2.9) clearly solves
                                  ∂G(x, y) ikα·(y−x) slow
                              Z
(2.14)           η slow (x) −              e         η    (y) ds(y) = 2ik α · ν(x), x ∈ ∂K.
                               ∂K ∂ν(x)

The method of [6] relies on the iterative solution of a discretized version of (2.14), which reduces the problem
to 1) the determination of an appropriate finite-dimensional representation of the unknown η slow and 2)
the design of an effective quadrature formula for the integral in the left-hand side. The expansion (2.12)
provides the theoretical grounds to resolve the first problem: the discretization is chosen to be equispaced,
and frequency-independent, in the illuminated region and it is refined in a neighborhood of the shadow
boundaries to capture the corresponding boundary layers. In accordance with (2.12), this neighborhood
covers a region of size proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (exponentially small) contributions arising from the
remaining, deep shadow region (cf. τ → −∞ in (2.13)). Moreover, equation (2.13) guarantees that a
fixed , frequency-independent number of points can be placed in these transition regions to obtain uniformly
accurate solutions.
6                                             F. ECEVIT AND F. REITICH



          1
                                       1000                                      1000

          0
                                        500                                       500

         −1

                                          0                                         0
         −2

                                       −500                                     −500
         −3


                                      −1000                                     −1000
         −4
              −2   −1   0   1   2         0      1    2    3     4    5     6       0   1   2   3   4   5   6




                                       1000                                      1000



                                        500                                       500



                                          0                                         0



                                       −500                                     −500



                                      −1000                                     −1000

                                          0      1    2    3     4    5     6       0   1   2   3   4   5   6




         Figure 3. A multiple-scattering configuration: the incidence is a plane wave aligned with
         the x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution
         η to (2.8); bottom row: real and imaginary parts of η(x)e−ikα·x (cf. (2.9)).


   The integration scheme, on the other hand, is based on an error controllable extension of the Method of
Stationary Phase [5]. More precisely, the non-oscillatory nature of η slow and the asymptotic behavior [15]
                                                            s
                                    i (1)                 i       2
(2.15)     G(x, y) = −2Φ(x, y) = − H0 (k|x − y|) ∼ −                     eik|x−y|−iπ/4 as k → ∞, x 6= y,
                                    2                     2 πk|x − y|

allows for the complete determination of the phase of the integrand in (2.14) for each fixed value of the “target
point” x. And, as shown in [6], this can be used to suitably localize the integral around critical points (i.e.
singular points of the integrand, and stationary points of the phase), thereby enabling its evaluation in a
fixed number of operations independently of k.

2.3. High-frequency integral-equation method: multiple scattering [7]. As is clear from the pre-
ceding discussion, a factorization of the form (2.9) is crucial in allowing for an efficient numerical solution
of the integral equation (2.8) in the high-frequency regime. Evidently, in the presence of multiple-scattering
the relation (2.9) is no longer valid (see Figure 3). However, as suggested in [7], this relation possesses a
natural extension to this case in the form
(2.16)                                        η(x) = η slow (x) eikϕ(x) ,
where ϕ corresponds to the solution of the asymptotic geometrical optics (GO) model, that is, to the solution
of the eikonal equation.
   Still, an additional problem arises in this case, as the solution ϕ(x) will generally be multi-valued. On
the other hand, these multiple values correspond precisely to successive wave reflections which suggests that
they may be amenable to a sequential treatment. As was shown in [7], this is indeed possible if the integral
equation (2.8) is suitably reformulated. To review this (with a view to our analysis of the iterations in
Sects. 3 and
           S 4), let us assume that the scatterer K is decomposed into a collection of finitely many disjoint
sets K = σ∈I Kσ . Then, the integral equation (2.8) can be written as
(2.17)                                               (I − R)η = f

exec
/bin/bash -lc "curl -L --fail --max-time 30 -s 'https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf' | pdftotext -layout -f 7 -l 8 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1600ms:
                                  MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                              5




                                                 Reflected                            Penumbra
                                                   Rays


                              Incident                                                Deep
                                Rays                                                 Shadow



                                                 Reflected
                                                   Rays                               Penumbra




              Figure 2. The regions outside a convex object determined by an incident field.




Theorem 2.1 ([23]). If K is convex then, for all P, Q ≥ 0, the current η slow admits the representation
                                                         Q
                                                       P X
                                                       X
                 slow             slow
(2.12)       η          (x) = η          (x, k, α) =             k 2/3−2p/3−q bp,q (α, x)Ψ(p) (k 1/3 Z(α, x)) + RP,Q (k, α, x)
                                                       p=0 q=0

where the complex-valued functions bp,q and the real-valued function Z are smooth, and Ψ is entire in the
complex plane. Moreover, Z is positive in the illuminated region, negative in the shadow region, and vanishes
precisely to first order at the shadow boundary (see Figure 2). The function Ψ behaves asymptotically as
                                    ( P
                                         n        1−3p
                                         p=0 ap τ      + O(τ 1−3(n+1) ) as τ → ∞,
(2.13)                      Ψ(τ ) =          3
                                      c0 e−iτ /3−iτ β (1 + O(eτ c1 ))   as τ → −∞,

for some constants c0 and c1 > 0, where β = e−2πi/3 β1 and β1 is the right-most root of Ai. And the
remainder RP,Q satisfies
                              |Dxγ RP,Q (k, α, x)| ≤ CP,Q,γ (1 + k)− min{2P/3,Q+1/3}+1/3|γ|
for some constants CP,Q,γ .
   As was shown in [6], the representations (2.9), (2.12) can be used as the basis for an efficient (spectral)
numerical scheme for the solution of the scattering problem, which can deliver answers within any prescribed
accuracy in frequency-independent computational times. The procedure is based on the determination of
the slow envelope η slow which, from (2.8) and (2.9) clearly solves
                                  ∂G(x, y) ikα·(y−x) slow
                              Z
(2.14)           η slow (x) −              e         η    (y) ds(y) = 2ik α · ν(x), x ∈ ∂K.
                               ∂K ∂ν(x)

The method of [6] relies on the iterative solution of a discretized version of (2.14), which reduces the problem
to 1) the determination of an appropriate finite-dimensional representation of the unknown η slow and 2)
the design of an effective quadrature formula for the integral in the left-hand side. The expansion (2.12)
provides the theoretical grounds to resolve the first problem: the discretization is chosen to be equispaced,
and frequency-independent, in the illuminated region and it is refined in a neighborhood of the shadow
boundaries to capture the corresponding boundary layers. In accordance with (2.12), this neighborhood
covers a region of size proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (exponentially small) contributions arising from the
remaining, deep shadow region (cf. τ → −∞ in (2.13)). Moreover, equation (2.13) guarantees that a
fixed , frequency-independent number of points can be placed in these transition regions to obtain uniformly
accurate solutions.
6                                             F. ECEVIT AND F. REITICH



          1
                                       1000                                      1000

          0
                                        500                                       500

         −1

                                          0                                         0
         −2

                                       −500                                     −500
         −3


                                      −1000                                     −1000
         −4
              −2   −1   0   1   2         0      1    2    3     4    5     6       0   1   2   3   4   5   6




                                       1000                                      1000



                                        500                                       500



                                          0                                         0



                                       −500                                     −500



                                      −1000                                     −1000

                                          0      1    2    3     4    5     6       0   1   2   3   4   5   6




         Figure 3. A multiple-scattering configuration: the incidence is a plane wave aligned with
         the x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution
         η to (2.8); bottom row: real and imaginary parts of η(x)e−ikα·x (cf. (2.9)).


   The integration scheme, on the other hand, is based on an error controllable extension of the Method of
Stationary Phase [5]. More precisely, the non-oscillatory nature of η slow and the asymptotic behavior [15]
                                                            s
                                    i (1)                 i       2
(2.15)     G(x, y) = −2Φ(x, y) = − H0 (k|x − y|) ∼ −                     eik|x−y|−iπ/4 as k → ∞, x 6= y,
                                    2                     2 πk|x − y|

allows for the complete determination of the phase of the integrand in (2.14) for each fixed value of the “target
point” x. And, as shown in [6], this can be used to suitably localize the integral around critical points (i.e.
singular points of the integrand, and stationary points of the phase), thereby enabling its evaluation in a
fixed number of operations independently of k.

2.3. High-frequency integral-equation method: multiple scattering [7]. As is clear from the pre-
ceding discussion, a factorization of the form (2.9) is crucial in allowing for an efficient numerical solution
of the integral equation (2.8) in the high-frequency regime. Evidently, in the presence of multiple-scattering
the relation (2.9) is no longer valid (see Figure 3). However, as suggested in [7], this relation possesses a
natural extension to this case in the form
(2.16)                                        η(x) = η slow (x) eikϕ(x) ,
where ϕ corresponds to the solution of the asymptotic geometrical optics (GO) model, that is, to the solution
of the eikonal equation.
   Still, an additional problem arises in this case, as the solution ϕ(x) will generally be multi-valued. On
the other hand, these multiple values correspond precisely to successive wave reflections which suggests that
they may be amenable to a sequential treatment. As was shown in [7], this is indeed possible if the integral
equation (2.8) is suitably reformulated. To review this (with a view to our analysis of the iterations in
Sects. 3 and
           S 4), let us assume that the scatterer K is decomposed into a collection of finitely many disjoint
sets K = σ∈I Kσ . Then, the integral equation (2.8) can be written as
(2.17)                                               (I − R)η = f

web search: 
web search: http://www.bath.ac.uk/math-sci/bics/preprints/BICS06_1.pdf
codex
The 2006 preprint does state the expansion with incidence direction explicit. I’m checking the published global extension and its remainder bounds next; those bounds are needed for both the force error and the comparison of actual currents near glancing.
web search: 
web search: "Dominguez" "Graham" "Smyshlyaev" "hybrid" "pdf" -site:researchgate.net -site:scispace.com -site:doi.org -site:epubs.siam.org ...
web search: 
web search: "Graham" "Smyshlyaev" "hybrid" site:unavarra.es ...
exec
/bin/bash -lc "curl -L --fail --max-time 30 -s 'https://people.bath.ac.uk/masigg/publications/preprints/DoGrSm06.html' | rg -o 'href=\"["'^"]+"|HREF="[''^"]+"'"'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1856ms:
href="https://fonts.googleapis.com/css?family=Noto+Sans:400,400i,700,700i&amp;subset=cyrillic,latin-ext"
href="https://cdn.jsdelivr.net/npm/swiper@9/swiper-bundle.min.css"
href="/assembly/1/css/university-of-bath/university-of-bath.css"
href="http://feeds.bath.ac.uk/public-lecture-podcast"
href="https://www.bath.ac.uk/jobs/RSS/rss.aspx"
href="http://www.bath.ac.uk/organisation-profile.opd"
href="/assembly/1/assets/university-of-bath/images/favicon/favicon.ico"
href="/assembly/1/assets/university-of-bath/images/favicon/favicon.svg"
href="/assembly/1/assets/university-of-bath/images/favicon/favicon-32x32.png"
href="/assembly/1/assets/university-of-bath/images/favicon/favicon-16x16.png"
href="/assembly/1/assets/university-of-bath/images/favicon/icon-180.png"
href="/assembly/1/assets/university-of-bath/images/favicon/site.webmanifest"
href="#main-content"
href="/"
href="https://www.bath.ac.uk/staff/"
href="https://www.bath.ac.uk/students/"
href="https://www.bath.ac.uk/routing/new-students/"
href="https://www.bath.ac.uk/professional-services/alumni-and-friends/"
href="https://www.bath.ac.uk/courses/"
href="https://www.bath.ac.uk/topics/research/"
href="https://www.bath.ac.uk/professional-services/innovation-and-enterprise/"
href="https://www.bath.ac.uk/topics/sport-and-fitness/"
href="https://www.bath.ac.uk/departments/"
href="https://www.bath.ac.uk/topics/about-the-university/"
href="https://www.bath.ac.uk/students/"
href="https://www.bath.ac.uk/routing/new-students/"
href="https://www.bath.ac.uk/staff/"
href="https://www.bath.ac.uk/professional-services/alumni-and-friends/"
href="#"
href="#"
href="https://www.bath.ac.uk/topics/the-university-of-bath-strategy-2036/"
href="/announcements/a-refreshed-visual-identity-for-the-university-of-bath/"
href="/events/postgraduate-discovery-day"
href="/events/postgraduate-virtual-open-day-11-november-2026"
href="https://www.bath.ac.uk/events"
href="/announcements/world-first-basic-income-trial-boosts-indigenous-livelihoods-and-amazon-rainforest-protection"
href="/announcements/christiana-figueres-inspires-next-generation-of-climate-leaders-at-university-of-bath"
href="/announcements/leaked-documents-raise-serious-questions-about-british-american-tobaccos-role-in-cigarette-smuggling"
href="/announcements/university-of-bath-study-identifies-harmful-paradox-behind-well-meaning-green-efforts"
href="/announcements/chemists-develop-blueprint-for-designing-powerful-fluorescent-materials-for-better-disease-detection"
href="/announcements/new-simulations-connect-the-first-stars-to-cosmic-fingerprints-still-visible-today"
href="https://bath.ac.uk/announcements/"
href="https://www.bath.ac.uk/corporate-information/rankings-and-reputation/"
href="https://www.bath.ac.uk"
href="https://www.facebook.com/uniofbath"
href="https://bsky.app/profile/uniofbath.bsky.social"
href="https://www.instagram.com/uniofbath/"
href="https://www.linkedin.com/school/university-of-bath/"
href="https://www.snapchat.com/add/uniofbath"
href="https://www.tiktok.com/@uniofbath"
href="https://www.bath.ac.uk/corporate-information/university-of-bath-wechat/"
href="https://www.weibo.com/uobath"
href="https://www.youtube.com/c/uniofbath"
href="https://www.xiaohongshu.com/user/profile/62cfdd30000000000e00d543?xhsshare=CopyLink&amp;appuid=5a3dc872e8ac2b5123bfb8d1&amp;apptime=1657806124"
href="tel:01225388388"
href="https://www.bath.ac.uk/locations/university-of-bath-claverton-down-campus/"
href="https://www.bath.ac.uk/guides/contacting-the-university/"
href="https://www.bath.ac.uk/topics/undergraduate-study-2027/"
href="https://www.bath.ac.uk/topics/taught-postgraduate-study/"
href="https://www.bath.ac.uk/topics/postgraduate-research/"
href="https://www.bath.ac.uk/topics/studying-at-bath-as-an-international-student/"
href="https://library.bath.ac.uk/home"
href="https://www.thesubath.com/"
href="https://www.bath.ac.uk/professional-services/student-accommodation/"
href="https://www.bath.ac.uk/guest-accommodation/booking-guest-accommodation/"
href="https://www.bath.ac.uk/jobs/"
href="https://www.bath.ac.uk/corporate-information/disclaimer/"
href="https://www.bath.ac.uk/teams/freedom-of-information/"
href="https://www.bath.ac.uk/corporate-information/modern-slavery-and-human-trafficking-statement/"
href="https://www.bath.ac.uk/corporate-information/privacy-and-cookie-policy/"
href="https://www.bath.ac.uk/corporate-information/transparency-information/"
href="https://www.bath.ac.uk/corporate-information/website-accessibility-statement/"
href="https://www.facebook.com/uniofbath"
href="https://bsky.app/profile/uniofbath.bsky.social"
href="https://www.instagram.com/uniofbath/"
href="https://www.linkedin.com/school/university-of-bath/"
href="https://www.snapchat.com/add/uniofbath"
href="https://www.tiktok.com/@uniofbath"
href="https://www.bath.ac.uk/corporate-information/university-of-bath-wechat/"
href="https://www.weibo.com/uobath"
href="https://www.youtube.com/c/uniofbath"
href="https://www.xiaohongshu.com/user/profile/62cfdd30000000000e00d543?xhsshare=CopyLink&amp;appuid=5a3dc872e8ac2b5123bfb8d1&amp;apptime=1657806124"
href="#"
href="tel:01225388388"
href="https://www.bath.ac.uk/locations/university-of-bath-claverton-down-campus/"
href="#"
href="https://www.bath.ac.uk/guides/contacting-the-university/"
href="https://www.bath.ac.uk/topics/undergraduate-study-2027/"
href="https://www.bath.ac.uk/topics/taught-postgraduate-study/"
href="https://www.bath.ac.uk/topics/postgraduate-research/"
href="https://www.bath.ac.uk/topics/studying-at-bath-as-an-international-student/"
href="https://library.bath.ac.uk/home"
href="https://www.thesubath.com/"
href="https://www.bath.ac.uk/professional-services/student-accommodation/"
href="https://www.bath.ac.uk/guest-accommodation/booking-guest-accommodation/"
href="https://www.bath.ac.uk/jobs/"
href="#"
href="https://www.bath.ac.uk/corporate-information/disclaimer/"
href="https://www.bath.ac.uk/teams/freedom-of-information/"
href="https://www.bath.ac.uk/corporate-information/modern-slavery-and-human-trafficking-statement/"
href="https://www.bath.ac.uk/corporate-information/privacy-and-cookie-policy/"
href="https://www.bath.ac.uk/corporate-information/transparency-information/"
href="https://www.bath.ac.uk/corporate-information/website-accessibility-statement/"
href="https://www.bath.ac.uk"
href="https://www.bath.ac.uk/legal-information/charitable-status/"

web search: 
web search: https://victordominguezorg.wordpress.com/research/
web search: 
web search: 
exec
/bin/bash -lc "curl -L --max-time 30 -s 'https://victordominguezorg.wordpress.com/research/' | rg -o 'href=\"["'^"]+"'"' | rg 'pdf|0071|DoGr|2007|hybrid'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 473ms:
href="http://www.unizar.es/galdeano/preprints/2006/preprint25.pdf"

web search: 
web search: "Dominguez" "Smyshlyaev" "5.15" ...
web search: 
web search: "A hybrid numerical-asymptotic boundary integral method" site:citeseerx.ist.psu.edu ...
exec
/bin/bash -lc "curl -L --fail --max-time 30 -s 'https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf' | pdftotext -layout -f 23 -l 28 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -L --fail --max-time 30 -s 'https://www.maths.bath.ac.uk/~masigg/publications/preprints/DoGrSm06.pdf' | pdftotext -layout -f 21 -l 27 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2415ms:
Syntax Warning: Invalid shared object hint table offset
A hybrid numerical-asymptotic boundary integral method                                  493


with
                                               Sk (s, t)
                      Wk (s, t) :=         (1)
                                                                   .
                                     (i/4)H0 (2k| sin((s − t)/2)|)

Here we have used a “singularity division” trick: the denominator in Wk (s, t) is the
(convolution kernel) which results from evaluating the numerator on the unit circle
γ (s) = (cos s, sin s). The singularity as s → t on the top and bottom of Wk are
the same, and the asymptotic behaviour as k → ∞, for s = t are also the same.
A little analysis shows that |Wk (s, t)| can be bounded independent of k ≥ 1, and
s, t ∈ [0, 2π ]2 . Hence
                             2      ⎡                                  ⎤2
       2π 2π                   2π 2π
                             
            Sk (s, t)v(t) dt  ≤ C ⎣ M0 (2k| sin((s − t)/2)|) |v(t)| dt ⎦ ds
                             
                             
       0   0                           0       0
                                       2π                            2
                                 ≤C            M0 (2k| sin(t/2)|) dt        v2 ,
                                           0

with C independent of k, where we have used the standard convolution estimate:
 f ∗ g ≤  f  L 1 (0,2π ) g. The required estimate for the second integral in (4.27) is
now a consequence of Lemma 4.13 with m = 0.
   The first integral on the right-hand side of (4.27) is estimated in an analogous
way, but instead we perform singularity subtraction using the function (−i/4)H1(1)
(2k| sin(s − t)/2|)|2 sin(s − t)/2|, and apply Lemma 4.13 with m = 1.                     

5 Asymptotics of the normal derivative of the total field

In this section we discuss the high frequency asymptotic behaviour of the function V
appearing in the decomposition (1.1), i.e.,

           v(s, k) := v(γ (s), k) = kV (s, k) exp(ikγ (s) · 
                                                            a), s ∈ [0, 2π ],         (5.1)

where v is the solution of (2.8). Throughout we shall require that Γ is a simple convex
C ∞ contour with non-vanishing curvature.
   The first (nonrigorous) results on this topic were by Fock (e.g., [22]). This was
followed by Ludwig [35] (applying the notion of “uniform” asymptotics) and subse-
quently by the rigorous analysis of Buslyaev [15,17]—see also [5,7].
   We begin by quoting, in Theorem 5.1 below, a well-known result from Melrose and
Taylor [37]. This is then used in Corollary 5.3 to obtain a decomposition of V into a
finite sum of explicit k−dependent terms, plus a controllable remainder. In turn this
is used to prove Theorem 5.4, which gives bounds on the derivatives of V (valid as
k → ∞), suitable for use in the subsequent numerical analysis.
   The following result is [37, Theorem 9.27] restricted to the two-dimensional case.
(The analysis in [37] is valid for all dimensions.) Note that here the formula in

                                                                                     123
494                                                                              V. Domínguez et al.


[37, Theorem 9.27] has been scaled by k −1 , because k is an explicit factor in (5.1).
Theorem 5.1 can essentially be found elsewhere in the literature. For example
“Fundamental Theorem” in [17, Sect. 1.9] is stated for the case of Neumann boundary
conditions and a point source incident wave, although the general method used there
can also be directly extended to the Dirichlet boundary conditions and plane wave
incidence which are relevant here [16].
Theorem 5.1 There exists ∆ > 0 such that V (s, k) has the asymptotic expansion:

                V (s, k) ∼          k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),                (5.2)
                             ,m≥0

valid for s ∈ I∆ := (t1 − ∆, t1 + ∆) ∪ (t2 − ∆, t2 + ∆), where γ (t1 ) and γ (t2 ) are
the tangency points as described in Sect. 3. The functions b ,m , Ψ and Z have the
following properties.
  (i) b ,m are C ∞ complex-valued functions on I∆ .
 (ii) Z is a C ∞ real-valued function on I∆ , with simple zeros at t1 and t2 , which is
      positive-valued on (t1 , t2 ) ∩ I∆ and negative-valued on (t2 − 2π, t1 ) ∩ I∆ .
(iii) Ψ : C → C is an entire function specified by
                                                   
                                                    exp(−i zτ )
                       Ψ (τ ) := exp − iτ /3  3                   dz,               (5.3)
                                                      Ai e2πi/3 z
                                                     c

      where Ai is the Airy function ([2] Sect. 10.4) and c the is contour depicted in Fig. 2
      (cf. [37, (9.8)], where θ is any sufficiently small positive angle, thus ensuring the
      absolute convergence of (5.3), cf. [5, p.362]). Note that A+ (s) in [37, (9.8)] is
      exactly Ai(e2πi/3 s). Although this is not explicitly stated in [37], it is implicit
      there - for example compare [37, (3.19)] with [2, (9.3.37)]. Note also that [37]
      works in the context of the distributional theory of Fourier analysis, thus treating
      Fourier integrals in the weakest possible sense. Thus, although the domain of
      integration is not specified in [37, (9.8)], it is implicitly the real line. Deforming
      the integration path into the complex plane in the way we have described is a
      standard procedure which allows us to obtain an absolutely convergent integral
      with the same value. As a consequence the asymptotics of Ψ (τ ) for large |τ | are
      known. In particular, (see [37, Lemma 9.9]):

                  Ψ (τ ) = a0 τ + a1 τ −2 + a2 τ −5 + · · · + an τ 1−3n
                                          
                           + O τ 1−3(n+1) , as τ → ∞, where a0 = 0,                           (5.4)

      and this expansion remains valid for all derivatives of Ψ by formally differenti-
      ating each term on the right hand side, including the error term. Moreover, there
      exists β > 0 and c0 = 0 such that for any n ∈ N ∪ {0}
                                         
  Dτn Ψ (τ ) = c0 Dτn exp − iτ 3 /3 − iτ α1 (1 + O(exp(−|τ |β))), as τ → −∞,
                                                                                              (5.5)

123
A hybrid numerical-asymptotic boundary integral method                                    495


Fig. 2 The contour c in the
complex plane




     where α1 = exp(−2πi/3)ν1 and ν1 < 0 is the right-most root of Ai. (Recall
     that the roots of Ai(z) are all real and negative cf. [2] Sect. 10.4). Hence, when
     τ → −∞ the function Ψ , as well as its derivatives decrease exponentially but
     in a very oscillating way.

Remark 5.2 We would like to make several clarifying remarks about Theorem 5.1.
   The function Ψ defined in (5.3) is often called “Fock’s integral” and can be found
in the works of Fock e.g., [22, Sect. 7, 12]. Its properties were studied in detail in
e.g., [15, Sect. 3]. [Note that Fock’s 1965 book [22] is in fact a collection of English
translations of his earlier papers written in Russian, in particular Chap. 7 (1948) and
Chap. 12 (1949).]
   The asymptotics in (5.5) are not given explicitly in [37] but may be deduced easily
by applying the theory of residues to the contour integral in (5.3)—see, e.g., [5, p.393],
[15, Lemma 8]. The function Z (s) can be found explicitly in the two-dimensional case,
see e.g., [15, (45.1)].
   The precise meaning of the asymptotic expansion in (5.2) can be made clear
using the symbol classes of Hörmander (see, e.g., [27, p. 236, Definition 7.8.1], [37,
p. 249]). In the context of our problem, a function p = p(s, k) (where s ∈ [0, 2π ] and
                                              µ
k ∈ (0, ∞)), is said to lie in the class Sρ,δ (for all (s, k) in some subdomain of
[0, 2π ] × (0, ∞)), if
              α n           
              D D p(s, k) ≤ Cα,n (1 + k)µ−ρα+δn , α, n ∈ N ∪ {0}.
                k s

Using this formalism, (5.2) can be written more explicitly as follows: Choose any
µ < 0. Then, for all L , M ∈ N∪{0} sufficiently large (depending on µ), the remainder

                                    L ,M
            R L ,M := V (s, k) −           k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),
                                    ,m=0

satisfies
                                   µ
                       R L ,M ∈ S2/3,1/3 for (s, k) ∈ I∆ × (0, ∞)                        (5.6)

                                                                                        123
496                                                                                    V. Domínguez et al.

                                                                                                   µ
(i.e., ρ = 2/3, δ = 1/3 in this case). Note that although the symbol class S2/3,1/3
is explicit in [37, (1.17)], it remains implicit in much of the rest of [37]. The above
interpretation of (5.2) is equivalent to saying that (5.2) is a conventional asymptotic
expansion and remains so under term-by-term differentiation on both sides with respect
to both s and k. This standard use of the ∼ symbol is prevalent throughout the rigorous
asymptotics and microlocal analysis literature and it always has the same meaning.
    In view of our explicit definition, the functions b ,m , Ψ and Z are all necessarily
smooth (C ∞ ) functions of their arguments.
    It is also clear that the function Z can be extended (nonuniquely) to a C ∞ 2π -
periodic function which is positive-valued on (t1 , t2 ) and negative-valued on
(t2 − 2π, t1 ) and from now on we assume this extension has been made.
Corollary 5.3 With the same notation as Theorem 5.1, the functions b ,m can be
extended to 2π -periodic C ∞ functions such that, for all L , M ∈ N ∪ {0}, the decom-
position
                   ⎡                                                         ⎤
                        L ,M
       V (s, k) = ⎣             k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s))⎦ + R L ,M (s, k).            (5.7)
                        ,m=0

holds for all s ∈ [0, 2π ], with remainder term satisfying, for all n ∈ N ∪ {0},
                     n              
                     D R L ,M (s, k) ≤ C L ,M,n (1 + k)µ+n/3 , where
                       s
                                                 (                   )
                                                   2
                                    µ := − min       (L + 1), (M + 1) .                                (5.8)
                                                   3

and C L .M,n is independent of k.
Proof Our first step is to derive the result for s ∈ I∆ from Theorem 5.1. To do this,
simply choose any L , M ∈ N ∪ {0} and µ as in (5.8) and, for convenience, set

                   a ,m (s, k) = k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)).

Then, by Remark 5.2, there exist integers L  ≥ L and M  ≥ M such that R L  ,M  ∈
 µ
S2/3,1/3 and (by (5.7) written in two different ways),
                        ⎧                                   ⎫
                        ⎨      L       M       L   M     ⎬
      R L ,M (s, k) =                        +                  a ,m (s, k) + R L  ,M  (s, k).       (5.9)
                        ⎩                                   ⎭
                            =L+1 m=0             =0 m=M+1


    Now, using the expansions (5.4), (5.5) and the fact that Ψ ∈ C ∞ (R), we obtain, for
all τ ∈ R, the estimates

                               |Ψ (τ )| ≤ C0 (1 + |τ |),                                           (5.10)
                                    
                             |Ψ (τ )| ≤ C1 ,                                                       (5.11)
                            |Ψ ( ) (τ )| ≤ C (1 + |τ |)−2− , for            ≥ 2,                   (5.12)

123
A hybrid numerical-asymptotic boundary integral method                                  497


with C independent of k. Using (5.10)–(5.12), a direct calculation shows that
                  −m                          −1/3−2 /3−m
a0,m (s, k) ∈ S2/3,1/3    and a ,m (s, k) ∈ S2/3,1/3        , when ≥ 1. Hence for the
                                                                              µ
range of and m in the double summations in (5.9), we have a ,m ∈ S2/3,1/3 , with µ
                                                                         
as chosen above. Combining this and the stated property of L , M with (5.9) shows
                                                           µ
that the first term on the right-hand side of (5.9) is in S2/3,1/3 for (s, k) ∈ I∆ × (0, ∞).
Since R L  ,M  has the same property, the required result follows.
   To complete the proof we shall extend the result to all s ∈ [0, 2π ], with appropriate
2π -periodic C ∞ complex-valued functions b ,m . A way to establish this is, for example,
by employing known asymptotic results in the illuminated zone (t1 + ∆/2, t2 − ∆/2)
(“geometrical optics”) and in the shadow zone (t2 − 2π + ∆/2, t1 − ∆/2) (“extra-
polynomial decay”—i.e., decay faster that any inverse power of k).
   Consider first the illuminated zone. The required asymptotics can be found (for
example) in [37, (1.15)], stated there without
                                           *      proof or a precise reference as a com-
monly well-known fact as V (s, k) ∼ j≥0 k − j d j (s), with d j ∈ C ∞ (t1 + ∆/2,
t2 − ∆/2). Interpreting this as in Corollary 5.3, this may be written:


                                         N
                          V (s, k) =          k − j d j (s) + r N (s, k),            (5.13)
                                        j=0



where, for all n ≥ 0,

           n           
           D r N (s, k) ≤ c N ,n (1 + k)−N −1 , s ∈ (t1 + ∆/2, t2 − ∆/2),          (5.14)
             s



with c N ,n independent of k (but dependent on ∆). (The first term in (5.13) is the
well-known geometric optics approximation d0 (s) = 2iν(s).â, where ν is the out-
ward unit normal to the scatterer Γ .) For additional statements and proofs, see e.g.,
[36, Theorem II], [18], [17, Theorem 8] and [45]. (The reference [17] discusses the
Neumann boundary condition and point source incidence; the extension to Dirichlet
conditions is straightforward while plane wave incidence can be handled by viewing
it as a limit of a sequence of increasingly remote and appropriately magnified point
sources, as in e.g., [6, Sect. A.2].)
    We argue next that (5.13) implies the validity of (5.7) on all of (t1 , t2 ), with b ,m
replaced by a suitable C ∞ extension. To see this, first suppose that such an exten-
sion does exist and denote it b̃ ,m . Then, for s ∈ (t1 + ∆/2, t2 − ∆/2), replacing
Ψ ( ) (k 1/3 Z (s)) in (5.7) by its asymptotics as k → ∞ (using 5.4), and performing
a straightforward re-arrangement, we see that (5.7) adopts the form (5.13) for suffi-
ciently large L and M, provided the b̃ ,m satisfy the equations (with an as in 5.4):


     d0 (s) = a0 b̃0,0 (s)Z (s),
                                      
     d1 (s) = a0 b̃0,1 (s)Z (s) + b̃1,0 + a1 b̃0,0 (s)(Z (s))−2 ,


                                                                                 123
498                                                                           V. Domínguez et al.

                                             
      d j (s) = a0 b̃0, j (s)Z (s) + b̃1, j−1
                             ⎡                  ⎤
                               +−1
                +            ⎣ (1 − 3n − p)⎦ an b̃ ,m (s)(Z (s))1−3n− ,           j ≥ 2,
                    +m+n= j   p=0
                     n≥1
                                                                                         (5.15)
                              ,
(with the convention that −1     p=0 x p := 1). Since a0 = 0 and Z (s) = 0 for s ∈
(t1 + ∆/2, t2 − ∆/2), it is easy to see that one can always (non-uniquely) select b̃ ,m
so that the Eq. (5.15) hold for this range of s. Inserting the chosen b̃ ,m into (5.7) and
using this to define R L ,M (s, k) for s ∈ (t1 + ∆, t2 − ∆), we then see that (5.8) holds
there.
   Finally we join the illuminated and transition zones by “matching” b̃ ,m and b ,m
in the overlapped regions (t1 + ∆/2, t1 + ∆) and (t2 − ∆, t2 − ∆/2) in a standard
way, i.e., re-defining b ,m (s) on [t1 − ∆, t2 + ∆] as χ (s)b̃ ,m (s) + (1 − χ (s))b ,m (s),
where χ ∈ C ∞ is a cut-off function: χ (s) ≡ 1 for s ∈ [t1 + ∆, t2 − ∆], χ (s) ≡ 0 for
s ≤ t1 + ∆/2 and s ≥ t2 − ∆/2.
   The extension into the (deep) shadow zone (t2 − 2π + ∆, t1 − ∆) is performed in
a similar way by employing results on extra-polynomial decay of the total wave field,
see e.g., [36, Sect. 2], [17, Sect. 1.9]. These results imply an asymptotic expansion of
the form (5.13) and (5.14) with all the coefficients d j (s) being identically zero, for
s ∈ (t2 − 2π + ∆/2, t1 − ∆/2). Combining this with (5.5) implies in fact that any
C ∞ continuation of b ,m into the shadow zone would suffice. Notice in passing that
although this argument is sufficient for the present proof, it can be further sharpened
to prove exponential, rather than extra-polynomial, decay in the deep shadow. This is
important later in the paper (see Theorem 6.5).                                           
   We make use of this theorem by deriving the following estimates for the derivatives
of V (s, k) with respect to s, which will be directly useful in our numerical analysis.
Theorem 5.4 For all n ∈ N ∪ {0} there exist constants Cn > 0 independent of k and
s such that for all k sufficiently large,
                    ⎧
                    ⎪ C ,                                                   n = 0, 1,
                    ⎨ n       n                                       
 |Dsn V (s, k)| ≤                                                                        (5.16)
                    ⎩ Cn 1 +
                    ⎪                k ( j−1)/3 (1 + k 1/3 |ω(s)|)− j−2 ,   n ≥ 2,
                               j=2

where ω(s) := (s − t1 )(t2 − s).
Proof Throughout this proof Cn denotes a generic constant independent of s and k
but possibly depending on n, whose value may change from line to line. Note first
that, by the properties of Z (see Theorems 5.1 and 5.2), we have

                                      Z (s) = h(s)ω(s),                                  (5.17)

where h is a smooth positive real function bounded away from zero on s ∈ [0, 2π ].

123

 exited 1 in 2817ms:
Syntax Warning: May not be a PDF file (continuing anyway)
Syntax Error (5): Illegal character <21> in hex string
Syntax Error (7): Illegal character <4f> in hex string
Syntax Error (9): Illegal character <54> in hex string
Syntax Error (10): Illegal character <59> in hex string
Syntax Error (11): Illegal character <50> in hex string
Syntax Error (14): Illegal character <68> in hex string
Syntax Error (15): Illegal character <74> in hex string
Syntax Error (16): Illegal character <6d> in hex string
Syntax Error (17): Illegal character <6c> in hex string
Syntax Error (21): Illegal character <68> in hex string
Syntax Error (22): Illegal character <74> in hex string
Syntax Error (23): Illegal character <6d> in hex string
Syntax Error (24): Illegal character <6c> in hex string
Syntax Error (26): Illegal character <6c> in hex string
Syntax Error (28): Illegal character <6e> in hex string
Syntax Error (29): Illegal character <67> in hex string
Syntax Error (30): Illegal character <3d> in hex string
Syntax Error (31): Illegal character <22> in hex string
Syntax Error (33): Illegal character <6e> in hex string
Syntax Error (34): Illegal character <22> in hex string
Syntax Error (40): Illegal character <68> in hex string
Syntax Error (51): Illegal character <74> in hex string
Syntax Error (52): Illegal character <69> in hex string
Syntax Error (53): Illegal character <74> in hex string
Syntax Error (54): Illegal character <6c> in hex string
Syntax Error: Couldn't find trailer dictionary
Syntax Error: Couldn't find trailer dictionary
Syntax Error: Couldn't read xref table

codex
The published 2007 paper confirms the normalized remainder in (11), the illuminated coefficient \(2i\alpha\cdot\nu\), and the analytic profile used near glancing. The force and complex backscatter estimates are consistent with those inputs. I’m finishing the joint fixed-point argument and the local matrix limit.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc "curl -L --fail --max-time 30 -s 'https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf' | pdftotext -layout -f 7 -l 12 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2528ms:
Syntax Warning: Invalid shared object hint table offset
Multiple scattering iterations for high-frequency scattering problems                277

                                              x
                         lim |x|1/2              , ∇u(x) − iku(x) = 0.             (2.2)
                        |x|→∞                |x|

For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K
(TE polarization in electromagnetics)

                           u(x) = −u inc (x) = −eikα·x , x ∈ ∂ K .                 (2.3)

As will be clear from the derivations that follow, extensions to other boundary
conditions are rather straightforward. The treatment of fully three-dimensional geom-
etries and vector scattering models (e.g. Maxwell’s equations) can be carried over
with a similar strategy. For these latter cases, however, the actual derivations are sig-
nificantly more involved and the results display some distinct characteristics; their
detailed discussion is therefore left for future work.
   The problem (2.1–2.3) can be recast in the form of an integral equation in a variety
of ways (see e.g. [12]). For our purposes, a most convenient form is that derived from
the Green identities, resulting in the equation

                              ∂G(x, y)                ∂u inc (x)
                η(x) −                 η(y) ds(y) = 2            , x ∈ ∂K          (2.4)
                               ∂ν(x)                   ∂ν(x)
                         ∂K


for the unknown density
                                                            
                                          ∂ u(y) + u inc (y)
                                   η(y) =                                          (2.5)
                                               ∂ν(y)

where ν(y) denotes the vector normal to ∂ K and exterior to K ,

                                                i (1)
                                  (x, y) =      H (k|x − y|)
                                                4 0

is the outgoing Green function and

                                              G = −2.

The solution of the integral equation (2.4) is not unique when the wavenumber k is an
internal resonance and thus, in practical implementations, a “combined field” integral
equation (CFIE) formulation
                                                            
                                         ∂G(x, y)
                       η(x) −                     + ikG(x, y) η(y) ds(y)
                                          ∂ν(x)
                                ∂K
                                                                
                                         ∂u inc (x)
                               =2                   + iku inc (x) , x ∈ ∂ K        (2.6)
                                          ∂ν(x)

                                                                              123
278                                                                                                             F. Ecevit, F. Reitich


                                      1000                                                      1000
 0
                                             500                                                 500




                           Re(η(x))




                                                                                  Im(η(x))
                                              0                                                    0
 −2
                                      −500                                                      −500

 −4                               −1000                                                         −1000
      −2     −1       0                            0       2        4     6                             0   2           4        6
                                                                θ                                                  θ

                                              30                                                 1000




                                                                                 Im(ηslow(x))
                              Re(ηslow(x))


                                                                                                  500
                                              15                                                   0

                                                                                                 −500
                                               0                                                −1000
                                                   0       2        4      6                            0   2           4        6
                                                                θ                                                   θ

Fig. 2 A single-scattering configuration: the incidence is a plane wave coming in from left and with wave-
number k = 400. Top row real and imaginary parts of the solution η(x) to (2.4) at x = (cos θ, sin θ ) plotted
against θ . Bottom row real and imaginary parts of ηslow as defined in (2.7)


is traditionally used [12]. For the sake of simplicity, the derivations that follow for
the asymptotic expansions of multiple scattering iterates (cf. Sect. 3) are based upon
(2.4), as these do not depend on its invertibility. Our numerical results, on the other
hand, rely upon an implementation of (2.6) to ensure the uniqueness of solutions.

2.2 High-frequency integral-equation method: single scattering [6]

As recognized in [6,7], the advantages of (2.4) over alternative formulations (e.g. such
as those based on the “indirect approach” [12]) in the numerical simulation of high-fre-
quency applications stem from the physical nature of the unknown density η (cf. 2.5).
Indeed, in the absence of multiple scattering, physical considerations suggest that the
actual current should oscillate in-sync with the incident radiation, which allows for
the pre-determination of its phase. More precisely, in this case, the current admits a
factorization

                                                       η(x) = ηslow (x) eikα·x                                                (2.7)

where ηslow is “slowly oscillatory” in the region of direct illumination (that is, its varia-
tions do not accentuate with increasing frequency therein) and, therefore, its numerical
approximation demands a significantly reduced number of degrees of freedom (see
Fig. 2). In fact, in case K is strictly convex, a very precise form of (2.7) has been
shown to hold [32], which provides accurate descriptions for the behavior of the slow
envelope in the illuminated and shadow regions

                                             ∂ K I L = {x ∈ ∂ K : α · ν(x) < 0}
                                             ∂ K S R = {x ∈ ∂ K : α · ν(x) > 0}

123
Multiple scattering iterations for high-frequency scattering problems                             279


Fig. 3 The regions outside a
convex object determined by an
incident field                                           Reflected                     Penumbra
                                                            Rays


                                           Incident                                 Deep
                                             Rays                                  Shadow



                                                         Reflected
                                                            Rays                       Penumbra




(see Fig. 3), and for the transition between these through the shadow boundaries

                              ∂ K S B = {x ∈ ∂ K : α · ν(x) = 0}.

To present this result, we need to introduce some relevant terminology from microlocal
analysis [24].

Definition 2.1 [Symbol classes of Hörmander] Let M be an open subset of R p , and
let be an open conic subset of M × Rq (i.e. (x, ξ ) ∈ implies (x, tξ ) ∈ when
t > 0). The symbol class of order µ ∈ R and type , δ ∈ [0, 1] of Hörmander, denoted
    µ
as S ,δ ( ), is defined to be the collection of all complex-valued functions a ∈ C ∞ ( )
such that, for any compact set W ⊂ and all multi-indices β, γ , the estimate
                             
                β γ          
               Dx Dξ a(x, ξ ) ≤ Cβ,γ ,W (1 + |ξ |)µ− |γ |+δ|β| , (x, ξ ) ∈ W c             (2.8)

holds for some constant Cβ,γ ,W where W c = {(x, tξ ) : (x, ξ ) ∈ W, t ≥ 1}. Note that,
        µ
if a ∈ S ,δ ( ), then

                                     γ                µ− |γ |+δ|β|
                               Dxβ Dξ a(x, ξ ) ∈ S ,δ                ( ).

  The condition (2.8) is clearly invariant for diffeomorphisms in the x variable,
                                                     µ
which allows for the extension of the definition of S ,δ ( ) to the case where M is a
p-dimensional C ∞ manifold [24]. In this case, fixing a C ∞ atlas of charts

                               {(Uα , χα )|χα : Uα ⊂ M → R p }

           β     γ
on M, Dx Dξ a(x, ξ ) stands for
                                 
                     γ                  γ
                Dxβ Dξ a(x, ξ ) = D βy Dξ a(χα−1 (y), ξ ) : (Uα , χα )
                                                                                   
                                         is any coordinate chart with χα (x) = y


                                                                                        123
280                                                                                  F. Ecevit, F. Reitich


and
                                                   
         β γ                       γ                         γ
        Dx Dξ a(x, ξ ) = max D βy Dξ a(χα−1 (y), ξ ) : D βy Dξ a(χα−1 (y), ξ )
                                             
                                    γ
                            ∈ Dxβ Dξ a(x, ξ ) .

Definition 2.2 [Asymptotic expansions in the sense of Hörmander] Let M be a
                                                                         ν
p-dimensional C ∞ manifold, an open conic subset of M × Rq , and a j ∈ S ,δj ( )
                                             µ
where ν j → −∞ as j → ∞. We say that a ∈ S ,δ ( ) admits the asymptotic expan-
sion
                                               ∞
                                               
                                       a∼            aj
                                               j=0

if
                                                      µ
                                  a−          ai ∈ S ,δj ( )
                                       i< j

for every j = 0, 1, 2, . . . where µ j = maxi≥ j 
                                                 νi and µ = µ0 . Moreover, the function
                                                       µ
a is uniquely determined modulo S −∞   ,δ ( ) = µ S ,δ ( ) and has the same property
relative to every rearrangement of the series a j .
     With these definitions we can now state the main results from [32].
Theorem 2.1 [32] Let K ⊂ R p be a compact, convex set with smooth boundary ∂ K
having all principal curvatures everywhere positive. Then the asymptotic behavior of
ηslow (x) = ηslow (x, k) is as follows:
 (i) On the illuminated region ∂ K I L , ηslow (x, k) belongs to S1,0
                                                                  1 (∂ K I L × (0, ∞))

     and admits the asymptotic expansion [32, equation (1.15)]
                                                     
                                  ηslow (x, k) ∼            k 1− j a j (x)                         (2.9)
                                                      j≥0

       where a j (x) are complex-valued C ∞ functions. More precisely (cf. Defini-
       tion 2.2), for any N ∈ N ∪ {0} the difference

                                                              
                                                              N
                           r N (x, k) = η   slow
                                                   (x, k) −         k 1− j a j (x)
                                                              j=0

                   −N
       belongs to S1,0 (∂ K I L × (0, ∞)), and thus it satisfies the estimates
                            β n           
                            D D r N (x, k) ≤ Cβ,n,S (1 + k)−N −n                               (2.10)
                              x   k

       on any compact subset S of ∂ K I L for any multi-index β and n ∈ N ∪ {0}.

123
Multiple scattering iterations for high-frequency scattering problems                                     281


(ii) Moreover, in a vicinity of the shadow boundary ∂ K S B , ηslow (x, k) admits the
     asymptotic expansion [32, Theorem 9.27]
                                          
                     ηslow (x, k) ∼                k 2/3−2 p/3−q b p,q (x)  ( p) (k 1/3 Z (x))        (2.11)
                                          p,q≥0


      where b p,q and  are complex-valued C ∞ functions and Z is a real-valued
      C ∞ function that is positive on ∂ K I L , negative on ∂ K S R , and vanishes pre-
      cisely to first order on ∂ K S B . Moreover, the function  admits the asymptotic
      expansion [32, Lemma 9.9]

                                                  ∞
                                                  
                                     (τ ) ∼             c j τ 1−3 j as τ → ∞,
                                                   j=0


      and  is rapidly decreasing in the sense of Schwartz as τ → −∞; that is, for
      all N , n ∈ N ∪ {0},
                           ⎧                                  ⎫
                           ⎨             
                                         N −1                 ⎬
                     Dτn       (τ ) −          c j τ 1−3 j       = O(τ 1−3N −n ) as τ → ∞             (2.12)
                           ⎩                                  ⎭
                                         j=0


      and

                                    Dτn (τ ) = O(τ −N )              as τ → −∞.                       (2.13)

   Note that, on account of Definition 2.2, the asymptotic expansion (2.11) means
that, for any P, Q ∈ N ∪ {0}, the difference

                                                  
                                                  P,Q
        R P,Q (x, k) = ηslow (x, k) −                    k 2/3−2 p/3−q b p,q (x) ( p) (k 1/3 Z (x))
                                                 p,q=0

                −µ
belongs to S2/3,1/3 , µ = min {2P/3, Q}, in a vicinity of the shadow boundary and
thus
                       β n             
                       D D R P,Q (x, k) ≤ Cβ,n (1 + k)−µ−2n/3+|β|/3
                           x    k

for any multi-index β and n ∈ N ∪ {0}. As it turns out [16], this result can be combined
with that in (2.9) and with the exponential decay of ηslow in the deep shadow to deliver
the following corollary [16, Corollary 5.3].

Corollary 2.1 [16] Let K ⊂ R2 be a compact, strictly convex set with smooth
boundary ∂ K . Then the functions b p,q (x) can be suitably extended so that ηslow (x) =
ηslow (x, k) admits the asymptotic expansion (2.11) over the entire boundary ∂ K .


                                                                                                  123
282                                                                    F. Ecevit, F. Reitich


Remark 2.1 We note in connection with Corollary 2.1 that [16, Corollary 5.3] actually
states that
                        r             
                        D R P,Q (x, k) ≤ Cβ (1 + k)−µ+r/3 .
                          x


However, Corollary 2.1 as stated above follows exactly as in the proof of [16, Corollary
5.3] by noting that [16, inequality (5.14)] therein has the more general form (2.10)
above.

   As was shown in [6], the representations (2.7), (2.9) and (2.11) can be used as the
basis for an efficient (spectral) numerical scheme for the solution of the scattering
problem, which can deliver answers within any prescribed accuracy in frequency-
independent computational times. The procedure is based on the determination of the
slow envelope ηslow which, from (2.4) and (2.7), clearly solves

                 ∂G(x, y) ikα·(y−x) slow
ηslow (x) −              e         η (y) ds(y) = 2ik α · ν(x), x ∈ ∂ K . (2.14)
                  ∂ν(x)
            ∂K

The method of [6] relies on the iterative solution of a discretized version of (2.14),
which reduces the problem to (1) the determination of an appropriate finite-
dimensional representation of the unknown ηslow and (2) the design of an effective
quadrature formula for the integral in the left-hand side. The expansions (2.9) and
(2.11) provide the theoretical grounds to resolve the first problem: the discretization
is chosen to be equispaced, and frequency-independent, in the illuminated region and
it is refined in a neighborhood of the shadow boundaries to capture the corresponding
boundary layers. In accordance with (2.11), this neighborhood covers a region of size
proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (rapidly decaying) contributions
arising from the remaining, deep shadow region (cf. 2.13). Moreover, equations (2.12–
2.13) guarantee that a fixed, frequency-independent number of points can be placed
in these transition regions to obtain uniformly accurate solutions.
    The integration scheme, on the other hand, is based on an error controllable
extension of the Method of Stationary Phase [5]. More precisely, the non-oscillatory
nature of ηslow and the asymptotic behavior [20]

           G(x, y) = −2(x, y)
                      i
                   = − H0(1) (k|x − y|)
                      2
                         i         2
                    ∼−                   eik|x−y|−iπ/4 as k → ∞, x = y,
                         2    π k|x − y|

allows for the complete determination of the phase of the integrand in (2.14) for each
fixed value of the “target point” x. And, as shown in [6], this can be used to suitably
localize the integral around critical points (i.e. singular points of the integrand, and

123

codex
The remaining checks pass: the joint fixed point matches all four real observables, the current comparison preserves the original physical phases, and the local matrix limit has a uniformly positive smallest eigenvalue. I found no errors, gaps, or prohibition violations. I’m writing the `"correct"` verdict now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..24d435b87f12f5efb43e15f4b83cf03fb498584a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..24d435b87f12f5efb43e15f4b83cf03fb498584a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..24d435b87f12f5efb43e15f4b83cf03fb498584a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..24d435b87f12f5efb43e15f4b83cf03fb498584a
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T140700Z_5359a8952dbd/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
187,614
{
  "verification_report": {
    "summary": "Verified the self-contained statement and Sections A–G sequentially by text-only reasoning. Section A correctly establishes positive curvature, embeddedness, strict convexity, the reference support gap, the moment identities, and the nonzero Jacobian determinant 2560εδ.\n\nExternal-reference checking began with arXiv theorem search, which returned no matching statements, and continued with web retrieval of the cited sources. The incidence-explicit expansion was checked in [Ecevit–Reitich, preprint 137/2006, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf). The normalization, entire glancing profile, remainder (11), and illuminated matching coefficient were checked in [Domínguez–Graham–Smyshlyaev 2007, Theorem 5.1 and Corollary 5.3, pp.493–498](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). The published hypotheses, global extension, and physical-current interpretation were also checked in [Ecevit–Reitich 2009, Section 2.2](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf). The proof applies these results to two fixed bodies through exact rotations and frequency scaling; their hypotheses and conventions match.\n\nSections C–D correctly obtain the integrated O(log(2+κ)/κ) pressure error and the complex backscatter expansion, including its sign, phase, and O(κ^(-1)) error. Section E establishes continuity and a continuous self-map of the stated compact convex product. Its joint fixed point simultaneously balances both force components and the backscatter modulus and phase, with the claimed parameter rates. Fact f6548348a72fbee7 was read: its identities apply, and its statement has no inherited unproven conditional premise. These identities yield (2), while support stability gives strict nesting.\n\nSection F correctly controls the endpoint positions, support jets, and actual complex currents without independent phase normalization. Section G has the correct scaling in (7): its trace converges to (24), and its complex anisotropic component vanishes by nonstationary integration by parts. The nonzero analytic profile and the nonnegative nonzero cutoff give a continuous strictly positive limiting scalar, uniformly over the compact weight and direction parameters. Thus (8) follows. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
