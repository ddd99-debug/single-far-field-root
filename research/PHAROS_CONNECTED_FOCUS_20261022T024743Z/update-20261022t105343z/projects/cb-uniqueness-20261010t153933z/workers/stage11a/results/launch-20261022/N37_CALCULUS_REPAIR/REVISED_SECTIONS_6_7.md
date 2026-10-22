## 6. Complete operator construction and a quantitative finite-phase calculation

This section replaces the unsupported calculus appeal in the rejected
N37 proof. It is part of this one AUTHOR_UNVERIFIED proof, not an accepted
intermediate fact. The body, its complete exterior, k, q, the annuli,
the coordinate disk, the cutoffs, and the finite phases are fixed here.
The only variable families in the estimate below are the finitely many
amplitudes and a test b in a bounded C8 set on this fixed surface.

### 6a. Primary inputs, conventions, and localization

We use the following precise classical calculus inputs. Let
Op(a)f(x)=(2π)^(-2)∫exp(ix·ξ)a(x,ξ) fhat(ξ)dξ, with
fhat(ξ)=∫exp(-ix·ξ)f(x)dx and D=-i∂. A symbol is in S^m_(1,0)
when every ∂x^α∂ξ^β a is bounded on compact x sets by a constant
times <ξ>^(m-|β|). Classical means an asymptotic expansion in
homogeneous terms of degrees m,m-1,... outside ξ=0. Smooth kernels
are included as remainders; equality modulo them never means equality
of the actual physical operators.

For properly supported symbols a∈S^m_(1,0), d∈S^n_(1,0), composition
has symbol

    a#d ∼ Σ_α (1/i)^|α| (∂ξ^α a)(∂x^α d)/α!,                 (6a.1)

with remainder in S^(m+n-J) after |α|<J. Classical symbols stay
classical. An elliptic scalar classical symbol of degree m has a
properly supported parametrix of degree -m modulo smooth kernels.
These are Gerd Grubb, *Distributions and Operators*, author chapter 7,
Theorem 7.13(1),(3), Theorem 7.18(1) and Corollary 7.19(1), printed
pp.178–181,184–187, https://web.math.ku.dk/~grubb/dist7n.pdf
(paper_id Grubb-dist7n; exact downloaded version in SOURCE_READINGS).
Their proofs use Taylor expansion with integral remainder, integration
by parts, and the asymptotic sum of successively lower order errors.
The Sobolev mapping H^s→H^(s-m) for compactly localized symbols is
Theorem 7.5, printed pp.169–171, of that same source.

Michael Taylor, *Short Course on Pseudodifferential Operators*, author
version matched to the project's 20220620 copy, Chapter I §8,
equations (8.1)–(8.2), supplies invariance of this (1,0) calculus and
the cotangent principal symbol under smooth charts. Chapter I §1,
(1.21)–(1.24), gives smoothness of the kernel off the diagonal.
URL: https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf
(paper_id Taylor-psidolect). Only smooth compact surfaces are used.

Here is the global specialization of the parametrix input, to make
the localization explicit. Cover Γ by finitely many precompact charts,
choose Σχ_j=1, and put a cutoff ψ_j=1 on a neighborhood of supp χ_j
inside the jth chart. Local parametrices for an elliptic operator S
give an operator E0 with principal symbol σ(S)^(-1). The finite sum
Σχ_j E_j ψ_j has this symbol: terms involving 1-ψ_j have separated
supports and smooth kernels. Composition (6a.1) gives E0 S=I-R1,
R1∈Ψ^-1. The asymptotic sum E∼Σ_(l≥0) R1^l E0 has ES=I+R∞,
R∞ smoothing. For each finite J the error is of order -J, by the
finite geometric-series identity and (6a.1); asymptotic summation
gives one operator with all these remainders. This construction divides
only by the nonzero principal symbol, and assumes no inverse of S.
All atlas and cutoff choices remain fixed. The same construction on
scalar functions uses the coordinate area density in the input kernel.

