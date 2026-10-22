# Complete fixed-original-knobs forward proof

execution_backend: PHAROS. stage11r2b round37.
Status: AUTHOR_UNVERIFIED. This is the internal proof of S.md.
There is no new verifier verdict. The accepted source identities are
edd0edcc980e8fcc, be009316fe50f7a8, 9c6765dbbdd8695f and
edce6d1507222d53, with 0344a2af43a272ae used only for the stated
eligible specialization. No unaccepted result is a premise.
All unnamed constants depend on the one frozen finite design and
fixed separated supports, and are independent of small positive h.

## 1. Native inputs and the precise independent parameter restriction

Write t=t_h. Use the exact reference spaces V_h,W_h and real moments
ℓ_j from S. The full cavity kernel has dimension three; W_h contains
every other cavity, tube, exterior and spherical mode. Norms are the
ambient H¹(B_T) norm, using zero extensions through reference material.

From accepted be009316fe50f7a8 P§§4–8, at the actual real root u_h
the symmetric outgoing form B^0=B_h(0,u_h) and its moment-normalized
lifts w_j^0 and complementary field v^0 satisfy

    ||(B^0|_(W_h×W_h))^-1||≤C,
    ||w_j^0||_(H¹)+||v^0||_(H¹)≤C,
    Re Z^0=t² A_m,                       |u_h|≤Ch³.      (1.1)

The complete physical aperture sets A_h⊂Γ_C have area at most Ch².
At this same root, the complete measures

    μ_j^0=t^-1 Tr_(A_h)w_j^0 dS

have uniformly bounded total variation. Their masses converge to the
fixed finite row entries at the mouth centers. These are the relative
same-root conclusions be009 (7.3)–(7.5), not absolute errors divided
by the exponentially small t. Outside C the exact lift representation
is

    t^-1 w_j^0(x)=∫_(A_h) P_y^C(x)dμ_j^0(y).            (1.2)

The complete ordinary far-field matrix Fhat^0=t^-1F^lift(0) converges
to that of the finite three-column receiver H^m. Its full Gram
G^m=(H^m)^∞* (H^m)^∞ has least eigenvalue g_m>0. Thus for one
sufficiently small h interval,

    ||Fhat^0||_(C⁰(S²))≤C,
    (Fhat^0)*Fhat^0≥(g_m/2)I,
    M^0=t^-2Z^0=A_m-ik(Fhat^0)*Fhat^0.                 (1.3)

All three columns and all Gram cross terms are part of (1.3).
The accepted seed originally uses a ch² complex-control ball to
transfer its relative traces to u_h=O(h³). We use that result only
at its accepted baseline. No f derivative of that limiting argument
is taken.

The accepted R35 fact edd0edcc980e8fcc contains a larger independent
coefficient family (f,s), u=u_h+t²s, before choosing a retuning branch.
Its S7 and P§§1–4 concern that product family. Its P(6.1)–(6.7)
identify the full source, load and real-parameter Gram before retuning.
The new family here is exactly the slice s=0. In particular no
implicit equation Re M=A_m is imposed as f varies.

We give the carrying estimates explicitly below, both to check that
restriction and to identify each use of the accepted proof. This is
not a substitution of the new map name into R35 S5. The final inverse,
physical reconstruction, derivatives and Taylor conclusion for this
different slice are established in §§4–8.

For the first local factor, the entire collar N is separated from
all mouth neighborhoods. The fixed-wall full Green/Poisson kernel
from accepted 9c6765dbbdd8695f Part I §2 is jointly smooth off the
diagonal, including separated boundary derivatives. The housing C
has a smooth complete wall and connected exterior, as required there.
Consequently the kernel in (1.2) and its first x derivatives are
bounded on the fluid side of N, for every source point in A_h.
The total-variation bound gives

    ||w_j^0||_(H¹(N))≤Ct.                              (1.4)

The zero trace on the housing wall makes its zero extension H¹;
no weak derivative jump is created. This is also the precise local
input proved in accepted R35 P(1.5). It is stronger than distant
collar convergence and is not obtained from that convergence alone.

## 2. Legal chart, complete complement, and both local lift factors

The prescribed ambient extension satisfies
||V_f||_(C²)≤C||f||_E. For a fixed small radius,
||DV_f||∞<1/2. For each x', the equation x=x'-V_f(x) is a
contraction on R³, giving the inverse of Φ_f. Its derivative is
invertible with positive determinant. The path Id+τV_f is an
ambient isotopy for 0≤τ≤1. Smooth f gives smooth maps and inverses.

The support of V_f and the support of T_(u_h)-Id are disjoint,
including their relevant images, after fixed collars have been
chosen as in accepted R35 P§2. Thus their composition has the
coefficient expression

    Θ_h(f)=Id+V_f+W_(u_h),   W_u=T_u-Id.                (2.1)

No spatially nonanalytic cutoff is evaluated at a complex point.
The maps fix all mouth, route and rounding neighborhoods, every
tuning support during the f motion, and neighborhoods of ∂B and
the enclosing sphere. They map the complete material, wall and
own exterior onto their complete images. All CB connectedness,
boundedness, embeddedness and one-sidedness properties follow
from the accepted base geometry and ambient isotopy.

