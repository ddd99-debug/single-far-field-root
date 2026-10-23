# Exact native carrying proof excerpts

These excerpts were freshly retrieved and read in R31. Their native fact IDs,
not historical author-status headings, identify their acceptance. No claim is
made to have reread the rest of each large proof this round.


<!-- Native ac6edaca56e3ddfa; exact character range [16359,29916) -->

## 5. A common complete forward neighborhood and actual transport

### 5.1. Geometry independent of the inner material

Choose ρ0<min(reach(Σ)/8,1/(4k)) and a complete Fermi atlas.
Choose χ=1 for |r|≤ρ0/3 and supported in |r|<ρ0. For a height b
let H_b=χ(r)b(y)ν0(y) and Ψ_b=I+H_b. There are fixed finite A_j
with ||H_b||Cj≤A_j||b||Cj. Each A_j is obtained by the finite
product and chain rules on the fixed atlas and includes
ρ0^(-i)||χ_fixed^(i)||∞ for all i≤j and every coordinate derivative.
The collar lies in |x|<41/k. It is NOT required to avoid Cδ or D*.
The independent inner map is I during our executed path.

On a preliminary C6 ball of radius r_pre, choose A_1 r_pre<1/4
and A_0 r_pre<min(ρ0/4,1/(2k)). The contraction equation
x=z-H_b(x) gives a global inverse. Its determinant is positive.
The entire material and exterior are images under this diffeomorphism;
this proves all three connectedness conditions and one-sided embedding.

Let F_b=DΨ_b, j_b=det F_b and a_b=|F_b^-Tν0| on Σ. Direct
transformation of tangent planes and surface measure gives

 ν_b∘Ψ_b=F_b^-Tν0/a_b,   dS_b∘Ψ_b=j_b a_b dS0.         (5.1)

Fix r_out>0 less than one quarter of the reference reach and collar
width. The perturbed normal-coordinate map
(y,r)↦Ψ_b(y)+rν_b(Ψ_by) is C¹-close to its injective reference on
Σ×[-2r_out,2r_out] when ||b||C2 is small. To specify the margin,
take finitely many smaller coordinate disks on which the reference
derivative has smallest singular value σ_geo>0 and its derivative
variation is ≤σ_geo/4. Pairs outside these diagonal neighborhoods
have a positive separation d_geo by compactness and injectivity.
Require the C¹ perturbation to be <σ_geo/8 on each disk and its
C0 perturbation <d_geo/4. The mean-value inequality on each smaller
convex disk, and the separated-pair bound elsewhere, prove global
injectivity. Shrink r_pre accordingly. This gives a complete outer
reach ≥r_out; it is independent of n,h and of D.

### 5.2. Full weak inverse, all sphere modes and two derivatives

Use Ω=B_(45/k)\closure(B0) and V={u∈H¹(Ω):u|Σ=0}. The fixed
sphere outgoing operator Λ45 and the fixed original load ℓ_p are
those of §2. Put

 M_b=j_b F_b^-1F_b^-T,
 A_b(u,v)=∫Ω[M_b∇u·∇bar v-k²j_bu bar v]
                         -〈Λ45 Tr u,Tr v〉,
 u_b=A_b^-1ℓ_p=U_Bb∘Ψ_b.                              (5.2)

Here A_b denotes the entire weak operator, distinct from the annulus A.
No inner eigenfrequency is excluded. Every Hankel multiplier in §2
remains in Λ45. Ψ_b is I near S45, hence ℓ_p is exactly unchanged.

For clarity the coefficient constants used below are actual matrix
bounds. On matrices ||F-I||≤1/4, take the maxima of the first and
second derivatives of the finite rational maps
F↦det F and F↦det(F)F^-1F^-T. This is a compact set of invertible
real matrices with ||F^-1||≤4/3, so these maxima are finite. Multiply
by the fixed weak-form norm factors, 1+k² and the extension bounds.
This yields c_A, c_A1, c_A2 such that on the preliminary ball

 ||A_b-A_c||≤c_A||b-c||C1,
 ||DA_b[h]||≤c_A1||h||C1,
 ||D²A_b[h,g]||≤c_A2||h||C1||g||C1.                   (5.3)

The same derivatives through three spatial orders are bounded in
W3,∞ by finite product sums using b,h,g through C6. These are
algebraic coefficient bounds, not assumed bounds for the desired
response. Choose r_pre smaller so κ0 c_A r_pre≤1/2. Then

 ||A_b^-1||≤K_B:=2κ0.                                 (5.4)

Set U_* =K_B||ℓ_p||, B1=c_A1 F_1, B2=c_A2 F_1². Differentiating
A_bu_b=ℓ_p along f gives actual H¹ identities

 u'_b=-A_b^-1 A'_b[f]u_b,
 u''_b=2A_b^-1 A'_b[f]A_b^-1 A'_b[f]u_b
                         -A_b^-1 A''_b[f,f]u_b.        (5.5)