The two suggested Evans–Zworski results have also been checked in
*Lectures on Semiclassical Analysis*, version 0.2, printed pp.41,53–54,
https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf. Theorem 3.15
is compact-amplitude stationary phase with one nondegenerate critical
point. Theorem 4.8 is standard-quantization composition for Schwartz
symbols, with its expansion in the Schwartz topology. Neither statement
alone is a boundary DtN theorem. We do not invoke either as a carrying
input: the finite-frequency estimate needed here is proved in 6d–6e
in the actual q chart. In particular no unstated semiclassical symbol
rescaling or derivative conversion is being imported.

### 6b. The actual outgoing DtN, including all lower-order terms

Write Φ_±(X)=exp(±ik|X|)/(4π|X|), so (Δ+k²)Φ_±=-δ. On Γ set

    S_± f(x)=∫Γ Φ_±(x-y)f(y)dS_y,
    C_± f(x)=∫Γ ∂ν_y Φ_±(x-y)f(y)dS_y.                        (6b.1)

C_± here denotes the locally integrable boundary double-layer kernel,
not the commutator C defined later. All integrals use physical area.

Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*, current
112-page author PDF, §2.2, equations (2.2.1)–(2.2.9), printed pp.12–13,
https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf
(paper_id Taylor-dton), gives the smooth Laplace layer construction:
single and double layers have order -1, the single layer is elliptic,
and the boundary representation plus its parametrix gives the DtN
principal symbol. Its fundamental solution has the opposite sign,
and its solution region is a bounded interior. The following local
calculation supplies the signs, Helmholtz correction, and complete
exterior specialization here; no positive interior DtN is substituted.

In a chart κ(x), let g=(Dκ)^T Dκ, μ=sqrt(det g), and w=x-y.
The leading coordinate kernel of S_± is

    μ(x)/(4π sqrt(w^T g(x)w)).                                  (6b.2)

The two-dimensional Fourier transform of 1/(4π|w|) is 1/(2|ξ|).
For example, use |w|^(-1)=π^(-1/2)∫_0^∞ t^(-1/2)exp(-t|w|²)dt,
the Gaussian transform πt^(-1)exp(-|ξ|²/(4t)), and then the change
t=|ξ|²/(4s). The identity is distributional at ξ=0 and pointwise
away from zero. A linear change by g^(1/2) in (6b.2) cancels μ and
therefore gives

    σ_-1(S_±)(x,ξ)=1/(2|ξ|_g).                                 (6b.3)

The full local classification can be seen without an exterior model.
For w=rθ, the chord length is r times a positive smooth function
of (x,r,θ). Expanding the embedding, density, normal and exp(±ikr)
to each finite order gives homogeneous kernel terms of degrees
-1,0,1,... . The double-layer numerator
ν(κ(x-w))·(κ(x)-κ(x-w)) is O(r²), while the radial gradient factor
starts with r^-3; hence its expansion also starts at degree -1.
Fourier transforms of the homogeneous terms have degrees -1,-2,...
off ξ=0; polynomial terms contribute only distributions at ξ=0 and
smooth localized kernels. To control a remainder of size r^M with
|∂x^α∂w^β R_M|≤C_(α,β) r^(M-|β|), split it into r≈2^-l pieces.
Integration by parts in w gives for each piece

 |∂x^α∂ξ^β Rhat_(M,l)(x,ξ)|
    ≤C_(α,β,L) 2^[-l(M+2+|β|)](1+2^-l|ξ|)^(-L).               (6b.4)

Choose L>M+2+|β| and sum on the two sides of 2^-l|ξ|=1. The result
is C<ξ>^(-M-2-|β|). Cutoffs away from w=0 have arbitrary Fourier
decay. This proves S_±,C_±∈Ψ^-1_cl, the complete symbol bounds and
(6b.3). It also shows directly that the Helmholtz terms do not alter
the leading symbol. This is the smooth-boundary input of Taylor §2.2
specialized to the actual fixed surface, not a flat physical field.