They also fix B as a set. To check this explicitly, their support
lies compactly inside B and they are identity outside it; injectivity
and surjectivity then imply Θ_h(f)(B)=B. Therefore they take the
accepted connected B\closure(D_(h,0)) onto the full new shell.
No bounded fluid piece is omitted.

Use the admissible fixed auxiliary torus C_a and ambient cutoff
already chosen in R35: its meridional radius exceeds that of C by
a positive a<δ/4, the ambient support lies strictly inside C_a,
and a fixed graph radius keeps all moved materials inside C_a.
At f=0 the tuned materials lie in closure(C); on the
moved exposed patch their displacements are bounded by C||f||_E.
Consequently

    dist(closure(D_h^fix(f)),∂B)≥δ-a≥δ/2.              (2.2)

The original R35 choice of a already pays the complex-kernel margin
recalled in §3. Only the f radius may be reduced here; the given
ambient chart, support and cutoffs are not changed.

Let J_f=det DΘ_h(f) and K_f=J_f(DΘ_h(f))^-1(DΘ_h(f))^-T.
Write the entire pulled form as

    B(f)(v,z)=∫_(B_T)(K_f∇v·∇z-k²J_fvz)
                    -〈Λ_TTr v,Tr z〉.                 (2.3)

It is complex bilinear and symmetric. The sphere operator contains
all its modes. The original load
L_p(z)=〈∂_r p-Λ_Tp,Tr z〉 is independent of f because the actual
incident plane and the physical coordinates near the sphere are fixed.

On the complexification E_C, the coefficient maps in (2.3) are
holomorphic on a radius independent of h. Indeed the matrix inverse
of I+DV_f+DW_(u_h) is a norm-convergent geometric series, the
determinant is a polynomial, and the factors are uniformly bounded.
Their parameter derivatives are bounded in L∞ by the E norm.
These complex parameters describe forms on a real reference domain.
No physical complex material is defined.

Since the f perturbation is supported entirely in N, ΔB=B(f)-B^0
obeys exactly

    |ΔB(v,z)|≤C||f||_E||v||_(H¹(N))||z||_(H¹(N)).       (2.4)

The complete W_h inverse in (1.1), followed by a form-norm Neumann
series, gives a holomorphic inverse Q(f) on a fixed complex ball:

    Q(f)=(B(f)|_(W_h×W_h))^-1,       ||Q(f)||≤C.         (2.5)

This uses only the complement inverse. It does not apply a
h-uniform Neumann argument to the full resonant outgoing operator.

The lifts w_j(f) and complementary field v(f) in S now exist
uniquely and depend holomorphically on f. Their moments are fixed.
The difference d_j=w_j(f)-w_j^0 is in W_h and satisfies

    B(f)(d_j,z)=-ΔB(w_j^0,z),    z in W_h.
    
By (1.4), (2.4) and (2.5),

    ||d_j||_(H¹)≤Ct||f||_E,
    ||w_j(f)||_(H¹)≤C,
    ||w_j(f)||_(H¹(N))≤Ct.                             (2.6)

These are uniform estimates on the entire complex ball, not only
first-order estimates at zero. They are precisely the s=0 specialization
of the independent R35 (3.1)–(3.2). Both lifts in the next pairing
are now locally O(t).

Orthogonality, fixed moments and symmetry imply

    B(f)(w_i(f),w_j(f))=B(f)(w_i(f),w_j^0),
    B^0(w_i(f),w_j^0)=B^0(w_i^0,w_j^0).

Thus the complete two-sided identity is

    Z_ij(f)-Z_ij(0)=ΔB(w_i(f),w_j^0).                  (2.7)

Equations (1.4), (2.4) and (2.6) give

    ||Z(f)-Z(0)||≤Ct²||f||_E.                          (2.8)

The actual varying real part satisfies
||Re M(f)-A_m||≤C||f||_E; it is not set equal to A_m.
The identity contains every complement feedback because both w_i
are the exact moment-normalized lifts for their respective forms.

The complementary difference e=v(f)-v^0 belongs to W_h and obeys

    B(f)(e,z)=-ΔB(v^0,z),
    ||e||_(H¹)≤C||f||_E,          ||v(f)||_(H¹)≤C.       (2.9)

Its entire load and background are retained. No small local factor
is required or claimed for v^0 in this estimate.

For completeness, the ambient fixed-surface trace
H¹(B_T)→H^(1/2)(Γ_C)→L⁴(Γ_C) has a fixed norm. This is the trace
bound used in accepted be009 P§§4,7 and R35 P(3.6). Hölder on
|A_h|≤Ch² and (2.6) give

    t^-1||Tr_(A_h)(w_j(f)-w_j^0)||_(L¹)
                             ≤Ch^(3/2)||f||_E.         (2.10)