These are Fréchet derivatives: expanding the inverse by its uniformly
convergent Neumann series and the finite coefficient Taylor formula
justifies differentiation in operator norm. In particular

 ||u''_b||H1≤(2K_B³ B1²+K_B²B2)||ℓ_p||=:H_*.          (5.6)

Mixed directions satisfy the same formula with the two ordered first
derivative products and the mixed coefficient derivative. The bound
is a finite constant times ||h||C1||g||C1. This pays variation in a
whole open height neighborhood, not just along a chosen curve.

### 5.3. Fixed strong observation and the correct shape derivative

All derivatives and differences in (5.5) are outgoing outside S45.
Trace V→H1/2(S45), followed by full outgoing sphere extension, is a
bounded map into Yplus, with norm C_obs. Here is a direct description:
use the sphere Green representation with trace and Λ45 trace. The
volume kernels and their x derivatives through order two have positive
separation ≥1/k on Aplus; the FF4 kernels are exp(-ikω·z) and their
normal derivatives, with their first two covariant ω derivatives.
Their dual Sobolev norms are bounded on the two compact observer sets.
Integration and the trace bound give C_obs. No unknown inner domain,
inward continuation, or finite selection of angular modes enters it.

Let F(b)=Obs(s_Bb). Since Ψ_b is I on these exterior observations,
its derivatives are those of u_b followed by the preceding fixed map.
The derivative of Ψ_(b+tf) at t=0 on Σ is fν0. Its Eulerian
velocity W_b=H_f∘Ψ_b^-1 has physical normal component
f_b=f ν0·ν_b. The material derivative z=u'_b pulls back to a
field whose Eulerian version z∘Ψ_b^-1-W_b·∇U_Bb solves the
homogeneous Helmholtz equation and is outgoing. Differentiating the
zero complete wall trace makes its boundary value exactly -q_b f_b.
Uniqueness on the complete own exterior proves

 DF(b)[f]=-Obs E_Bb(q_b f_b)=-V_b.                     (5.7)

This uses the actual q_b, not a continuation of U_D or an old q0.
Since χ'=0 at Σ, F_bν0=ν0. Consequently
ν0·F_b^-Tν0=1, a_b(ν0·ν_b)=1, and

 q_b∘Ψ_b=a_b ∂ν0u_b,
 (q_b f_b)∘Ψ_b=f ∂ν0u_b.                              (5.8)

The first equality follows because u_b has zero tangential wall
derivatives. There is no surface Jacobian in that scalar normal
identity. The physical-area factor j_b a_b in (5.1) remains in any
boundary integral for E_Bb. Thus the apparent simplification in the
second equality does not suppress an area or a normal variation.

Take H=C_obs H_*, M=max(1,H/2), Lresp=max(1,H). Integrating the
second derivative in (5.5) gives, for every admissible b+tf segment,

 ||F(b+af)-F(b)+aV_b||Yplus≤M a²,
 ||V_b+af-V_b||Yplus≤Lresp |a|.                        (5.9)

These are (S9). In addition, the mixed version of (5.5) gives
||V_b-V_c||Yplus≤C_mix||b-c||C6 for a fixed C_mix, with f included
in this constant. Choose one rB≤r_pre such that
C_mix rB≤v0/4. Thus every b in this entire ball has
3v0/4≤||V_b||X≤5v0/4, stronger than the input norm tests. All the
constants just fixed precede n,h and do not depend on their geometry.

### 5.4. Actual conormals and all fixed derivative costs

On nested complete fluid-side collars, the native 9c Part II estimate
is ||u||H4(W_i)≤C(||L_bu||H2(W_i+1)+||u||H1(Ω)), where
L_b=div(M_b∇·)+k²j_b. The constants depend on the fixed charts,
uniform ellipticity, W3,∞ coefficient bounds and positive collar
separations. The difference equation is

 L_b(u_b-u_c)=-(L_b-L_c)u_c, with zero complete wall trace. (5.10)

The Leibniz expansion of its right side is bounded in H² by the
W3,∞ coefficient difference times ||u_c||H4. Combining the complete
H¹ inverse estimate with these collar estimates gives uniform H⁴
bounds and H⁴ Lipschitz differences in ||b-c||C6. Trace H4→H5/2
for the first normal derivative and H5/2(Σ)→C1,α, α<1/2,
together with (5.8), gives the declared actual q_b C¹ bounds.
All these constants are fixed on the preliminary ball; shrinking to
rB does not change them. They are the outer field tests in C.

For every fixed higher j, differentiate the coefficient expressions
through j+6 spatial orders. Their bounds are finite polynomials in
the A_i, current ||b||Ci and the fixed atlas constants. Tangential
difference quotients give all derivatives with a tangential index;
the uniformly positive normal coefficient in L_b solves for the
highest pure normal derivative. Repeating this gives H^(j+4) bounds
and, in differences, a factor |a| along b=α f with bounded α.
The forcing is the finite Leibniz sum from (5.10), so this induction
does not infer strong convergence just from H¹ convergence.