Let Λ_± be the complete outgoing/incoming Dirichlet maps. The fixed
inverse in §4 gives Λ_+:C∞→C∞ continuously; complex conjugation
gives the incoming map. Smoothness and continuity up to Γ follow by
flattening its fixed charts, taking tangential difference quotients
in the Dirichlet equation, and recovering the second normal derivative
from its nonzero normal principal coefficient; iteration controls
every finite collar Sobolev norm by the boundary data and the fixed
H1 solution. These estimates concern this one smooth body.

For smooth f,g, bilinear Green's formula for their two outgoing
solutions on G∩B_R gives

    ∫Γ f Λ_+g dS = ∫Γ g Λ_+f dS.                               (6b.5)

The outer bilinear Wronskian tends to zero: the leading ik products
of two outgoing fields cancel, and the remaining surface integral is
O(R^-1). The incoming identity is the conjugate statement. Thus the
bilinear transpose relative to dS is Λ_±^t=Λ_±; the Hermitian
adjoint of Λ_+ is Λ_-, since Λ_-f=overline(Λ_+ overline f).
These are distinct notions of adjoint and are used accordingly below.

The complete exterior representation is

    E_±[f]=D_± f-S_±^pot Λ_± f in the whole own exterior,
    S_±Λ_±=-I/2+C_± on Γ.                                     (6b.6)

For the trace sign, flatten at a point with fluid t>0 and normal
+∂t. The leading kernel ∂ν_y(4π|x-y|)^(-1), integrated on the
tangent plane, has limit +1/2 from t>0. The curvature correction is
the integrable C_± kernel; the continuous single-layer trace and the
identity E_±[f]|Γ=f give (6b.6). Outgoing/incoming Green representation
follows by retaining the exterior sphere and taking its corresponding
radiation limit. Thus these formulas have the material normal of S.md.

Use the global left parametrix E of S_+ from 6a. Then

    Λ_+=E(-I/2+C_+)-R∞Λ_+,
    σ_1(Λ_+)=-|ξ|_g.                                          (6b.7)

The last term has a smooth kernel, with no assumption of nonresonance.
Indeed (6b.5) moves Λ_+ onto the second variable of the smooth kernel
of R∞. Continuity C∞→C∞ implies joint smoothness: derivatives in
the first variable are passed through this continuous map, and each
requested output seminorm is bounded by finitely many input seminorms.
Thus Λ_+∈Ψ^1_cl, with the complete global exterior correction retained.

Both S_+-S_- and C_+-C_- are smoothing: their free kernels come from
sin(k|x-y|)/|x-y|, a convergent smooth function of |x-y|², and its
normal derivative. Subtracting (6b.6) gives

 S_+(Λ_+-Λ_-)=(C_+-C_-)-(S_+-S_-)Λ_-.                         (6b.8)

The right side is smoothing by the same transpose argument. Apply E;
the additional R∞(Λ_+-Λ_-) term is smoothing as well. Consequently,
with entrywise conjugation understood,

    Λ_D=Λ_+=L+iK,
    L=(Λ_++Λ_-)/2∈Ψ^1_cl,   σ_1(L)=-|ξ|_g,
    K=(Λ_+-Λ_-)/(2i)∈Ψ^-∞.                                   (6b.9)

L and K are real operators, symmetric under the bilinear dS transpose.
They are also formally Hermitian on complex L2 because they are real.
No assertion that Λ_D itself is real or Hermitian is made. In particular
all radiative terms remain in K. Grubb Theorem 7.5 and the finite atlas
now give the H^(m+3)→H^(m+2) map used in §8.

### 6c. Exact double commutator in the single actual q chart

Write q=u+iv, set J=u∇v-v∇u, and for real h define

    A_q h=Im(conj(q)Λ_D(qh))=(C+R_op)h,
    C=M_u L M_v-M_v L M_u,
    R_op=M_u K M_u+M_v K M_v.                                 (6.1)

These are exact complete-operator identities. C^t=-C and R_op is
smoothing. For a real smooth b the bilinear identity is therefore

    ∫Γ b h C h dS=(1/2)∫Γ h P_b h dS,  P_b=[M_b,C].             (6.2)

This identity is valid for complex b by complex linearity as well.
It does not use a conjugated L2 quadratic form.