The ambient maps are identity near A_h, including the physical
area element. Thus (2.10) is for the entire physical trace density.
The moving artificial housing Φ_f(C) has the same apertures, and
the exact exterior lift representation is on its actual exterior.
We do not use an unchanged housing kernel to estimate moving-wall
receivers: that would miss a contribution of order ||f||_E.

The maps

    d_j/t in H¹(B_T),       v in H¹(B_T),
    M=Z/t² in C^(3×3),
    t^-1Tr_(A_h)d_j in L¹(A_h)                           (2.11)

are bounded and holomorphic on a fixed complex E_C ball; the last
bound includes h^(3/2). Shrink to half the ball. To make the
Banach derivative statement explicit, for q≤4 unit directions
a_1,...,a_q and a base in that half ball, choose a polydisc
|ζ_i|<ρ/(4q) so that f+Σζ_i a_i stays in the larger ball.
Cauchy's integral formula bounds each mixed coefficient by the
supremum times the product of reciprocal radii. The coefficient
series from (2.3),(2.5) is norm-convergent, so these are continuous
Fréchet derivatives. Therefore every derivative of (2.11) through
order four is uniformly bounded, and the last map keeps h^(3/2).
This pays (S7). It also shows why unscaled cavity-control
derivatives, which were not requested, would be a different problem.

## 3. Same original complex observation, full receivers and original load

We use the fixed observation operator justified in accepted R35
P§4, recording its actual domain. The seed be009 P§1 chose η with
positive kernel margin on O_(2η). On the compact closure of
O_(3η/2), its free kernel has

    Re((z-y)·(z-y))>0

with a uniform positive margin for y∈Γ_C. The fixed positive a
chosen in R35 and reused in §2 keeps this margin for y∈Γ_(C_a).
The branch sqrt((z-y)·(z-y)) positive on the real separated set
defines a single-valued holomorphic free kernel there.

The complete exterior Dirichlet inverse and boundary regularity of
accepted 9c6765 Part I §0 and edce6 part 1 apply to the one fixed
smooth torus C_a with connected exterior. No interior spectral
nonresonance hypothesis is needed. With its material-outward DtN
Λ_a, the complete Poisson kernel is

    P_y^a(z)=∂_(ν_y)Φ_k(z-y)
                   -Λ_a[Φ_k(z-·)|_(Γ_(C_a))](y).       (3.1)

The separated free boundary function has uniformly bounded
derivatives in y of every fixed order and is holomorphic in z.
The bounded fixed solver and its boundary estimates preserve that
holomorphy and bound (3.1) in a sufficient y Sobolev norm. Hence
duality against H^(1/2)(Γ_(C_a)) yields the complete original
complex observation bound. Green representation on one fixed
outer sphere yields the ordinary far field, with kernel
exp(-ikθ·x) and its normal derivative for all θ∈S². Therefore

    O_a z=Obs(E_(C_a)[Tr_(Γ_(C_a))z]),
    ||O_a z||_Y≤C||z||_(H¹(B_T)).                      (3.2)

There is no angular cutoff and the 4π in the Y norm is retained.
This uses the original O_η, not a reduced tube or real-trace
surrogate. The auxiliary C_a is an evaluation surface only.

All lifts are homogeneous and outgoing outside C_a: tests there
have zero cavity moments, the coefficients are Euclidean, and the
complete sphere condition is outgoing. The same statement holds
for complex coefficient parameters. Both ambient maps are identity
there. Thus O_a w_j is their actual observed exterior field.
The complementary solution carries the original incident plane;
outside C_a it equals the actual total field U_(C_a) plus the
outgoing solution of its trace on Γ_(C_a). Denote the fixed affine
observation of U_(C_a) by V_aux. Then define

    H=t^-1O_a(w_1,w_2,w_3),      V=V_aux+O_a v,
    β=t^-1(L_p(w_1),L_p(w_2),L_p(w_3))^T.             (3.3)

At zero, (1.2) and the separated observer kernel give
||O_a w_j^0||_Y≤Ct. Equations (2.6) and (3.2) give the bounded
normalized receiver and its differences. The original-plane
Wronskian at the seed root gives b^0=4πF^lift(0)(-d), so β(0)
is bounded by (1.3). Its difference is the fixed bounded
functional L_p applied to d_j/t. Consequently, on the complex
ball before any physical inverse is taken,

    ||H||+||V-V_aux||_Y+|β|+||M||≤C,
    ||H(f)-H(0)||+|β(f)-β(0)|+||M(f)-M(0)||
                                      ≤C||f||_E.       (3.4)

The norm of H is C³→Y, where C³ denotes the three-component
coefficient space. The Banach argument for (2.11) bounds all
Fréchet derivatives in (3.4) through order four on a smaller
fixed ball. These are exactly the independent prebranch
quantities of accepted R35 (4.4).

At no point is w_j^0/t bounded in the full cavity H¹ norm:
that norm can grow like t^-1. Only its known baseline exterior
receiver and the full lift DIFFERENCE d_j/t have been bounded.
This distinction retains the physical resonant amplification.

## 4. Varying-real-Schur inverse and exact physical reconstruction