Explicit inverse geometry constants follow from differentiating
Ψ_b∘Ξ_b=I. For j≥2,

 D^jΞ_b=-(F_b∘Ξ_b)^-1
   ∑_{π partition of {1,...,j}, |π|≥2}
     (D^|π|Ψ_b∘Ξ_b)[D^|Q1|Ξ_b,...,D^|Q_|π||Ξ_b].       (5.11)

All inverse derivatives on the right have lower order. For j=1 use
DΞ_b-I=-(F_b∘Ξ_b)^-1(DH_b∘Ξ_b), and for j=0 use
Ξ_b-I=-H_b∘Ξ_b. Differentiate these identities in the path parameter
to bound inverse path length. On the qualified path b=t a f,
every displacement difference and every path integral has a factor
|a| times a finite polynomial in A_i,F_i and the reference atlas.
Apply the same product differentiation to (5.1) and its reciprocal
area to obtain normal and area costs. The wall is already a full
normal graph over Σ. To regraph over an intermediate wall, compose
its nearest-normal projection with the reference map; the reach and
the C² margins above bound its inverse differential, and (5.11)
applied to this coordinate inverse bounds every higher derivative.
The resulting regraph heights and all coordinate costs are ≤C_j|a|.
No regraph is needed to identify the fixed exterior observer.

The corresponding complete pulled material-field and q costs are
≤C'_j|a| by the just described collar induction. All C_j,C'_j for
this executed path can be fixed using |a|≤rB/(2F_6^+) BEFORE n,h.
These are one statement for every fixed j; they impose no infinitely
many new smallness requirements on n. Other inputs in C carry their
own finite high-order derivative bounds. Only their common C6 bound
is needed for the controller and its reuse tests.

## 6. What the input class includes and why its definition is independent

Define G and C exactly as in S, after declaring their reference family
and constants but before asserting a successful output. The outer
chart b is allowed to be any real smooth height in its norm bounds;
it is not restricted to the line α f, nor to an old cutoff patch.
The separate inner map may act on the entire marked boundary. It is
not required to be the restriction of Ψ_b, to preserve Γδ, to keep
D in Cδ, or to satisfy a new source receiver representation.

Here are explicit inner predicates for item 2 of C. For the positive
scale reference D*, let r_D*>0 be its accepted complete reach lower
bound and c_D*>0 the minimum lower radius of its finitely many marked
channels. Let K_D* be a full weak-inverse bound on
V_D*={u∈H¹(B45\closure D*):u|∂D*=0}, containing every cavity,
mouth and hidden fluid region. An independent ΨD gives the pulled
complete operator on V_D*. Its inverse test is ≤2K_D*.

Use the finitely many actual transverse q_D* charts supplied by the
seed. In a selected chart let Q*=(Re q_D*,Im q_D*) in fixed real
coordinates. Let λ*>0 be the smallest singular value of DQ*(0).
Shrink its disk around its actual zero so
||DQ*(x)-DQ*(0)||≤λ*/4 there. If the disk
radius is r*, require the pulled Q to differ by less than λ*/8 in
C¹ derivative and λ*r*/16 in value on the disk (enlarge fixed
coordinate constants as necessary). The map
x↦x-[DQ*(0)]^-1 Q(x) is a contraction on an appropriate smaller
closed disk: its derivative norm is ≤3/8 after rescaling the
reference derivative variation, and its center displacement is
≤r*/16. This gives an actual zero and a smaller common q-image
disk; the derivative lower bound gives its actual inverse and chart
Jacobian bounds. A finite minimum supplies one ε_q>0 for all marked
charts. Thus the inner test can be stated as
||q_D∘ΨD-q_D*||C1(marked disks)<ε_q, with these stronger finite
value/derivative thresholds understood individually. It is an actual
field test, not a prescribed conormal or an image of successful states.
The reference satisfies it with zero difference.

The reach test is ≥r_D*/2; the channel test is ≥c_D*/2. Smooth
ambient diffeomorphisms preserve complete topology, and these metric
tests are imposed separately. Reference channels are marked actual
physical tubes; their radii may vary within the admitted lower bounds.
All fixed Cj derivatives of the full map and its inverse must be finite.
No Gevrey phase generator or unneeded mean-zero constraint is invoked.

The physical source knobs, six root values and all original charts
are frozen when D* is built. For the executed outer rule their values
and equations remain literally unchanged, because the entire physical
inner body and its own scattering problem are unchanged. For a general
independent inner deformation, C uses the actual full PDE and its
inverse, without asserting that the old source expansion or tuning
equations still represent that deformed body. Thus there is no unpaid
retuning receiver. That branch may only use source formulas again if
their new hypotheses are supplied. The present controller never does.

The complete pair operator along the executed path is
A_D*⊕A_b. Its perturbation is 0⊕(A_b-A_0). Hence

 ||(A_D*^-1⊕A_0^-1)(0⊕(A_b-A_0))||
       =||A_0^-1(A_b-A_0)||≤1/2.                       (6.1)