All amplitude supports are in one fixed compact set K0' contained
in the original q-coordinate disk. Here K0' is a set, not the tensor
K0 of the statement. In coordinates x=(u,v), choose nested relatively
compact open sets K0'⊂V0⊂closure(V0)⊂V1⊂closure(V1)⊂V2 inside
that disk and a cutoff θ2=1 near closure(V1), supported in V2. The
scalar operator θ2 L θ2 in these coordinates has an exact full symbol
ell(x,ξ); absorb its compact smooth kernel into the symbol. On V1,

    ell(x,ξ)=-vartheta(ξ)|ξ|_g+ell0(x,ξ),  ell0∈S^0_(1,0),       (6c.1)

where vartheta is zero near 0 and one for |ξ|≥2. Every density
correction is included in ell0. The coordinate kernel represents
integration against dy, i.e. already contains μ(y).

For the localized operator use u=x1,v=x2, extended as affine
functions on R². If j=(-x2,x1), then
u(x)v(y)-v(x)u(y)=-j(x)·(x-y). Fourier integration by parts gives the
EXACT local symbol

    c(x,ξ)=-i j(x)·∂ξ ell(x,ξ)=c0(x,ξ)+c_-1(x,ξ),
    c0(x,ξ)=i J(x)·ξ/|ξ|_g,  c_-1∈S^-1_(1,0)                 (6c.2)

on |ξ|≥2, with smooth cutoffs at low ξ. On inputs supported in K0'
and outputs in V1 this is the actual C. Here J has contravariant
coordinate components g^(-1)j. Derivatives of a lower term ell0
in (6c.1) have order -1 in (6c.2); none has been suppressed.

Extend b to a compactly supported coordinate function btilde agreeing
with it near closure(V2), using one fixed cutoff in a slightly larger
chart. Its C8 norm is at most C||b||_C8(Γ). The exact symbol of the
localized [b,C] on V1 is

 p_b(x,ξ)=-(2π)^(-2)∫exp(ix·η)
                     [c(x,ξ+η)-c(x,ξ)] bhat_tilde(η)dη.         (6c.3)

This absolutely converges, since c is of order zero and btilde is
smooth with fixed compact support. Its leading term is

 p_(b,-1)(x,ξ)=i ∂ξ c0(x,ξ)·∂x b
      =-|ξ|_g^(-1) ∇b·(I-ξhat⊗ξhat)J,                        (6.3)

where ξhat=ξ^sharp/|ξ|_g. This is even in ξ. The last equality follows
by differentiating (J·ξ)/|ξ|_g; the metric is fixed when ξ is
differentiated. The sign also follows directly from the two factors
i in i∂ξ c0. This pays the actual-area convention without treating
the scalar chart operator as symmetric for Lebesgue measure.

Here is a quantitative remainder estimate in (6c.3), including its
dependence on b. For a compactly supported smooth f in R² put

    I_j(f)=∫(1+|η|)^j |fhat(η)|dη.

Integration by parts with (1-Δ)^4 gives
I_j(f)≤C||f||_C8 for 0≤j≤5, because
|fhat(η)|≤C||f||_C8<η>^-8 and the support is fixed. For |ξ|≥4
split (6c.3) into |η|≤|ξ|/2 and its complement. In the first part,
Taylor's formula gives

 |c(x,ξ+η)-c(x,ξ)-∂ξ c(x,ξ)·η|
            ≤C |ξ|^-2 |η|².

In the second part the same expression is bounded by C(1+|η|);
since |ξ|²≤4|η|² there, its integral is bounded by
C|ξ|^-2 I_3(btilde). The subprincipal difference
∂ξ(c-c0)·∂b is of order -2. At bounded ξ all terms are bounded
by I_1(btilde). Thus, using a fixed cutoff on the homogeneous symbol,

 sup_(x∈V1,ξ) <ξ>²
     |p_b(x,ξ)-vartheta(ξ)p_(b,-1)(x,ξ)| ≤C_*||b||_C8,
 sup_(x∈V1,ξ) |p_b(x,ξ)| ≤C_*||b||_C8.                       (6c.4)