For every z∈V_h, the fixed moment decomposition is
z=Σ_iℓ_i(z)w_i+z_perp, z_perp∈W_h. Symmetry and orthogonality give

    B(w_j,z)=Σ_iZ_ijℓ_i(z),
    B(v,z)=L_p(z)-Σ_i b_iℓ_i(z),      b_i=L_p(w_i).     (4.1)

For smooth real f, set w_j^phys=w_j∘Θ_h(f)^-1,
v^phys=v∘Θ_h(f)^-1 and σ_i=(φ_i/J_f)∘Θ_h(f)^-1.
The actual equations include all moment sources:

    -(Δ+k²)w_j^phys=Σ_i Z_ijσ_i,
    -(Δ+k²)v^phys=-Σ_i b_iσ_i.                         (4.2)

The sources are supported in the actual cavity. Since u_h is fixed
and Φ_f is identity there, σ_i itself is independent of f in this
particular family; Z and b are not. Formula (4.2), rather than
homogeneous lifts inside the cavity, is used throughout.

The complete sphere Wronskian is unchanged by the interior maps.
With the ordinary far-field columns F^lift, it gives exactly

    b_j=4π(F^lift)_j(-d).                              (4.3)

This is the load identity of accepted be009 P§5 and R35 (6.4).
The sphere is outside every moment source. Its incoming factor is
the prescribed p, so (4.3) cannot be replaced by free three-component
data or independently chosen mouth loads.

For a vector zeta∈C³, set w_zeta=Σ_j zeta_j w_j. Its moment vector
is zeta, and the real densities defining ℓ_i imply
ℓ_i(conjugate(w_zeta))=conjugate(zeta_i). By (4.1),

    B(w_zeta,conjugate(w_zeta))=zeta*Z zeta.

For real f the volume coefficients J_f,K_f are real. The imaginary
part of this form is minus the complete outgoing flux on the
sphere, namely -k||F^lift zeta||_(L²(S²))². Polarization gives

    (Z-Z*)/(2i)=-k(F^lift)*F^lift.

Since Z^T=Z, its Hermitian imaginary part is entrywise real
symmetric. Therefore

    G=(F^lift)*F^lift is real symmetric,
    Z=Re Z-ikG,
    M=A(f)-ikGhat(f),          A(f)=Re M(f).             (4.4)

These identities also hold for real E parameters by continuity
from smooth functions, or directly by weak energy. No radiation
positivity for complex parameters is invoked.

The full normalized far-field Fhat is a bounded component of H.
By (3.4),

    ||Fhat(f)-Fhat(0)||_(L²)≤C||f||_E.

If K_F bounds ||Fhat(0)||_(L²), the elementary matrix estimate is

    ||Ghat(f)-Ghat(0)||
       ≤(2K_F+C||f||_E)C||f||_E.                       (4.5)

Choose an independent positive r so the right side is at most
g_m/4 for ||f||_E<r. Then (1.3) gives

    Ghat(f)≥(g_m/4)I                                  (4.6)

on the whole real ball for every h in the common interval.
Every cross term enters (4.5); no individual receiver positivity
or diagonal substitute is used.

The actual varying A(f) is real symmetric. For any zeta∈C³,
zeta*A(f)zeta is real, regardless of how A depends on f. Thus

    |zeta*M(f)zeta|
       ≥|Im(zeta*M(f)zeta)|
       =k zeta*Ghat(f)zeta
       ≥(kg_m/4)|zeta|².

Cauchy–Schwarz implies |M(f)zeta|≥(kg_m/4)|zeta|. In dimension
three this gives invertibility and

    ||M(f)^-1||≤R_*=4/(kg_m).                          (4.7)

This proves the required inverse for the fixed-knob slice with
A(f) varying. It uses neither Re M=A_m away from zero nor the
vanishing of any derivative of A. The raw Z=t²M inverse still
has its t^-2 normalization, and no uniform full forcing inverse
has been asserted.

Define

    c(f)=M(f)^-1β(f),            α(f)=t^-1c(f).         (4.8)

Then Zα=b exactly. Substituting (4.8) into (4.2) cancels every
source. The field

    U=v^phys+Σ_jw_j^physα_j                            (4.9)

has zero trace on the complete wall, solves homogeneous Helmholtz
on the entire own exterior, and has the original coefficient-one
incident plane and an outgoing scattered part. Complete exterior
uniqueness, accepted edce6d1507222d53 part 1, identifies (4.9)
with the actual U_(D_h^fix(f)) everywhere in that exterior.
In particular on the fixed observation pair,

    Uobs(f)=V(f)+H(f)c(f).                             (4.10)

All three resonant coefficients, full background and large
cavity amplitudes remain. Equations (4.1)–(4.10) are a physical
reconstruction for every smooth real f in the common ball;
they are not a finite-dimensional model postulated in place of
the scattering field.

The normalized complex-matrix Neumann observation in author R36
P§3 is consistent with this proof: (2.8) and the bounded inverse
at zero would give it after an additional fixed shrink. We do
not need that author claim or a physical interpretation of a
complex Gram. The real energy proof (4.4)–(4.7) already covers
the entire chosen real parameter ball.