Its inverse norm is at most max(K_D*,K_B), not K_B alone. One may
take from affc §8 the full bound
K_D*=C_m[1+2/(k g_K t_h²)], t_h=h³ exp(-μ_ch/h),
with μ_ch the fixed channel attenuation constant (unrelated to the
angle μ). This may be enormous. There is exactly zero inner
perturbation along (S11), so it does not enter M or Lresp. In §9,
where an inner map is actually considered, its full cost reappears.


<!-- Native ac6edaca56e3ddfa; exact character range [39639,43842) -->

### 9.1. Independent inner maps are actually admissible

Fix either of the two qualified states (D*,B_b), b=0 or af. Its
strict class margins have all been proved, and e_b>0. Choose a
two-sided collar of the ENTIRE ∂D* of width
ρ_D<min(r_D*/8,δ/64,1/(4k)). It is contained in |x|<44/k.
In this collar define H_D(y+rν_D*(y))=χ_D(r)ν_D*(y), with
χ_D=1 near zero and zero at its edges, and Ξ_τ=I+τH_D.
Let T_j=||H_D||Cj; each is a finite recorded number, potentially
large in h*. For every τ with τT_1<1/4, Ξ_τ is a global smooth
diffeomorphism by the same contraction proof as §5. It moves the
ENTIRE inner surface outward by normal distance τ and leaves the
outer body unchanged as a separate object. It is not applied to B_b.

On the full V_D* space, let A_D,τ be its pulled weak operator. The
same finite determinant/inverse calculation yields constants c_D,
c_Dq and an observation constant C_Dobs such that

 ||A_D,τ-A_D,0||≤c_D τ T_1,
 ||Obs(U_ΞτD*-U_D*)||Yplus≤C_Dfor τ,
 ||q_ΞτD*∘Ξ_τ-q_D*||C1≤C_Dq τ T_6,                   (9.1)

provided K_D*c_DτT_1≤1/4 and τT_6 lies in the fixed D* collar
regularity ball. One explicit forward constant is
C_Dfor=(4/3) C_Dobs K_D*² c_D T_1||ℓ_p,D*||.
The inverse is ≤(4/3)K_D*. The conormal constant is obtained by
the H⁴ difference equation (5.10) now on the complete inner
collars, the actual H¹ inverse K_D*, and the scalar normal formula.
No channel-local or exterior-only inverse substitutes for K_D*.

Use the Fermi-map/separated-pair argument of §5 for this fixed
compact smooth ∂D*. It supplies ε_Dgeo>0 such that
τT_2<ε_Dgeo retains reach ≥r_D*/2. Make the map bi-Lipschitz with
singular values in (3/4,5/4); each marked tube contains a physical
image of its reference core and keeps a radius lower bound ≥c_D*/2
after reducing the parameter using the finite tube charts. All
normal, physical-area, inverse and regraph costs follow from (5.1)
and (5.11) with the actual T_j and are ≤C_D,j τ for each fixed j.
The actual derivative of the residual is the correct inner term
+Obs E_D(q_D f_D), with f_D the current normal component of H_D.

Select a positive τ_bar by the finite intersection of

 τ_bar T_1<1/4, K_D*c_D τ_bar T_1<1/4,
 τ_bar T_6<ε_Dreg, τ_bar T_2<ε_Dgeo,
 C_Dq τ_bar T_6<ε_q/2, τ_bar<δ/128,
 C_Dfor τ_bar<μ e_b/16,                               (9.2)

and the finitely many strict geometric/reserve slack margins of
this state, divided by their finite Lipschitz constants. These
margins are positive by §7.2; in particular e_b<e_*/4, the gap is
>15δ/16, both coordinate reserves have fixed positive slack, and
the angle is ≥η/2. No threshold requires reducing h* or changing
the profile. All costs of this actual inner motion are retained;
τ_bar can be extremely small but is strictly positive.

For 0≤τ≤τ_bar, V_b is unchanged and the residual changes by
≤μ e_b/16. Consequently
e_τ≤(1+μ/16)e_b<e_*, e_τ≥(1-μ/16)e_b>0, and its angle is at
least (η/2-μ/16)/(1+μ/16)>μ. The explicit slack and (9.2) preserve
every other SAME C predicate. Its path residual maximum is
≤(1+μ/16)e_b, and its finite geometric/field costs are those
above. Thus these are actual eligible full-inner controls with a
paid original-e_b budget, not unused coordinate directions.

The accepted seed has an exposed open subset of Γδ away from its
finite mouths, where its boundary and material normal coincide with
those of Cδ. For any τ>0 the outward normal graph contains material
at positive outward distance less than τ from this patch. Such points
lie outside closure Cδ. Since C_t⊂Cδ for every t∈[δ,2δ],

 Ξ_τ(D*) is not contained in C_t for any t∈[δ,2δ].       (9.3)