The ordinary composition input also gives p_b∈S^-1_cl, but it is
the displayed direct bound, not an unspecified continuity assertion,
that supplies uniformity over our test family. In (6c.4), C_* uses
only: the coordinate compact sets and cutoffs; the metric and inverse
metric through finitely many fixed derivatives; sup norms of
∂x^α∂ξ^β ell with weight <ξ>^(-1+|β|), |α|≤1, |β|≤3;
the corresponding ell0 norms with weight <ξ>^|β|, |α|≤1, |β|≤2;
and the first x derivative of the homogeneous metric expression in
(6.3). All are finite for this fixed L. Enlarging this list by the
cutoff and density C8 norms gives one explicit sufficient list.

### 6d. The oscillatory remainder, with no rescaling assumption

By §3 every phase is exactly φ_j(x)=κ_j·x on this chart, for a fixed
nonzero κ_j∈R². These are not linear phases in physical three-space:
x=(Re q,Im q) is the actual curved-wall chart. Set

 κmin=min_j |κ_j|>0,
 κmix=min{|2κ_j|,|εκ_i+δκ_j|:i≠j, ε,δ∈{1,-1}}>0.             (6d.1)

Equation (3.2), applied on its fixed compact disk, implies these
strict inequalities. The metric's uniformly positive eigenvalues
convert them to the noncritical intrinsic bounds in S.md. The list
is finite; neither the covectors nor this metric depends on N or b.

For a supported amplitude a, the exact translation formula is

 exp(-iNκ·x) Op(p_b)(a exp(iNκ·x))
     =(2π)^(-2)∫exp(ix·η)p_b(x,Nκ+η) ahat(η)dη.                (6d.2)

On |η|≤N|κ|/2, (6c.4), homogeneity, and one ξ derivative of
p_(b,-1) give, for N large,

 |p_b(x,Nκ+η)-N^-1 p_(b,-1)(x,κ)|
             ≤C_*||b||_C8 N^-2(1+|η|).                        (6d.3)

The segment Nκ+tη stays at distance at least N|κ|/2 from zero.
On the complement use the second bound in (6c.4) and
1_(|η|>N|κ|/2)≤C_κ N^-2(1+|η|)². The resulting tail is at most
C_*||b||_C8 N^-2 I_2(a). Formula (6d.2) and I_2(a)≤C||a||_C8
therefore give the uniform pointwise error on V1, and hence L2 error,

 ||P_b(a exp(±iNφ_j))
    -N^-1 exp(±iNφ_j)p_(b,-1)(x,±dφ_j)a||_L2(Γ)
       ≤C_*||b||_C8 ||a||_C8 N^-2.                             (6.4)

To justify the global norm in this formula, choose an output cutoff
equal to one near closure(V0) and supported in V1. On its complement
the input support K0' is separated from the output. The exact kernel
of P_b is

 (b(x)-b(y))(u(x)v(y)-v(x)u(y)) L(x,y)

with the physical-area convention. It is smooth there. Integrate twice
in the supported input y using (κ·∂y)/(iN|κ|²), including the area
density and all cutoffs in the amplitude. There is no boundary term.
The C² input-kernel norms on this separated compact set and
||b||_C²||a||_C² bound that contribution by C N^-2, uniformly over
the whole output surface. Its finite area gives the asserted L2 bound.
This also proves arbitrary O(N^-L) for smooth kernels with L input
derivatives and the corresponding amplitude derivatives.

Thus C_* in (6.4) additionally uses those separated-kernel derivatives
through input order two, the fixed metric/density/cutoff derivatives,
and κmin^-1. No norm of b above C8, no N-dependent amplitude seminorm,
and no seminorm uniform over moving bodies is hidden in (6.4). For
the arbitrary-decay statements below a different finite list is used
for each L; no bound uniform in L is asserted.

This direct estimate supplies precisely the oscillatory passage needed
by the original C127 §4 analytic appeal in this NEW N37 use. The
phases were already chosen linear in the q chart in the original
§3. Using that choice changes neither the allowed r class nor any
conclusion or quantifier of S.md. The explicit C8 bound here is for
this fixed finite list. No additional varying-phase assertion or
retroactive acceptance of the whole historical C127 proof is made.