## 5. Actual inverse and product derivatives through order three

All differentiations in the rest of the proof hold u exactly equal
to u_h. They are derivatives of the independent f family constructed
above, not derivatives along a retuned branch with terms deleted.

On a slightly larger real ball than the eventual conclusion ball,
(3.4) gives uniform bounds through order three for H,V-V_aux,β,M.
The Gram positivity (4.6) and inverse bound (4.7) hold throughout
that ball. Matrix inverse differentiability follows directly from

    R(f+e)-R(f)=-R(f+e)[M(f+e)-M(f)]R(f),
    R=M^-1.                                           (5.1)

For example, (5.1) first gives continuity and a Lipschitz bound,
then division by a scalar increment and the C¹ remainder of M gives

    R_[a]=-R M_[a] R.

Further differentiation is justified because every factor is
continuous and differentiable. For complete clarity the second
and third derivatives are

    R_[a,b]=R M_[a]R M_[b]R+R M_[b]R M_[a]R
                                           -R M_[a,b]R,

    R_[a,b,e]=-R M_[a,b,e]R
       +Σ_(I,J) R M_[I] R M_[J] R
       -Σ_(i,j,l) R M_[i]R M_[j]R M_[l]R.             (5.2)

In the middle sum, (I,J) ranges over the six ordered complementary
splits of {a,b,e} of sizes (2,1) or (1,2). In the last sum,
(i,j,l) ranges over all six permutations of (a,b,e).
This includes derivatives of every occurrence of the inverse.
Continuity of these formulas proves C³, not merely directional
differentiability. Their norms are bounded uniformly by (3.4),(4.7).
No extension of real physical positivity to complex f is used.

It is convenient to retain the complete coefficients through
Mc=β. With brackets denoting f derivatives at any base,

    c_[a]=R(β_[a]-M_[a]c),

    c_[a,b]=R(β_[a,b]-M_[a,b]c
                       -M_[a]c_[b]-M_[b]c_[a]),

    c_[a,b,e]=R(β_[a,b,e]-M_[a,b,e]c
       -M_[a,b]c_[e]-M_[a,e]c_[b]-M_[b,e]c_[a]
       -M_[a]c_[b,e]-M_[b]c_[a,e]-M_[e]c_[a,b]).      (5.3)

These are full derivatives of the exact load equation. They retain
the variations of the real Schur part as well as the Gram part.

Here is a quantitative bound that pays every product. Increase
K≥1 so it bounds all derivatives of M,β,H,V-V_aux through order
three on this ball, in their relevant multilinear norms. Let
C_0=R_*K and recursively put

    C_1=R_*K(1+C_0),
    C_2=R_*K(1+C_0+2C_1),
    C_3=R_*K(1+C_0+3C_1+3C_2).                         (5.4)

Equations (4.8),(5.3) give |c|≤C_0 and
||D^j c||≤C_j, j≤3, with no omitted t factor.

Differentiate the actual observation (4.10). The first and second
derivatives are

    Uobs_[a]=V_[a]+H_[a]c+Hc_[a],
    Uobs_[a,b]=V_[a,b]+H_[a,b]c
                    +H_[a]c_[b]+H_[b]c_[a]+Hc_[a,b]. (5.5)

The third derivative is

    Uobs_[a,b,e]=V_[a,b,e]+H_[a,b,e]c
       +H_[a,b]c_[e]+H_[a,e]c_[b]+H_[b,e]c_[a]
       +H_[a]c_[b,e]+H_[b]c_[a,e]+H_[e]c_[a,b]
       +Hc_[a,b,e].                                  (5.6)

Thus valid uniform bounds for derivative orders 1,2,3 are

    K(1+C_0+C_1),
    K(1+C_0+2C_1+C_2),
    K(1+C_0+3C_1+3C_2+C_3),                           (5.7)

respectively. The constant incident field in V_aux has derivative
zero, and all varying complementary terms remain.

For nonsmooth f∈E, formulas (2.3),(2.5),(4.8),(4.10) define the
Banach extension. They agree with the actual material observations
for every smooth f, by §4. The maps are continuous, their derivatives
are continuous, and smooth functions are dense in E. This proves
the claimed C³ extension and its unique value on that dense set.
We assert legal C∞ material only for smooth f. All differentiations
are in the exact original Y pair.

## 6. Complete fixed-u Hessian at every base, including geometric coefficients

We now make the second derivative in (5.5) independently inspectable
from the full finite-h variational problem. Fix a real base f in the
ball. All objects on the right below are evaluated at this f.

Let B_[a]=D_fB(f)[a] and B_[a,b]=D_f²B(f)[a,b].
These contain only the fixed-u geometric derivatives; no tuning
profile moves. To specify the full geometric coefficient, set

    T=DΘ_h(f),       S=T^-1,       J=det T,
    X_a=DV_a,        X_b=DV_b.