This releases the precise old-housing containment predicate along
a paid eligible path. It is not a macroscopic escape theorem for
every nonzero-field region. The fixed-B escape obligation would
remain for a proposed fixed-B iteration; this is an availability
check for a moving-B architecture, not that alternative architecture.
Here Γδ and [δ,2δ] refer to this round's NEW initial gap. No equality
with the frozen R27/R28 gap or h is asserted. The outer old-patch
test below uses the same B0 for every such gap, so its noninclusion
does not depend on identifying those initial instances.


<!-- Native 9c6765dbbdd8695f; exact character range [7678,12187) -->

## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.


<!-- Native 9c6765dbbdd8695f; exact character range [37349,49478) -->

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives
\[
 \|\operatorname{div}(a\nabla w)+k^2 n w\|_{H^2(W)}
 \le C\big(\|a\|_{W^{3,\infty}(W)}
             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
 \tag{R15}
\]
Indeed an \(H^2\) derivative of the divergence differentiates the
product at most three times, using at most four derivatives of \(w\).
This is the estimate for each of the difference sources below.

This local argument is the fixed-chart shift mechanism used in
Part I §0 and historical C054 Appendix F. It is also consistent
with the primary nonlimiting material-field result of P.
Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability of
Helmholtz scattering problems via explicit shape calculus*,
arXiv:2011.10344v1 (2020), Theorem 3, first line of (7),
with §5.1 and §6.1. Its precise specialization is: for the
sound-soft branch \(\beta=0\), a \(C^{3,1}\) wall, incident traces
of regularity index \(q_{\rm src}=3\), and displacements in a small
\(W^{4,\infty}\) neighborhood, the pulled-back material solution
depends continuously Fréchet differentiably into local \(H^4\);
its derivative is bounded by the displacement norm. The indices
are \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\), where the last
symbol is a regularity index and is not the physical wavenumber.
The paper's \(D^c\) is our complete exterior; its \(U\) is the
total field and only \(U-U_{\rm inc}\) is outgoing. Its \(H^s\)
notation includes exterior local or weighted spaces. We use only
the fixed bounded collar interpretation. Our wall and fixed
entire plane satisfy the indicated assumptions. We have proved
the required finite-norm statement by (R2)–(R15) and the
remainders below, rather than depending on that paper's separate
Cauchy-data notation or an unproved passage from directional to
Fréchet differentiability.


<!-- Native affc6ad13adab66d; exact character range [31117,40023) -->

## 8. Finite complete geometry, inverse and regraph ledger

The following bounds are for the one frozen n,h_* and compact
parameter corridor. They do not assert cheapness as n increases,
summability over infinitely many steps, or a uniformly small
global C^j graph.

First, the geometric proof in accepted be009 §9 is uniform on K_β.
In a normal wall/tube corner only two defining functions in (6.1)
are active; their gradients have an angle bounded away from
opposition. The derivatives of the smoothed min are nonnegative
and sum to one, so its zero-level gradient is bounded below by a
fixed c_∇>0. On single pieces the same bound follows directly.
For small h, all radii are between ℓ_min h/2 and 3ℓ_max h/2;
all unused route clearances have a fixed positive lower bound.
At a corner rescale by h². The smoothed graph has uniformly
bounded second derivatives and nonzero gradient. Nonlocal
pieces have distance ≥c_m h; the only closer encounters are
these specified corner charts. Their local normal injectivity
and that nonlocal separation give reach ≥c_m h²/k.
The six-control map has C2 displacement O(h³) on its fixed
protected support, so it preserves this estimate after reducing
c_m. The complete topology is the same torus/cavity-sphere
wall with m joining annuli; all mouth radii stay positive.
Its wall, material and own fluid remain connected. The material
remains in C, hence its gap to ∂B is at least δ.

Here are explicit ways to bound the actual ambient maps without
assuming that their C1 difference is small at every rounded lip.
Along the radius path in dimensionless variables let F=F_(h,β(τ)).
In a fixed thin band about its zero level take a smooth cutoff
which is one on a smaller band, and set

 V_rad,τ=-cutoff ·(∂τF)∇F/|∇F|².                        (8.1)

Extend it by zero with cutoffs in the fixed finite corner/tube
neighborhoods. The denominator is bounded below there.
Near an inner mouth we choose an equivalent velocity preserving
K0 as a set, which is useful for the fixed moment constraints.
In that corner (G_in,G_p) are independent coordinates. Choose
the smooth dual vector X with dG_in(X)=0, dG_p(X)=1 and set
V=-∂τG_p X. Only these two defining functions are active there,
so V(F)=-∂τF. The field is tangent to G_in=0 and extends into
K0 tangentially near its boundary, with a radial cutoff further
inside. Where the mouth functions are inactive the field can
be zero. Patch this velocity with (8.1) on overlaps where both
satisfy the wall equation, using a partition of unity; keep the
tangent choice on G_in=0. The resulting flow preserves K0 as
a set. The independence bounds for the two gradients pay the
dual-vector derivatives, with the same estimates below.
The flow preserves the equation F=0, because
∂τF+∇F.V_rad=0 on the wall. Its compact support is inside
|x|<44/k, and it is the identity near B.
For fixed j≥0 direct differentiation gives bounds

 v_j(h):=sup_τ||V_rad,τ||_Cj
       ≤C_j h^(2-2j) sup_τ|β'(τ)|                       (8.2)