### 6e. Every mixed phase, the exact coefficient, and the test budget

Write h_j=a_j cos(Nφ_j) and h=Σ_j h_j for either sign. Smooth
kernels applied to these inputs satisfy

    ||R_op h_j||_L2≤C_L N^-L ||a_j||_C^L                       (6e.1)

after including fixed density/cutoff derivatives, by the integration
by parts just described. This retains the entire K term in (6b.9).

Using (6.4) on the two exponential components of h_j and the even
symbol in (6.3), the diagonal pair gives

    ∫Γ h_j P_b h_j dS
      =(1/(2N))∫Γ a_j² p_(b,-1)(x,dφ_j)dS+E_(jj),
    |E_(jj)|≤C_*||b||_C8 ||a_j||_C8² N^-2.                    (6.5)

In fact the remaining leading integrand has the phase 2Nκ_j·x.
For any compactly supported amplitude F and nonzero constant λ,

 |∫ exp(iNλ·x)F(x)dx|
       ≤(N|λ|)^(-1) ||∇F||_L1.                               (6e.2)

Apply this with F=μ a_j² p_(b,-1); its first derivative uses at most
two derivatives of b and one of a_j, and fixed metric derivatives.
It pays the extra inverse power in (6.5).

For i≠j apply (6.4) first to h_j. Every leading product with h_i
has one of the four phases N(εκ_i+δκ_j)·x. By (6d.1) and (6e.2)
its integral is bounded by
C_*||b||_C8||a_i||_C8||a_j||_C8 N^-2, including its exterior 1/N.
Pairing the L2 error in (6.4) with h_i gives the same bound. This
covers disjoint and overlapping supports, all finite cutoffs, and
both signs of every real cosine. The smoothing term (6e.1) with
L=2 is sufficient for the following quantitative estimate.
Enlarge C_* to include the input derivatives through order two of
the fixed R_op kernel and the fixed q, density and cutoff factors,
as well as κmix^-1. This is still a finite fixed list of seminorms.

For A8=Σ_j||a_j||_C8 and K_r^s=Σ_j a_j²Q(φ_j), s=±1, one obtains

 |N∫Γ b h_N^s A_q h_N^s dS
              +(1/4)∫Γ ∇b·K_r^s J dS|
                   ≤C_* A8²||b||_C8/N.

The symmetric identity contributes one half and the cosine average
the other. Since div(K_r^s J)=s r and the tensor is compactly
supported, the divergence theorem gives

    N∫Γ b h_N^s A_q h_N^s dS
       =(s/4)∫Γ b r dS+O(C_* A8²||b||_C8/N).                  (6.6)

This holds for complex b as well. One can take C_* common to the
two finite amplitude lists, with the bound depending on their A8
norms. The amplitudes of §3 are smooth functions of the specified r;
their fixed C8 bounds are finite. On a merely C0 bounded class of r,
their C8 bounds need not be bounded, and we do not assert they are.

## 7. Complete observation kernels and the positive common scale

We now supply explicitly the whole test family used in (6.6), including
its smooth seminorms and its transpose convention. Let z range over
the fixed complex collar K_η^C. Its real base points lie outside the
enclosing offset Γ': a collar meeting ∂B cannot cross Γ' because the
two compact sets are separated. Any segment from such a real point
to Γ crosses Γ', so dist(K,Γ)≥dist(K,Γ')>2η. Consequently
(z-y)·(z-y) has positive real part for y∈Γ. Put

    f_z(y)=exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y))),
    k_z(y)=∂ν_y f_z(y)-Λ_D[f_z](y).                            (7a.1)

Use the principal square root. For ζ∈Q_σ put

    e_ζ(y)=exp(-ikζ·y),
    k_ζ^∞(y)=∂ν_y e_ζ(y)-Λ_D[e_ζ](y).                         (7a.2)