Here V_a,V_b are the ambient extensions of directions a,b, not the
observed background. The chart is affine in f, so T_[a,b]=0.
Finite matrix differentiation gives

    S_[a]=-S X_a S,
    S_[a,b]=S X_a S X_b S+S X_b S X_a S,
    J_[a]=J tr(S X_a),
    J_[a,b]=J{tr(S X_a)tr(S X_b)-tr(S X_a S X_b)}.       (6.1)

For K=JSS^T, the complete derivatives are

    K_[a]=J_[a]SS^T+J(S_[a]S^T+S S_[a]^T),

    K_[a,b]=J_[a,b]SS^T
       +J_[a](S_[b]S^T+S S_[b]^T)
       +J_[b](S_[a]S^T+S S_[a]^T)
       +J(S_[a,b]S^T+S_[a]S_[b]^T
                    +S_[b]S_[a]^T+S S_[a,b]^T).       (6.2)

Insert (6.1)–(6.2) into (2.3): B_[a] has volume coefficients
K_[a],J_[a], and B_[a,b] has K_[a,b],J_[a,b], with the same
-k² sign on the mass term. The sphere term has zero derivative.
All these derivatives are supported in N and are bounded by the
products of the relevant E norms. In particular an affine ambient
graph does not imply B_[a,b]=0.

The lift derivatives w_j,[a] and w_j,[a,b] lie in W_h because
the moments are fixed. They are uniquely determined on the
ENTIRE complement by

    B(w_j,[a],z)=-B_[a](w_j,z),

    B(w_j,[a,b],z)=-B_[a,b](w_j,z)
       -B_[a](w_j,[b],z)-B_[b](w_j,[a],z),
                                                    z∈W_h.       (6.3)

The complementary background derivatives obey

    B(v_[a],z)=-B_[a](v,z),

    B(v_[a,b],z)=-B_[a,b](v,z)
       -B_[a](v_[b],z)-B_[b](v_[a],z),
                                                    z∈W_h.       (6.4)

There is no derivative of L_p; its evaluation on the varying
lifts, however, does have derivatives. Define

    H_[a]=t^-1O_a w_[a],
    H_[a,b]=t^-1O_a w_[a,b],
    V_[a]=O_a v_[a],           V_[a,b]=O_a v_[a,b],
    β_[a]=t^-1L_p(w_[a]),     β_[a,b]=t^-1L_p(w_[a,b]). (6.5)

The operator O_a in (6.5) uses the fixed auxiliary torus, so its
own derivative is zero. Moving receiver geometry is contained in
w_[a],w_[a,b]; no receiver derivative is discarded.

Moment orthogonality yields the exact Schur derivatives

    Z_[a],ij=B_[a](w_i,w_j),

    Z_[a,b],ij=B_[a,b](w_i,w_j)
       +B_[a](w_i,[b],w_j)+B_[a](w_i,w_j,[b]).          (6.6)

Their symmetric version is

    Z_[a,b],ij=B_[a,b](w_i,w_j)
       -B(w_i,[b],w_j,[a])-B(w_i,[a],w_j,[b]),          (6.7)

by (6.3). This exhibits both complete complementary resolvents
and makes the symmetry in a,b explicit. All bilinear pairings
in (6.6)–(6.7) have no complex conjugation.

At f=0, (6.6) also has the physical exposed-wall form

    Z_[a],ij=∫_P a κ_iκ_j dS,
    κ_j=∂_(ν_C)w_j^0|P.                              (6.8)

For the sign, on the source-free support of V_a the first form
variation is the divergence of

    V_a(∇w_i·∇w_j-k²w_iw_j)
       -(V_a·∇w_i)∇w_j-(V_a·∇w_j)∇w_i.

At the inner fluid boundary its outward normal is -ν_C. The zero
Dirichlet traces reduce the boundary flux to +aκ_iκ_j. The compact
support removes outer terms. This is the same calculation as
accepted R35 (8.2), now used for fixed u. It demonstrates concretely
that

    A_[a],ij=t^-2 Re∫_P aκ_iκ_j dS

is generally a retained quantity, not a zero imposed by a tuning
constraint. There is no need to assert it is nonzero for the
particular chosen design.

Put F=Fhat for the following two identities only, and use * for
the full L²(S²) adjoint. Real-parameter differentiation of (4.4)
gives

    Ghat_[a]=F_[a]*F+F*F_[a],

    Ghat_[a,b]=F_[a,b]*F+F*F_[a,b]
                       +F_[a]*F_[b]+F_[b]*F_[a].      (6.9)

All three columns and all entries of these products are kept.
Moreover the exact load identity differentiates as

    β_[a]=4πF_[a](-d),
    β_[a,b]=4πF_[a,b](-d).                             (6.10)

Thus M_[a]=t^-2Z_[a]=A_[a]-ikGhat_[a] and
M_[a,b]=t^-2Z_[a,b]=A_[a,b]-ikGhat_[a,b]. Equations
(6.3)–(6.10), (5.3), and (5.5) determine the full actual linear
and quadratic coefficients from the original fixed-u problem.
They include all geometric coefficient terms, all lift and
background derivatives, all load derivatives, both receiver
derivatives, and all radiation cross terms. None of A_[a],
A_[a,b] has been set to zero.