in dimensionless variables, with fixed k conversion factors in
physical coordinates. Indeed ∂τr_p=ℓ_p h²β'_p;
near an active tube wall ∂rG_p=-(1+dist²/r_p²)/2 is bounded.
Each additional derivative of the rounding or a cutoff on its
h² band costs at most a fixed h^-2. Derivatives of the tube
functions cost at most h^-1 per order and are absorbed by this
larger bound. Differentiating 1/|∇F|² is paid by c_∇ and the same
finite product rule. No normalized transmission derivative is
being estimated in (8.2).

For the ambient flow Φ_rad,τ, let B_j bound its jth derivative
on the fixed support ball |x|≤44/k, uniformly in τ; outside that
ball its displacement is zero and its derivative is the identity.
B_0 is bounded by the total integral of v_0 plus the fixed support
diameter. One may take
B_1=exp(∫v_1). For j≥2 the differentiated flow equation gives

 B_j≤exp(∫v_1)∫ Σ_(π partition of {1,...,j}, |π|≥2)
        v_|π| Π_(Q∈π) B_|Q|.                           (8.3)

The B_l on the right have l<j, so this is a finite recursive
bound. For the inverse flow reverse time and apply the identical
recursion. The cumulative C^j displacement/velocity cost is
bounded by the same composition polynomials times ∫v_l.
There is no assertion that (8.2) is small for large j.

Compose this flow with T_u_h(τ) and T_u_h(0)^-1. These are the
actual complete ambient maps from D_0 to D_τ. Spatial derivatives
of T_u through order j are bounded by a fixed polynomial in
1+|u| and the fixed cutoff/profile C^(j+1) norms; their inverse
derivatives are obtained by differentiating T_u^-1∘T_u=identity,
with ||DT_u^-1||≤2. The small |u|≤C_Ah³ was already established.
To include path length, not just endpoint cost, the derivatives
u_h^(r)(τ) have the following noncircular finite recipe.
Pull back the actual weak operator and its three moments by the
already constructed radius charts. Their coefficient derivatives
and moment derivatives are explicit finite products of (8.1)–(8.3),
the fixed moment functions and Jacobians. Let E_r(h) bound their
parameter derivatives through order r on the compact box.
These E_r are finite bounds on known coefficient functions, not
unknown inverse estimates.

The uniform complementary inverse M_W implies the differentiated
inverse formula

 ||(B_W^-1)^(r)||≤M_W
       Σ_(a=1)^r binom(r,a) E_a(h)
                         ||(B_W^-1)^(r-a)||,            (8.4)

with initial value M_W. If moment coordinates vary, use their
finite moment Gram inverse first, whose derivatives satisfy this
same identity. It supplies the corresponding bounds on lifts and
on all partial derivatives F_ab(h) of
F_root(τ,u)=Re Z(h,β(τ),u)-t_h²A_τ. The inverse of its u derivative
is at most J_L=2||L^-1|| after decreasing h.
Implicit differentiation then bounds U_r=sup|u_h^(r)| by

 U_r≤J_L Σ r! F_(a,|b|)(h)/
                    [a! Π_j b_j!(j!)^b_j] Π_j U_j^b_j,  (8.5)

where a+Σ_(j=1)^(r-1)j b_j=r and the sum omits the single
highest derivative term already moved to the left. For r=1
the sum is simply F_10. Thus (8.5), starting at U_0=C_Ah³,
is a finite recursion; all mixed derivatives are retained.
In particular ∫|u_h'| is paid. Together (8.2)–(8.5) and the
ordinary composition rule bound all fixed C^j costs for the
complete ambient maps, their inverses and the whole path.

The exact full weak inverse is also paid, rather than replaced
by its three-dimensional Gram. Decompose a complete pulled-back
zero-wall space into the three lifts and W. The W block has
inverse norm M_W, all lift and moment maps have bounded H1 norms
at this fixed design, and
||Z^-1||≤2/(kg_K t_h²) by (6.5)–(6.6).
Solving these two blocks gives

 ||B_full^-1||_(H1-dual→H1)
             ≤C_m(1+2/(kg_K t_h²))=:M_full(h)<∞.         (8.6)

This estimates the full complement, receiver and retained
resonances. It is not a favorable h-uniform forward estimate.
At each higher fixed wall order, flatten the complete finite
atlas obtained above, apply the localized H2 estimate with
cutoffs, differentiate tangentially and solve the equation
for the highest normal derivative. If E_wall,r(h) denotes
the explicit coefficient/chart bound from (6.1),(8.2)–(8.3),
this gives recursively

 K_(r+1)(h)≤C_r(E_wall,r+2(h))
             [K_r(h)+M_full(h)],                        (8.7)