By (6b.5) and the complete representation (6b.6), first for real z
in the actual exterior and then by holomorphic continuation,

    E_D[f](z)=∫Γ k_z(y)f(y)dS_y,
    T_D[f](ζ)=∫Γ k_ζ^∞(y)f(y)dS_y.                            (7a.3)

There is no conjugation in these formulas. In particular the operator
in (7a.1)–(7a.2) is the outgoing bilinear transpose Λ_D itself, not
the incoming Hermitian adjoint. These are mathematical test kernels;
they do not change the physical incident field of any graph.

Both compact observation sets have a fixed holomorphic neighborhood
for these kernels. For Q_σ, write ζ=a+ib; then a·b=0 and
|a|²=1+|b|²≤1+σ², so this set is compact. The explicit source
functions f_z,e_ζ and their normal derivatives form bounded sets in
every fixed source C^j norm. The fixed mapping Λ_D:H^(j+3)→H^(j+2)
from 6b and H^(j+2)(Γ)→C^j(Γ) show, for every fixed j,

    sup_z||k_z||_C^j+sup_ζ||k_ζ^∞||_C^j≤M_j<∞.                (7a.4)

For example j=8 needs only the source C11 norms, the fixed
H11→H10 DtN norm, the Sobolev embedding constant, and the fixed
normal/chart norms. Continuous complex-linear application of Λ_D
also preserves holomorphic dependence in these Banach norms. This
proves uniformity of the full continuum of observation tests, not only
pointwise smoothness or a finite angular-mode assertion.

Choose a fixed real cutoff ω=1 near K0', supported in a slightly
larger annulus in {q≠0}, and take as tests

    b_z=ω k_z/conj(q),       b_ζ^∞=ω k_ζ^∞/conj(q).             (7a.5)

The cutoffs and ||1/q||_C8 are finite fixed constants, so these are
a bounded C8 family by (7a.4). Every amplitude is supported where
ω=1, as is r. Thus ω drops out of both sides of (6.6), without an
unsupported division at a conormal zero. Equations (5.2), (7a.3)
and (6.6) give the two suprema defining the exact X norm, with
one common constant:

    ||NZ_N^s-s(i/2)E_D[r/conj(q)]||_X≤C_r/N.                    (7.1)

Every arbitrary-decay estimate used to choose the scale follows from
the same complete kernels. In the q chart,
∫ μ k q a_j exp(±iNκ_j·x)dx is integrated L times by the constant
vector field κ_j·∂x/(±iN|κ_j|²). Formula (7a.4) with j=L bounds
all differentiated source factors, uniformly over z and ζ. Hence

    ||W_N^s||_X≤C_(L,r)N^-L for every fixed L.                 (7.2)

This controls all complex near-field and far-field points at once.
Cauchy estimates on a smaller real collar then give every fixed C^m
value and physical same-normal derivative on ∂B. The latter uses the
fixed smooth normal of B, not an adjoint boundary normal. No inverse
continuation from small far-field data is involved.

The finite profiles cannot vanish identically for large N. Expanding
their L2 norm with physical density μ and applying (6e.2) to every
mixed phase yields

    ||h_N^s||_L2²→(1/2)Σ_j∫Γ(a_j^s)²dS>0.                    (7.3)

The strict inequality follows because K_r^s is positive definite on
the nonempty A0 after the construction of §§2–3. Since q is nonzero
on every support, qh_N^s is nonzero for large N. If W_N^s had zero
far field, outgoing uniqueness and continuation in the complete
connected G would make W_N^s zero and contradict its boundary trace.
Its X norm is therefore strictly positive. Define

    m_N=max(||W_N^+||_X,||W_N^-||_X),
    t_N=sqrt(Nm_N),       ε_N=m_N=t_N²/N.                       (7.4)

Both scales decrease faster than every fixed inverse power, without
any monotonicity or lower decay assertion. For either sign,

    ||t_N W_N^s||_X/ε_N≤t_N.                                   (7.5)

All estimates needed in §§8–9 thus retain their original powers of
N. In particular C8 in the weak testing argument is a fixed finite
derivative budget, not a change to the C^m geometry exponent or to
the nonlinear Taylor scale.