## 7. Identification with the actual normal-graph shape derivatives

For smooth f₀,a,b and fixed positive h, the full reference fields
and their parameter derivatives are smooth up to the wall.
To justify differentiating the trace, use the fixed-space
difference equations (6.3)–(6.4), or the corresponding equation
for the reconstructed full field, on that fixed smooth domain.
Their coefficients and sources depend smoothly in every fixed
spatial norm on the finite smooth parameters. The local
Dirichlet estimates of accepted 9c6765 Part I §§0–1, applied
to difference-quotient remainders, give convergence in each
fixed Sobolev order on a smaller wall collar. Sobolev embedding
then permits the trace differentiations below. The constants
in this identification may depend on fixed h and the chosen
smooth directions; the uniform E→Y bounds were already paid
in §§2–5 without such constants.

At the original base put D=D_h^0, U=U_D and q=∂_νU. On P the
boundary embedding is exactly

    x_(s,t)(y)=y+(s a(y)+t b(y))ν_C(y),

and elsewhere its velocity is zero. The mixed acceleration
of this embedding is zero. Define the Eulerian first derivatives
W_a,W_b on compact subsets of G_D. Differentiating the homogeneous
physical equation, and using the unchanged incident plane and
complete outgoing sphere condition, shows that W_a,W_b are
outgoing homogeneous solutions. Differentiating
U_(s,0)(x_(s,0)(y))=0 gives

    W_a|Γ_D=-a q,          W_b|Γ_D=-b q.                (7.1)

Complete outgoing uniqueness from edce6 part 1 therefore gives
W_a=E_D[-aq], W_b=E_D[-bq]. This identifies the ordinary DF with
the fixed-u actual shape solution, not with a retuned derivative.

Let Q_ab be the Eulerian mixed second derivative. It is again an
outgoing homogeneous solution. Twice differentiating the exact
zero trace, with the displayed affine embedding, gives

    Q_ab|Γ_D=-a∂_νW_b-b∂_νW_a-ab∂_(νν)U.             (7.2)

At a smooth zero Dirichlet wall the Fermi-coordinate Laplacian is
∂_(νν)+H_Γ∂_ν+Δ_Γ. Since U|Γ=0, Δ_Γ(U|Γ)=0 and k²U|Γ=0.
The homogeneous equation implies

    ∂_(νν)U=-H_Γq.

Substitution into (7.2) proves exactly

    Q_ab=E_D[-a∂_νW_b-b∂_νW_a+H_Γqab].                (7.3)

No derivative of the transported normal has been omitted:
(7.2) differentiates a scalar value along the fixed original
normal graph. There is no acceleration term in that graph.
The derivatives of the moving normal would enter a differentiated
conormal, which is a different quantity. For the diagonal direction
the trace is -2a∂_νW_a+H_Γqa². No gradient-square correction or
independent second compensator is inserted.

On the fixed observer the ambient chart is identity, so these
Eulerian derivatives equal the derivatives of (4.10). Thus
(7.1)–(7.3) and the complete coefficient formulas (5.5) describe
the same derivative, with every source/receiver/Gram/background
effect present in its solution. This proves (S3).

For precision at a nonzero smooth base f₀, write D₀=D_h^fix(f₀),
Γ₀=∂D₀, ν₀ its material normal and U₀ its actual total field.
At a point x₀(y)=y+f₀(y)ν_C(y) in the moved patch put

    X_a(x₀(y))=a(y)ν_C(y),       X_b(x₀(y))=b(y)ν_C(y),
    ρ_a=X_a·ν₀,                ρ_b=X_b·ν₀,

extending the vector fields by zero on the other wall pieces.
These are the actual fixed-chart velocities; they can have
tangential components relative to Γ₀. The embedding
x₀+sX_a+tX_b still has zero mixed acceleration. Its first and
second Eulerian derivatives satisfy

    W_a=E_(D₀)[-q_(D₀)ρ_a],
    Q_ab=E_(D₀)[-X_a·∇W_b-X_b·∇W_a
                              -D²U₀[X_a,X_b]].        (7.4)

The same scalar trace calculation proves (7.4), retaining both
tangential components and the full spatial Hessian. In particular
one must not reuse (7.3) with untransported a,b at a nonzero graph
as if ν_C were the new unit normal. Formula (7.4), or equivalently
(5.5)–(6.10) at f₀, is the complete arbitrary-base Hessian.
The uniform norms of its observed result are (5.7).

For general E directions the observed first and second derivatives
are the continuous multilinear extensions established in §5.
We do not impose a new classical high-order conormal regularity
claim on nonsmooth E elements. In particular q may vanish anywhere
on P without affecting the proof.

## 8. Uniform radii, full Taylor remainder, and eligible specialization

All constants can be chosen in an order independent of h:

1. Freeze the accepted design, k,d,p, all six profiles and roots,
   B,C,δ,K,η, the chosen R35 support P,P⁺,N, ambient cutoffs and E.
   Use the same admissible fixed auxiliary C_a as in R35, or a
   fixed admissible one satisfying its already available margin.