after increasing a finite polynomial C_r for the cutoff/product
terms. Start at the weak H1 bound (8.6).
These finite-order estimates cover the actual whole field,
normal trace and their parameter derivatives; they do not
claim a global Gevrey bound for the rounded C∞ wall.
On the exposed patch the sharper source bounds (7.1)–(7.2)
give directly
||q_h||_Cj(T)≤||q_C||_Cj(T)+K_T,j,0 M_ν.

For regraphing, set r_re=c_m h²/(8k), below the complete reach.
The actual velocity has finite C1 norm by (8.2)–(8.5).
Partition [0,1] into finitely many subintervals so that the
integrated C1 displacement on each is less than a fixed small
constant and its C0 displacement is <r_re/4. The nearest-normal
projection to the starting complete wall on each subinterval
has nonsingular derivative. Its inverse derivatives satisfy the
same inverse/composition recursion used above. This supplies
finite graph heights, graph derivatives and coordinate changes
at every fixed order, without forcing the entire corridor into
one tiny initial graph ball.

Actual q chart inverse derivatives and area reciprocals are
paid similarly. The identity Dq^-1=(Dq)^-1 starts with the
positive bound in (7.5); higher derivatives are finite sums
of lower inverse derivatives and D^jq, solved by that same
inverse matrix. The area density is positive and its reciprocal
derivatives follow by differentiating J·J^-1=1. The exposed
support remains in the declared T, and B is unchanged on this
path, so its actual field, conormal and inverse bounds are its
fixed complete ones. These are all finite, explicitly defined
recursive constants for this same physical instance.


<!-- Native be009316fe50f7a8; exact character range [43553,51545) -->

## 9. Same-body actual conormal charts and finite geometry ledger

This step uses the same D_h and same α_h as (8.9). It does not
use the source body or zeros of native 710. At this fixed finite
design take slightly larger protected polar patches than the
closed charts |s|≤r_m. Every aperture, rounding region and control
support misses these patches and a fixed collar inside the cavity.
The wall there is exactly the reference sphere, with material
normal ν_Dh=-ω.

In the reference variables, (4.2), (5.4) and (8.7) give

 ||t_h U_Dh∘T_(u_h)-∑_j c_j^m φ_j||_H1(B_T)
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (9.1)

Indeed t_hα_h stays bounded, w_j-φ_j=O(h^(3/2)), the coefficient
difference is e_c,m, and v_h has uniformly bounded H¹ norm. The
maps T_(u_h) are identity on the protected collar. There the
difference in (9.1) solves the homogeneous Helmholtz equation and
has zero trace on the same fixed smooth spherical wall: U_Dh is
the actual homogeneous total field, and each φ_j solves that
equation on the cavity side. Local Dirichlet regularity on nested
fixed patches upgrades (9.1) to an H^s bound for each fixed s.
For example flatten the fixed wall, apply the H² estimate with a
cutoff on the larger patch, then differentiate tangentially and
use the equation for the normal derivatives; iteration gives
the stated finite-s bounds. Sobolev embedding at s large enough
controls the normal trace and one tangential derivative. This is
a local boundary estimate with constants depending on the fixed
protected patch, not an inference of normal convergence from H¹
without a PDE.

Since ∂_{ν_Dh}φ_j=-q0Y_j on these patches and c^m=ρ_m(1,i,0),
we obtain

 ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)
       ≤C_m(h^(3/2)+e_c,m(h)+t_h)=:e_q,m(h)→0,             (9.2)

with a_m=-q0ρ_m sqrt(3/(4π))>0. This proves (S2) for the actual
material conormal with its correct inward-to-cavity sign.

Choose h small enough that e_q,m(h)≤a_m r_m/16, and identify C
with R². Write t_h q_h∘Ψ_±=a_m s+E_h(s). The map
s↦-E_h(s)/a_m takes the closed radius-r_m/4 disk into the
radius-r_m/16 disk and has derivative norm at most r_m/16<1/16.
The contraction theorem gives a zero there. On the full radius-r_m
disk, a_m I+D E_h has smallest singular value at least a_m/2.
For s,t in that disk, integration along the straight segment gives
|a_m(s-t)+E_h(s)-E_h(t)|≥(a_m-||D E_h||)|s-t|; hence the zero
is unique in the chart. Its actual q_h derivative has smallest
singular value at least a_m/(2t_h). Since Ψ_± is a smooth chart
immersion, this is rank two on the actual wall.

On r_m/2≤|s|≤r_m,
|t_h q_h|≥a_m r_m/2-a_m r_m/16≥a_m r_m/4.
For s=r(cosθ,sinθ), the error value is at most a_m r/8 and its
θ derivative at most a_m r/16. Therefore

 Im(conjugate(t_hq_h)∂_θ(t_hq_h))
       ≥(1-1/8-1/16-1/128)a_m²r²,
 |t_hq_h|²≤(1+1/8)²a_m²r².

Their quotient is greater than 1/2. This proves the local argument
derivative in (S3). Homotopy through a_m s+τ E_h(s), 0≤τ≤1,
never crosses zero on a circle in this annulus, so its winding is
one. The two chart orientations on the sphere are opposite; no
contradictory nonzero total index on the closed wall is asserted.
The nonzero annulus, its positive physical radii, and the derivative
margin are all on the very same D_h as the residual (8.9).

We record geometric scales rather than silently treating h→0 as
a legal compact limit. For this frozen finite routing choose a
positive clearance less than all curve tubular radii, mutual curve
distances, distances from protected pieces, and straight end lengths.
For h sufficiently small, all radii r_p(h) lie between
ℓ_p h/2 and 3ℓ_p h/2, are below a fixed fraction of that clearance,
and the rounding width h²/100 is a small fraction of every radius.
The complete wall gradients in (3.5) are bounded below at zero:
on single active pieces this is a fixed wall or tube bound, and
at the normal junctions the two gradients have an angle bounded
away from opposition. The fixed mollifier has first derivatives
bounded and second derivatives O(h^-2); the original tube Hessian
is O(h^-1). Thus all principal curvatures of the smoothed wall
are bounded by C_m k h^-2 in physical units.

For completeness this local curvature bound is combined with
separation, rather than used alone to assert reach. Away from a
single prescribed corner or one smooth surface piece, distinct
parts of the finite construction have separation at least c_m h:
distinct routes and distant wall pieces have a fixed separation;
opposite sides of one tube have separation comparable to its
radius; the only shrinking wall/tube encounters are its specified
normal corner charts. In each such corner chart rescaling by h²
gives a graph with uniformly bounded second derivative and a
gradient lower bound; the two active coordinates remain uniformly
independent. A smaller fixed graph disk in these scaled charts
has injective normal coordinates for distances c_m h². The same
holds on the fixed sphere, torus and tubular pieces. If two normal
segments from nonlocal pieces intersected at smaller distance,
their basepoints would be within 2c_m h², contradicting the
separation just described. Within a local graph the mean-value
estimate for its Lipschitz normal, after reducing c_m, precludes
such an intersection. This gives a complete normal tubular radius
at least c_m h²/k. The retuning is identity at all junctions and
tubes and is O(h³) in C² on a fixed protected patch, so the same
conclusion holds, with a reduced c_m, at u_h(A_m).

The constants c_m may be made smaller to cover all finite local
charts. They are positive at this design, not asserted uniform
over m. The following is the actual simultaneous ledger:

| Quantity | Bound at the same finite design and positive h |
|---|---|
| Complete residual and FF4 difference | Q_m+E_m(h), (8.4)–(8.9) |
| Outer gap to ∂B | at least δ, independent of m,h |
| Observation real collar and complex width | K,η fixed before m,h |
| Smallest physical channel radius | at least c_m h/k |
| Physical rounding scale | h²/(100k) |
| Complete wall normal tubular radius | at least c_m h²/k |
| Polar chart physical radius | Rr_m, independent of h |
| Normalized actual conormal error | e_q,m(h), (9.2) |
| Actual annular conormal lower bound | a_m r_m/(4t_h) |
| Angular phase derivative on annulus | at least 1/2 |

Given ε, first arrange Q_m<ε/2 and the Gram/passive margins. This
fixes the finite rows, paths, β values, patch sizes and constants.
Then take h below the geometric, complementary, Schur and transfer
thresholds, with E_m(h)<ε/2 and e_q,m(h)<a_m r_m/16. Each is an
eventual inequality for all sufficiently small positive h, so their
finite intersection contains a positive interval. Every h in that
interval proves (S1)–(S4), with one actual body for each h.

The final limit is exact. We have not proved an explicit rate of
the cell modulus e_mass,m(h) relative to h². Shrinking h at fixed
m does not remove its fixed quadrature bias Q_m. Neither (8.9)
nor the reach lower bound proves any comparison of the actual
residual with the safe shape radius. Across improving quadratures,
the route distances, patch sizes, β values, six-control inverse and
thresholds can change. The very small full Schur scale t_h² also
does not give a uniform complete scattering or shape-response
inverse. The target extension domain here ends at Γ_C; no extension
through the deep drilled cavity has been added for a downstream
propagation consumer. All such extra estimates are independent.

This is therefore a fixed-positive-design existence result for
arbitrarily accurate seeds with actual same-body conormal zeros.
It is not a uniform seed/geometry ratio, a zero-wall iteration, or
an original equal-FF4 pair. As h tends to zero the cavity closes
off and the limiting material has two boundary components, so
there is no legal-limit or exact-root inference. The entire
proposition remains author work pending any separately authorized
whole-object correctness examination.