2. From be009 choose one sufficiently small baseline h interval
   on which (1.1)–(1.4) and all support separations hold, with fixed
   constants. These are uniform eventual conclusions at the one
   fixed design.
3. Choose the independent coefficient/complement ball in §2,
   reduce it for the fixed graph geometry and the C_a containment,
   and keep a smaller ball inside it for the uniform Cauchy
   derivatives. These choices use only those uniform constants.
4. Reduce a real ball inside that derivative ball so (4.5)≤g_m/4.
   Denote a still smaller positive radius by r_fix, leaving
   a positive independent margin to the larger balls.
5. Finally reduce h_fix, if necessary, to the minimum of the
   finitely many baseline and geometric thresholds. Use (5.4)–(5.7)
   to choose a single C_fix dominating all claimed constants.

No radius is chosen after a particular h has been selected.
The construction does not require the original u_h values for
different h to agree. For each h they are held fixed throughout.

Let Uobs be the C³ affine observation in (4.10). Its derivatives
of positive order are Y-valued. The fixed ball is convex, and
integrating DUobs along the segment from zero to f gives

    ||Uobs(f)-Uobs(0)||_Y≤C_fix||f||_E.

The derivative estimates in (S1) follow from (5.7). For any f₀
and a with the closed segment in the ball, the exact Banach-valued
integral remainder is

    Uobs(f₀+a)-Uobs(f₀)-DUobs(f₀)[a]
                   -(1/2)D²Uobs(f₀)[a,a]
      =(1/2)∫_0^1(1-τ)²D³Uobs(f₀+τa)[a,a,a]dτ.        (8.1)

The right side has norm at most C_3,obs||a||_E³/6, where C_3,obs
is the third bound in (5.7). This is in the full unchanged Y,
including the original O_η and every FF4 direction. It proves
(S2), in particular about every base in the smaller r_fix/2 ball.
There is no residual-dependent step choice hidden in (8.1).

For an eligible design furnished by accepted 0344a2af43a272ae,
its P§6 supplies exactly the same full complement, six-profile
root, complete same-root aperture measures, full three-column
source/load/Gram identities and positive limiting Gram as
be009, after its finite row edit and all design choices have
been frozen. Its P§7 gives fixed exposed neighborhoods separated
from all final endpoints and entire routes. Choose the present
support and ambient collar compactly in such an admissible
neighborhood, or use any previously fixed eligible R35 support.
These meet the precise hypotheses used in §§1–2. Its fixed design
constants may be small; their positivity, not uniformity over
different designs, suffices. Hence the same proposition applies
to that final design. No new exposed-zero persistence, phase
bound or physical response theorem is inferred.

## 9. Stress tests and exact conclusion boundary

The following checks isolate the distinctions needed in this proof.

* The inverse estimate (4.7) allows arbitrary variation of the
  actual bounded real symmetric A(f) within the proven family.
  It uses only symmetry and the proven positive full Gram.
  At the derivative level A_[a],A_[a,b],A_[a,b,e] remain inside
  every M derivative in (5.2)–(5.6). The retuned simplification
  Re M derivatives =0 has not been used.
* Only the complete zero-moment inverse is uniform in §2.
  The full field reconstruction still has α=t^-1c. The observed
  cancellation uses H=t^-1O_a w with O_a w=O(t), not a uniform
  full inverse for arbitrary cavity forcing.
* The first local t factor is derived from actual same-root
  complete aperture total variation and separated kernels.
  The second local t factor is propagated throughout the
  whole coefficient ball by the complementary resolvent.
  Without the support separation, (2.7) would not give t².
* The aperture variation has h^(3/2), but a changing housing
  kernel can produce order-one normalized receiver derivatives.
  The fixed O_a and full d_j/t bound correctly pay them;
  (2.10) is never used to claim a falsely small whole receiver.
* Real Gram positivity applies to real parameters. Complex
  coefficient balls in §§2–3 give derivative estimates only.
  No complex material, positive complex Gram, or physical
  complex-energy argument enters the proof.
* The normal graph convention fixes the original ν_C and has
  zero mixed wall acceleration. The generally different
  arbitrary-base velocities are explicitly retained in (7.4).
  The complete weak-form Hessian retains B_[a,b], source
  feedback, all three columns and all Gram/load derivatives.
* The bounds are for one frozen design. Their constants and
  r_fix can deteriorate with route clearance, support size,
  the complement inverse or g_m. They do not compare an
  actual seed residual to its own affordable radius.
* The output is the exact original Y. No N37 complex-direction
  far-field norm, uniform pseudodifferential kernel theorem,
  prescribed oscillatory carrier, signed tensor moment problem,
  target inverse or two-body descent has been proved here.

This completes the internal argument for the entire fixed-original-
knobs proposition. The author audit identifies no unpaid step in
this restricted forward budget. That is an author conclusion,
pending any separately authorized whole-object verification;
it is not a new fact or a solution of the project's original
CB uniqueness/counterexample problem.
