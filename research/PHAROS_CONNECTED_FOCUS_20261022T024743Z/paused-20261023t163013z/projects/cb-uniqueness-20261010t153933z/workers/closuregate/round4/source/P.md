# Complete proof of the uniform exposed-price proposition

AUTHOR_RESEARCH_UNVERIFIED. This is a single internal argument.
Accepted inputs are be009316fe50f7a8, affc6ad13adab66d,
34fbf721b9d4334b, 9c6765dbbdd8695f, edce6d1507222d53,
a29d2dae13ff679c and 91c17995419db195, at the scopes specified below.
The printed frozen state of a29 is NOT the state considered here.
Its adjoint/duality argument is rebuilt. R39 and N51 are credited for
the already recorded two-factor and exterior-chain strategies, not
used as facts. No R35 retuned derivative enters this proof.

## 1. Internal initial-state reconstruction and the optical scale

Appendix A contains the complete mathematical S/P of the R6
construction, preserved byte for byte as internal derivation.
It is not invoked by author-finding ID as a correctness premise.
Its native inputs are the full leading-source theorem34, the complete
finite physical source affc, and the complete forward/Green arguments
9c/edce. In that derivation the generic outer inverse and response
proof is repeated for the NEW Fourier f. Thus old ac6's fixed f is
not changed by citation.

The construction fixes the entire outgoing Z0 including its passive
even contribution. In Appendix A notation,
Z0=-J q0(y) Obs P0,y-r_* Obs E0(q0),
r_*=J/(k||[E0q0]^∞||²)
 {Im(conjugate(q0(y))(Λ0q0)(y))
       -2k Re[q0(y)<[E0q0]^∞,P0,y^∞>]}.
The nonzero odd part supplied by native34 and outgoing uniqueness
from edce imply x>0 and p_F>0. These determine ξ=p_F/128 BEFORE f.
The analytic real native profile, one finite Fejer approximation and
one separately priced odd mode have response errors at most ξ/3 each.
All fixed derivatives of that SAME f, including its added mode, are
retained in the outer forward constants.

After f and those constants, choose δ, then one finite even n.
Appendix A P14--P20 retains the exact initial residual
R0,h=s² Obs Lδ+ε_src-ε_phys,
ε_phys=Obs[(v_h-U_C)+(w_h/τ_h-H)c+(w_h/τ_h)(c_h-c)],
c_h=(A-ik τ_h^-2G_h)^-1(τ_h^-1 b_h), c=(A-ikG)^-1b_load.
The limiting c has its original third equation, and c_h,3 is not
set to zero. The physical error bound is
E+(h)=C_bg K0+ h³+e_H C_c+(H_K+e_H)e_c,
e_H=sqrt(3)(K0+ e_mass+K1+ d_ap M_TV),
e_c=2(Δb+kΔG C_c)/(kg).
Here the kernels are those of C, and Δb and ΔG retain the original
plane load and the entire radiation Gram. ε_src is the complete signed
quadrature/row/removal/feedback/passive remainder. The single h
intersection pays E+(h), the source error and the actual exposed
chart errors, at the SAME six roots. No differentiated C0 transfer
statement is used.

Every h restriction in that initial argument holds on an eventual
interval at the now fixed design. Therefore its estimates hold for
all h in a common initial interval, with a(h) chosen from the ACTUAL
R0,h at each member. This observation changes no previously frozen
positive-h body. The estimates give S1 and full outer geometry and
first return exactly as printed in Appendix A.

There is a useful new lower estimate. From S1,
e_h/t≥(2/3)||V0||X-4ξ≥(2/3)x-(14/3)ξ>x/2,
where ξ≤x/128. Also e_h/t≤||V0||X+4ξ<2x.
The complete FF4 calculation in Appendix A gives
d_h^opt≥t p_F²/3. Those two estimates will pay the scalar slot without
a new small optical divisor. In particular shrinking h at fixed n,δ
does not make e_h smaller than xδs²/2.

## 2. Physical exterior entrance and the complete Schur identity

Fix the weak truncation sphere S56={|x|=56/k}. Use the full outgoing
sphere DtN, with EVERY harmonic multiplier
k(h_l^(1))'(56)/h_l^(1)(56), and its conjugate for incoming.
Native be009 P4 proves the complementary estimate at any fixed enclosing
sphere. Apply that proof here at56/k; do not identify inverse norms
at different spheres. The physical constrained outgoing lifts and
their Schur matrix are independent of the enclosing sphere: outgoing
extension across an intervening annulus, followed by Green's formula,
preserves the moment equations and the Schur form. Uniqueness of the
moment-zero complement identifies the extended lifts. Thus this uses
the same physical roots, not a second tuning.

Pull back the six cavity-control map; it is identity outside its
protected cavity region. V_h is the complete zero-wall ambient H¹
space and W_h its three zero-cavity-moment subspace. The symmetric
BILINEAR form B_h uses no conjugation. Let Q_h invert B_h on W_h,
let w_h,j have cavity moments δ_ij and be B_h-orthogonal to W_h,
and put Z_h,ij=B_h(w_h,i,w_h,j).
Native be009 P4--P5 and affc P6 give
||Q_h||≤Q_*, ||w_h||C³→H1≤W_*,
Z_h=τ_h² M_h, M_h=A-ik Ghat_h,
Ghat_h=τ_h^-2G_h≥gI/2, ||M_h^-1||≤C_S=2/(kg).           (P1)
The last estimate follows by taking the imaginary part of the
Hermitian pairing with M_h, using its full positive Gram.
No eigenmode beyond the exact three-dimensional cavity kernel has
been projected out; Q_h contains the entire remaining cavity, tubes,
mouths and receiver.

For ANY complete functional F, the exact inverse identity is
R_h^+F=Q_h(F|W_h)+w_h Z_h^-1 f_h,
(f_h)_j=F(w_h,j).                                      (P2)
Testing against W_h proves the first block equation; testing against
each w_h,j proves the second because B_h is symmetric. Their moment
coordinates give all of V_h. The lifted volume sources
-(Δ+k²)w_h,j=Σ_i (Z_h)_ij σ_i and the complementary opposite
moment source remain in (P2). They cancel in the physical forced
solution. The incoming version is the conjugate identity, with
conjugate Z_h, conjugate lifts and all of the conjugate complement.

The same-root aperture theorem be009 P7--P8 gives the EXACT exterior
representation
w_h,j(x)/τ_h=∫ΓC P_C,y(x)dμ_h,j(y), x∈G_C,
max_j ||μ_h,j||TV≤M_TV,                                (P3)
where μ_h,j is τ_h^-1 times the full physical trace measure on all
mouths. Its masses tend to r_pj and its support diameters tend to zero.
On any compact exterior receiver or exposed closed collar E separated
from the mouth list define
K_E,j=max_y ||P_C,y||Hj(E),
L_E,j=sqrt(3) M_TV K_E,j.                              (P4)
The y maximum is on fixed closed mouth neighborhoods disjoint from E.
For collars meeting ΓC, the field has zero trace there and the kernel
is smooth up to that analytic boundary. Source and receiver derivative
versions of K_E,j are defined on the same separated compact product.
All are fixed HOUSING forward constants. P3 proves
||w_h||C³→Hj(E)≤τ_h L_E,j.

If |F(z)|≤b||z||H1(E_in), then |f_h|≤b τ_h L_in, while
||Q_h F||H1≤Q_* b (with the displayed localization/trace norm of F).
Restricting P2 to E_out gives exactly
||R_h^+F||H1(E_out)≤[Q_*+L_out C_S L_in]b.              (P5)
There are TWO transmission factors, one in f_h and one in the
receiver lift. Their product cancels τ_h^-2. This proves S2.
Sphere loads use the fixed trace bound and
L_48,tr=sup||w_h/τ_h||C³→H1/2(S48), also paid by P3--P4.
All source and receiver sets may be unions of finitely many such
sets; their finite norm-sum factors are included in L.

For comparison the complete upper inverse bound is
Q_*+W_*² C_S τ_h^-2. It cannot become uniform. Let ℓ=(ℓ_1,ℓ_2,ℓ_3)
be the cavity-moment map, ||ℓ||≤M_ℓ, with its fixed right inverse.
Choose a unit vector z and F_z(v)=z·ℓ(v). Then F_z|W_h=0 and
f_h=z. Its solution has moments Z_h^-1z. Since
||M_h||≤C_M=||A||+k sup||Ghat_h||,
||Z_h^-1z||≥τ_h^-2/C_M. The inequalities
||F_z||≤M_ℓ and ||R_h F_z||≥||Z_h^-1z||/M_ℓ give
||R_h||≥τ_h^-2/(C_M M_ℓ²).                             (P6)
This keeps the forced resonance present. P5 is not claimed for F_z.

The original plane is also handled without changing illumination.
At S56 its datum is ∂r p-Λ56^+p. Pairing with w_h gives exactly
4πF_h(-d), hence an O(τ_h) load. P5 and the bounded complementary
field give a uniform exterior H¹ bound C_U on all of our receiver
and path collars. Its full cavity norm is still allowed to diverge.

## 3. Actual off-mouth q, fixed image annulus, and area

Let T'⊃⊃T be the native affc exposed source-zero neighborhood, chosen
after the finite design and before h. Its closure misses every mouth,
route end and six-control support. Thus Γ_Dh=ΓC there, including
its material normal and actual area.

Write q_ext=∂ν(U_C+Hc) on T'. The exact physical representation gives
q_h=q_C+∂ν P_C[trace(v_h-U_C)]
              +Σ_j c_h,j ∂ν P_C[μ_h,j].               (P7)
The first trace has L¹ norm≤C_bg h³ by be009 P5/affc P6.
For j≥0 let K_q,j and K_q,j,1 be the Cj_x and Cj_x C1_y
bounds for ∂ν_x P_C,y on T' times the closed mouth neighborhoods.
These involve the complete outgoing housing inverse and positive
physical separations. For fixed j,
||q_h-q_ext||Cj(T')
 ≤C_bg K_q,j h³
  +sqrt(3)(K_q,j e_mass+K_q,j,1 d_ap M_TV)|c|
  +sqrt(3)K_q,j M_TV |c_h-c|.                          (P8)
Every term tends to zero at the fixed design. In particular this
proves the needed C¹ convergence physically. It does not deduce a
wall derivative from small Y+ data.

The source zero in native affc P5 has an explicitly paid real
Jacobian. In its coordinates Ψ(t), |t|≤2r_s, r_s=κ_δ s³,
the derivative differs from λI by≤λ/32, λ comparable to s².
Its physical differential has singular values between
c_δ s^6/k and C_δ s³/k. Consequently the image of the r_s disk
contains a physical disk of radius c_δ s^9/k, and its q image
contains a disk of radius c_δ s^5. These statements are the actual
source calculation in affc P5, whose full proof was read, not a
C0 transfer inference.

Choose a smaller source disk and a fixed R*>0 inside that q image.
Require the P8 C¹ error to be below, for example, one eighth of the
Jacobian margin and one sixteenth of its value-image margin.
The contraction map t↦t-(Dq_ext(0))^-1(q_h(t)-w) then maps a fixed
smaller disk into itself and has derivative norm<1/2, for all
|w|≤R*. It gives the true x_h(w)=q_h^-1(w) and its zero x_h(0).
Choose the S annuli and rectangles in this FIXED image disk.
Choose additionally 0<a_fix<a_q and b_q<b_fix<R* with margins.
The physical annular container {a_fix<|q_ext|<b_fix} is fixed before h.
The C0 error in P8 makes it contain every actual-q support annulus,
and |q_h| is bounded below on its closure after slightly narrowing
its two edges. Thus there is one physical annular support container,
as well as one fixed choice of actual-q radii, throughout the family.
On the actual-q supports |q_h|≥a_q. This adds finitely many eventual
h inequalities, all independent of target/tolerance.

Upper Cj bounds in P8 need no further smallness thresholds.
Differentiating q_h(x_h(w))=w gives
Dx_h=(Dq_h)^-1,
D^j x_h=-(Dq_h)^-1 Σ_(partitions π, |π|≥2)
 D^|π|q_h(x_h)[D^|B1|x_h,...,D^|B_|π||x_h], j≥2.       (P9)
The summands contain only lower inverse derivatives. This gives
uniform bounds at every fixed order. The metric is the fixed housing
metric composed with x_h, and
μ_h=sqrt(det((Dx_h)^T g_C Dx_h)).
Its lower bound follows from the two Jacobian bounds; reciprocal
derivatives follow by differentiating μ_h μ_h^-1=1. These formulas
pay all physical H⁴/chart comparisons, normals, areas and trace
constants. They do not replace μ_h by coordinate Lebesgue measure.

There is also a genuine fixed analytic local collar entrance.
The torus charts and homogeneous zero Dirichlet equation on T' are
analytic. The zero-wall analytic estimate used in native be009 P1,
applied on fixed nested patches separated from the mouth sources,
bounds receiver derivatives of the housing kernel by
A_T R_T^-j j!, for some R_T>0. Its input is the full fixed-housing
solution on a larger collar, bounded by the fixed housing inverse;
compactness of the separated source set makes the constants uniform.
Applying P3 and P7 preserves this derivative bound with multiplier
M_TV and bounded c_h. The same statement for an incoming homogeneous
dual uses P5 on the larger collar. This supplies an h-independent
local analytic width at the finite design. No analytic claim is made
across a mouth or on the globally rounded wall. Only finite derivative
versions of this entrance are needed for S4.

## 4. Complete supported Poisson kernels and DtN, including the remainder

Here is a direct construction paying ALL source derivatives needed
by smoothing and by the phase tests. Choose housing patches
T0⊂⊂T1⊂⊂T2⊂⊂T', with the whole closed phase-support annulus
x_h({a_q≤|w|≤b_q}) inside T0 for every small h; in particular
x_h(Q2) is inside T0.
Choose a smooth fixed fluid-side collar cutoff χ=1 near T1 and zero
outside a collar above T2, with its support missing all mouths.
For boundary g supported in T0 set u_C=E_C^+g on G_C.
The product χu_C extends by zero to the rest of G_Dh. It has actual
boundary trace g, since its nonzero boundary is all an actual
unchanged housing wall. Define F_g=(Δ+k²)(χu_C)=[Δ,χ]u_C.
It is supported a fixed positive distance from T0. There is no
internal mouth jump because χ vanishes near every mouth. With the
sign convention -L R_h F=F,
E_Dh^+g=χu_C+R_h^+F_g.                                (P10)

The commutator kernel is [Δ,χ]P_C,y. On its source y∈T0 and
spatial support the kernel is smooth; every fixed y derivative
has a bounded H^-1 functional norm localized to a fixed exterior
collar E_F. P5 bounds R_hF_g on observer and exposed collars.
Local homogeneous Dirichlet estimates, proved by the tangential
difference-quotient/normal-equation induction of native9c II.2,
convert its local H¹ bound into every fixed trace derivative.
Thus, near T0,
Λ_Dh^+g=Λ_C^+g+∂ν R_h^+F_g.                           (P11)
The second term has a uniformly Cj_x Cj_y kernel for every fixed j.
The singular first-order Λ_C term remains. Conjugating establishes
the incoming identity; it does not turn an outgoing bilinear
transpose into an incoming one.

For the observation kernel, χ=0 on the master annuli and on an
enclosing receiver sphere. P10 with its smooth parameter y therefore
gives uniformly bounded source derivatives of Obs P_Dh,y into Y+,
and also into the stronger norm with one extra observer/angular
derivative. Trace on a separated sphere and its full outgoing
representation pay the annulus H² and full FF4 H² norms. Equivalently
one can differentiate the complete sphere kernels
exp(ik|x-z|)/(4π|x-z|) and exp(-ikω·z), with their normal factors.
All radii have positive separation. Source differentiation acts
on [Δ,χ]P_C,y and then a bounded exterior map; it does not
differentiate h asymptotics or ignore the cavity force.

The localized H^m→H^(m-1) DtN constants follow from P11, the complete
fixed housing map, and the smooth remainder. Multiplication by q_h,
1/q_h, the physical density μ_h and fixed cutoffs is bounded by
their P8--P9 product sums. Thus the response kernels
μ_h q_h Obs P_Dh,x_h(w),
(i/4)Obs P_Dh,x_h(w)/conjugate(q_h(x_h(w)))
and their first source derivatives in X are uniformly bounded.
These are precisely the two kernels used in the final smoothing
error. There is no claim of a bounded Cj kernel at the DtN diagonal.

For the local nonlinear budget, a further consequence is useful.
An exposed ambient graph v changes the pulled form by Δ_v B
supported in a fixed such exterior collar N, with
|Δ_v B(u,z)|≤c_B||v||C1 ||u||H1(N)||z||H1(N).           (P12)
Cavity moments are unchanged because the map is identity there.
On ||v||C1≤r, choose 2Q_* c_B r≤1/2. The entire complementary
inverse is bounded by2Q_*. Its new lifts satisfy EXACTLY
w_h(v)-w_h(0)=-Q_h(v)[Δ_v B(w_h(0),·)].
Thus ||w_h(v)-w_h(0)||H1≤2Q_* c_B L_N τ_h ||v||C1,
and each required exterior restriction remains O(τ_h).
Symmetry and moment orthogonality give the exact two-sided identity
Z_h(v)-Z_h(0)=Δ_v B(w_h(v),w_h(0)).
Consequently
||τ_h^-2(Z_h(v)-Z_h(0))||
 ≤c_B L_N(L_N+2Q_* c_B L_N r) ||v||C1.                (P13)
Choose r additionally so C_S times the right coefficient times r
is≤1/2. Then ||Z_h(v)^-1||≤2C_S τ_h^-2. This is an h-independent
EXPOSED graph ball with all six controls FIXED. No equation forcing
Re Z_h(v)=τ_h²A is imposed.

The determinant and inverse-matrix coefficients extend holomorphically
to a slightly smaller complex C¹ ball, with the same Neumann bounds
for Q_h(v) and normalized Z_h(v). The full exterior original-plane
field is therefore uniformly bounded there by its exact block formula.
Cauchy estimates on this ball give uniform derivatives through order
three into Y+, and hence a uniform C¹ Taylor remainder constant.
Actual C¹ conormal variation uses a C6 displacement bound and the
local fixed-collar induction as in9c II.2. The full inverse remains
large; P12--P13 explain why it is not the relevant exposed Taylor
constant. Remote whole-wall displacements have separate costs.

## 5. The incoming ALL-X-dual and its physically priced tests

Let O48:H1/2(S48)→X be the complete outgoing sphere Dirichlet
observer. For every real λ∈X*, Λ=||λ||, its pullback has the form
λ(O48 z)=Re<z,conjugate ψ>, ||ψ||H^-1/2≤C48 Λ.
The constant uses all sphere and angular modes. Construct the complete
incoming v_λ with source -ψ δ_S48 and zero full trace on Γ_Dh.
At56/k its exterior condition is incoming. P2 and P5, applied to the
actual interior sphere trace functional, give
||v_λ||H1(E)≤C_adj,E Λ,
C_adj,E=C48[Q_* C_tr,48+C_S L_E L_48,tr].              (P14)
All E used here lie outside C, or in an exposed zero-wall collar.
We never bound its whole cavity norm by this number.

Local source-free boundary regularity of order six on fixed nested
exposed collars now gives
||a_λ||H4(T0)≤C_a Λ, a_λ=∂ν v_λ.                     (P15)
The constant is the finite collar/trace induction factor times
C_adj,E. The source sphere is separated from those collars.
The corresponding U_Dh exterior H¹ bound is C_U from P5.
These statements provide the forward inputs that the frozen a29
argument formerly charged to a complete inverse.

Green's identity on the complete physical domain gives
λ(Obs E_Dh^+g)=Re∫Γ_Dh g conjugate(a_λ)dS.             (P16)
Indeed the conjugate incoming adjoint is outgoing, so the exterior
bilinear Wronskian vanishes; the jump at S48 is -conjugate ψ.
Approximation in H^-1/2 justifies this for arbitrary product-X λ.
No arbitrary λ is assumed to be only a volume or only a far-field
test. The full O48 pullback includes both components.

Choose χ0≥0 in q coordinates, equal to one on Q0 and supported in Q1.
In physical coordinates put
A_λ=Re(q_h conjugate a_λ), B_λ=Im(a_λ/q_h),
I_χ=∫χ0 dS>0, c_λ=I_χ^-1∫χ0 B_λ dS.
The uniformly positive area gives a uniform lower I_χ. P8--P9 and
P15 give |c_λ|≤C_c Λ. Both real tests
u_λ=χ0 A_λ, r_λ=χ0(B_λ-c_λ)
lie in V_h and the second has EXACT physical-area mean zero.
A concrete uniform C_test is the sum of the Leibniz bounds through
order four for these two products:
C_Leib,4 C_chart,4 ||χ0||C4
 [ (||q_h||C4+||1/q_h||C4) C_a
                 + C_c ||1||H4(supp χ0) ],           (P17)
with maxima replaced by their P8--P9 upper values and with the
fixed two-component norm factors. This uses the independent H⁴
norm of V_h, not a norm defined by successful controls.

Let t_λ=||K_h*λ||V_h*. From P16 and the exact +i/4 convention,
∫χ0 A_λ²≤C_test Λ t_λ,
∫χ0(B_λ-c_λ)²≤4C_test Λ t_λ.                         (P18)
Since a_λ/q_h=A_λ/|q_h|²+iB_λ,
d_λ:=||a_λ-i c_λ q_h||L²(x_h(Q0))
 ≤C0 Λ^(1/2)t_λ^(1/2),
C0=sqrt(C_test) sqrt(q_min^-2+4q_max²).                (P19)
Also d_λ≤D0Λ from the forward bounds, uniformly in h.

## 6. Quantitative Cauchy propagation without a neck

Shrink h0 once so all x_h(Q0) contain a COMMON exposed disk about
a fixed source-limit point x_ext(w_c), w_c∈Q0. This follows from P8
and the support margin; it involves no new derivative order. Choose
one fixed small three-ball Q_b centered on this physical disk whose
wall intersection is inside all x_h(Q0), missing all mouths and
other sheets, with k radius<1/4. On its fluid part let
y=v_λ-i c_λ U_Dh. It is homogeneous with zero Dirichlet trace.
P14 and the local C_U bound give ||y||H1≤A0Λ there and throughout
all exterior propagation collars, A0=C_adj+C_c C_U.

Zero-extend y through just this disk into the material portion of Q_b.
Because its trace is zero this is H¹. Distributionally its Helmholtz
source is (a_λ-i c_λ q_h)δ_ΓC, with the material-to-fluid normal.
The fixed cap trace bound puts its H^-1 norm below C_cap d_λ.
The auxiliary ball Dirichlet operator is coercive: the
one-dimensional Poincare estimate of a containing cube and kr<1/4
bound the negative mass by a fixed fraction of the gradient term.
Solve on Q_b for z with the same source and zero boundary:
||z||H1≤C_sol C_cap d_λ.
Then y_tilde-z is homogeneous throughout Q_b, small in a material-side
subball and bounded by C A0Λ on Q_b. This is an auxiliary Cauchy
construction, not continuation of a physical outer field into a cavity.

For homogeneous Helmholtz u, H(x,t)=exp(kt)u(x) is harmonic in R⁴.
Its orthogonal harmonic expansion gives
||H||L²(B_r^4)²=Σ_l A_l r^(2l+4), A_l≥0.
Cauchy--Schwarz yields
||H||L²(B_2r^4)≤||H||L²(B_r^4)^(1/2)
                         ||H||L²(B_4r^4)^(1/2).       (P20)
Integrating exp(2kt) on nested fixed cylinders compares the lifted
norms with three-dimensional norms. Those radius and exp(kr)
factors are paid. A finite chain crosses the auxiliary ball once.
Add z back, absorbing a linear d_λ term by d_λ≤D0Λ.

From the resulting FLUID ball take paths in G_C to a finite cover
of 46.8/k<|x|<47.2/k. Such paths exist because the own exterior
of the solid torus C is connected. Stop paths at a sphere outside
the housing and connect through the full outer annulus; they can
remain below48/k. Compact paths in this open set have positive
clearance from C. The beginning is in the outward housing collar,
not the thin internal channel. All paths and their neighborhoods
are fixed after n,δ and before h, λ and the target.
Their large-ball H¹ bounds are P14 and C_U, not global cavity norms.

Let J dominate the square-root steps, including the initial crossing,
the norm comparisons and final cover. Starting with the bound
C_sol C_cap d_λ, iterate
D_(j+1)=C_j sqrt(A_j D_j),
where A_j≤A0Λ times a fixed lifted-volume factor. The finite product
of these C_j, A_j/Λ, cap bounds, and the final Caccioppoli/trace
constant defines C_prop. The recursion therefore proves
||y||H1(46.9/k<|x|<47.1/k)
 ≤C_prop Λ^(1-2^-J) d_λ^(2^-J)
 ≤C_prop C0^(2^-J) Λ^(1-β)t_λ^β,
β=2^(-J-1).                                           (P21)
All of J and C_prop are independent of h. When t_λ=0 the same
argument gives y=0 on the required exterior collar. Neither that
zero conclusion nor a trace-zero physical outer field is required
inside the cavity.

Every outgoing target Z in S is homogeneous on the paid region
around S47. Green outside S47, with the source jump at S48, gives
λ(Z)=Re∫S47 [Z ∂n conjugate(y)-∂n Z conjugate(y)]
                                      +c_λ ell_h(Z).   (P22)
The full original-plane Wronskian identifies the last functional
with the FF4 formula in S; its plane term is Im F_Z(d), and its
scattered cross term is -2γ Re∫F_Z conjugate(F_Dh).
This follows from edce's complete Green/FF4 identity with the
stated radiation conventions. Only actual U_Dh outside C is used.

Target Cauchy traces at S47 are bounded by C_Z||Z||Y+.
The two dual traces of y are bounded by C_y||y||H1 of the smaller
collar. For ell_h(Z)=0, P21--P22 give S4 with the explicit recipe
C_Q=C_Z C_y C_prop C0^(2^-J).                          (P23)
Zero Λ is harmless. This is the entire ALL-X-dual estimate, not an
estimate on a selected dual subspace or on singular vectors.

## 7. Independent H⁴ ball, exact-area smoothing, all fixed orders

For M=||Z||Y+ and absolute tolerance d0>0 put
B=(C_Q M)^(1/β)(d0/2)^(-(1/β-1)).
The elementary split at z0=(d0/(2C_Q M))^(1/β) proves for z≥0
C_Q M z^β≤d0/2+Bz.
Apply with z=t_λ/||λ|| and use P23:
|λ(Z)|≤(d0/2)||λ||+B||K_h*λ||.                        (P24)
The radius-B Hilbert ball of V_h is weakly compact. The separated
kernels in P10--P11 give one extra observer/angular derivative,
so K_h is compact into the exact X. Its image of that ball is
compact and convex. Its sum with the closed radius-d0/2 X ball
is closed. Real Hahn--Banach separation and P24 put Z in that sum.
Thus there are H⁴ profiles of norm≤B with error≤d0/2.

In q coordinates zero-extend these profiles and use one fixed smooth
unit-mass mollifier ρ, with support small enough for Q1→Q2. Set
u_σ=ρ_σ*u, r_σ=μ_h^-1[ρ_σ*(μ_h r)].                  (P25)
Then ∫μ_h r_σ=∫μ_h r=0 exactly. Leibniz and coordinate H⁴
equivalence give the uniform C_mol,4 B bound. The L² norm of an
order-j mollifier derivative in dimension two is
σ^(-j-1)||D^jρ||L². This proves
||u_σ||Cj+||r_σ||Cj≤C_mol,j B σ^(-j-1).
H⁴ embeds into C² on these compact two-dimensional charts; its
uniform embedding gives the sharper bound in S8.

Interchanging the kernel integral and convolution in P25, the
first source derivatives already paid at the end of P4 give
||K_h(u_σ,r_σ)-K_h(u,r)||X≤C_sm σ B.                  (P26)
Here C_sm is the sum of the two actual first-kernel-derivative
bounds, fixed support L¹/L² factors and the first absolute moment
of ρ. No inverse norm is hidden in it. Choose
σ=min(σ0,d0/(2C_sm B)).
This proves the stated smooth profile estimate for each h and
the SAME control at all fixed derivative orders. If M=0 take
zero controls. No Gevrey or analytic radius is assigned to ρ or
to these resulting compactly supported profiles.

## 8. Exact optical payment at this NEW pair and raw occupancy

For T=U_Dh|∂B_h, Q=∂N U_Dh there, the actual identities are
Q=q_Bh+Λ_Bh^+T, T_Bh T=-F_Rh.
The complete sesquilinear flux polarization gives
(Λ_Bh^+-Λ_Bh^-)/(2i)=γ T_Bh* T_Bh.
Thus i(Q-Λ^-T)=i q_Bh-2γ T_Bh*T_Bh T and
Re[q_Bh conjugate(i(Q-Λ^-T))]=b_h^opt.
The incoming Hermitian adjoint and the outgoing bilinear transpose
are used in their respective places; they are not interchanged.

The Wronskian evaluated at Γ_Dh gives ell_h(K_h(u,r))=0:
the ordinary contribution is Im∫|q_h|²u=0 and the phase
contribution is (1/4)∫r=0. Evaluated at ∂B_h it gives
ell_h(-Obs E_Bh(q_Bh u_B))=-∫b_h^opt u_B dS.
The optical laws for the two ACTUAL coefficient-one plane fields
give ell_h(R_h)=γ||F_Rh||². No compatibility condition on the raw
target is assumed.

S5 and actual area Cauchy--Schwarz give the printed positive
normalized divisor. Moreover the specific witness v_a gives
∫b_h^opt v_a=2γ d_h^opt, so the stated u_B,h pays EXACTLY
ell_h(R_h). It is real and has the correct negative sign.
Its normalized coefficient is bounded by
||F_Rh||²/(2d_h^opt e_h)≤e_h/(2d_h^opt)≤3x/p_F².
This proves S6 and retains all current-outer normal and area
factors in v_a. All C_v,j and C_V+ follow from Appendix A's
complete outer inverse and fixed finite profile; this is a
forward price, not a new scalar-inverse definition.

S1 gives ||R_h||Y+/e_h≤L_R. Hence Z_h^tar is exactly compatible
and has relative Y+ norm≤L_Z. Apply P7 with d0=ε e_h and
M≤e_h L_Z; homogeneity gives B=e_h Bhat. This proves S7--S8,
in particular at ε=1/4. This is a qualified raw augmented LINEAR
target at the SAME new family member. It is not a new statement
about old ac6's frozen actual divisor. No physical payer or phase
preparation has yet been executed.

## 8b. A cheaper actual-source quarter control and its finite physical step

For THIS source, the general all-target price is not the best available
certificate. Put c=a(h)/t and D_lin=R_h-t(1-c)V_a(h).
The complete source comparison S1 gives
||D_lin||Y+≤4ξt+(1-c)ξt≤5ξt.
Because e_h≥xt/2 and ξ≤x/128,
||D_lin||X/e_h≤10ξ/x≤5/64.                            (P26a)
The real outer profile u_B,h^src=-(t-a(h))v_a(h) has
L_h(0,u_B,h^src,0)=(t-a(h))V_a(h), the correct sign for
the linear target. Since 1-c≤5/6 and t/e_h≤2/x, its
normalized Cj cost is at most(5/(3x))C_v,j. The inner
and phase profiles are identically zero. This proves S9.
It is an approximate raw-target control; it does not separately
enforce the exact optical scalar equality. Its full observation
error already includes the optical mismatch.

To realize the cancelling sign physically, increase the outer
reference parameter by u=t-a(h)>0. The actual current normal
velocity for this reference direction is v_a(h), so this is the
ordinary profile -u_B,h^src. The new outer body is exactly B_t.
No actual body or field is reinitialized.

There is no new geometry selection. Appendix A gives
a(h)/t≥1/6, ||a(h)f||C6<rB/256 and a(h)||f||C0<δ/256.
Therefore the entire interval from a(h) to t satisfies
||t f||C6<6rB/256<rB/4 and t||f||C0<6δ/256.
It stays in the same paid complete outer ball, with
gap>δ(1-6/256)>31δ/32 and the original positive outer reach.
D_h, its field, q chart, every channel and all roots are unchanged.
Strict nesting persists throughout. The outer body is an ambient
image of B0, so its CB properties persist. For the connected shell,
use an auxiliary normal extension supported in an outer collar of
width less than δ/2 and hence disjoint from D_h; the height is less
than6δ/256, so this gives an isotopy of the shell. If this common-shell
representative is included among the requested map costs, enlarge
C_j by its finite cutoff factors δ^(-i), i≤j. These add no h loss.

Along λ∈[0,1], Taylor's exact remainder gives
R_(a+λu)=(1-λ)R_h+λD_lin+N_λ,
||N_λ||Y+≤M λ²u².
The original R6 selection already imposed Mt≤ξ. Hence
||N_λ||X/e_h≤2ξλ²/x≤λ²/64, and
||R_(a+λu)||X/e_h
 ≤1-λ+(5/64)λ+(1/64)λ²≤1.                            (P26b)
There is no preliminary residual increase. For the endpoint use
the sharper original source identity directly:
R_t=R0,h-tV0+N_t, ||R0,h-tV0||Y+≤3ξt,
||N_t||Y+≤Mt²≤ξt.
Thus ||R_t||X/e_h≤4ξt/(xt/2)≤1/16.                  (P26c)

Every fixed complete outer geometry/PDE cost was already bounded
by C_j times the reference parameter variation in Appendix A.
The new segment costs C_j u≤(5C_j/(3x))e_h, and the complete
old-prefix-plus-new-segment costs C_jt≤(2C_j/x)e_h.
All ordinary inverse-map, area/normal and regraph factors are in
these C_j. The full inner inverse remains in the pair, with zero
executed inner perturbation; it is not claimed uniform.

This is a specific finite ordinary net step. It requires neither
the phase profiles of P7 nor their normalization/compensator budget.
Those costs are still stated below for consumers choosing the
general augmented route. At B_t the leading tV0 term has been
cancelled; the remaining signed source and nonlinear remainder
need a NEW eligibility test. Their relative angle, optical moment
and source-specific price are not inherited from the old state.
No repeated return, positive endpoint residual, or exact pair
is concluded from the upper estimate P26c.

## 9. Useful amplitude, normalization, and all uncompensated costs

For a proposed macro fraction 0<ϑ0≤1, fixed independently of h,
apply ordinary heights -ϑ0 u_D,h and -ϑ0 u_B,h, and choose the
phase sign giving minus ϑ0 times the effective phase slot. Then
the linear error from S7 is ϑ0 e_h/4. To obtain a physical
residual≤(1-ϑ0/2)e_h requires the remaining physical errors to
sum to at mostϑ0 e_h/4 on that same instance. Positive ϑ0
selected only after all tiny reserves is not called fixed useful.

Choose K≥1 bounding ||r_h||H4/e_h from S8 and put
r_unit=r_h/(e_h K). Its H⁴ norm≤1, but its higher seminorms are
the actual S8 bounds divided by K. Tensor inversion on the
annulus uses exactly the formulas of native91 P1--P3:
J^flat=R²dθ, dS=μ_h R dR dθ,
w0=χ² μ_h^-1∂θ, K0J=w0,
div(L_r J)=r.
The radial integral for the zero-mean part and the periodic
angular primitive for its radial integral preserve compact
support and use the actual μ_h. Their finite differentiation
bounds, |J| lower bound, and tensor-basis/square-root margins
are uniform in h by P3. Let λ_car≥1 be the positive-tensor
enlargement for r_unit. It depends on those design constants
and its C0 norm; no normalization is dropped.

The physical amplitude is
ε_ph=ϑ0 e_h K, t_car=sqrt(ε_ph N).
For the separately chosen sign realizing the desired residual
phase, use the ONE normal graph
ρ=t_car h_N+(t_car²/2)g_N,
g_N=H h_N²+2h_N Re[Λ_Dh(q_h h_N)/q_h].
This is the full actual DtN compensator, with every mixed carrier.
All supports are in the protected annulus. P11 supplies its
local full DtN constants, P12--P13 the unretuned C³ Taylor ball.

Here is the finite, prescribed-amplitude comparison, obtained
without claiming a Gevrey first-jet rate. Native91 P6--P8 gives
the full weak quadratic error C2 λ_car ε_ph/N and remainder
C3 λ_car^(3/2) ε_ph^(3/2)N^(13/2), provided
sqrt(λ_car ε_ph)N^(7/2)≤c_T and the graph lies in the paid ball.
Those identities are for the full compensated graph before
specializing to the native sequence. For the master X norm, apply
the native finite-phase testing calculation to the complete kernels
of P4 and their observer/angular derivatives through two, then
integrate on the fixed compact observer sets. Their source C8
bounds are uniform. This directly pays the observation conversion;
no h-dependent global complex-wall norm is substituted. The first physical jet is
NOT cancelled; integration by parts using the actual complete
source kernels gives, for each FIXED L,
m_N:=max_sign ||-Obs E_Dh(q_h h_N)||X
 ≤C_L sqrt(λ_car) N^-L.
Thus the three actual absolute errors have sufficient bounds
E1=C_L sqrt(λ_car ε_ph) N^(1/2-L),
E2=C2 λ_car ε_ph/N,
E3=C3 λ_car^(3/2)ε_ph^(3/2)N^(13/2).                  (P27)
The constants consume the displayed higher seminorms of r_unit,
the finite phases, actual kernel derivatives and all area factors.
Uniformity in h follows from P3--P4, not from a global inverse.
The native choice ε_N=m_N is only a special positive sequence;
it is not identified with ε_ph.

Allocating ηϑ0 e_h to each error, at the SAME N, requires
C_L sqrt(λ_car) K ε_ph^-1/2 N^(1/2-L)≤η,
N≥C2 λ_car K/η,
ϑ0 e_h C3² λ_car³ K³ N^13≤η².                        (P28)
In particular this sufficient certificate can hold only if
ϑ0 e_h C3² C2^13 λ_car^16 K^16≤η^15.                 (P29)
The independent Taylor test also gives
ϑ0 e_h C2^7 λ_car^8 K^8≤c_T² η^7.
These are restrictions on these displayed sufficient estimates,
not lower bounds for arbitrary physical controls. Since no
Gevrey profile ball has been proved, a logarithmic frequency
prescription or same-order width reentry cannot be inserted.

Every fixed physical geometry order has the explicit allowance
P_j=C_j[sqrt(λ_car ε_ph)N^(j+1/2)
                         +λ_car ε_ph N^(j+4)].        (P30)
Let O_j be the sum of the actual ordinary inner/outer extension
seminorms after multiplying their S6/S8 profiles byϑ0. Then
O_j≤ϑ0 e_h E_j^ord D_j, with D_j those complete normalized
profile bounds and E_j^ord the fixed collar-extension constants.
The complete composition must also pay the ordinary square and
phase/ordinary mixed Taylor terms, bounded on the proven local
balls by C_mix(O_1²+O_1 P_1), plus actual normal, area,
reference-graph and parameterization differences. Full residual
norms are taken in the fixed exterior X, so there is no inward
moving-observer substitution.

At each order a sufficient cumulative geometry payment is the
actual extension/regraph composition polynomial applied to
O_i+P_i for i≤j; the old prefix cost C_prefix,j |a(h)| is
added, not reset. Reach, support, actual-q image and gap reserve
tests must all hold. A local exposed collar can have positive
radius independent of h because the mouths are untouched.
No claim is made that an arbitrary whole-wall displacement has
this radius. First renewed-target qualification and a summed
infinite sequence are additional unproved obligations.

## 10. What varying h and the finite grid can and cannot pay

Fix δ and the outer f. The native source geometry yields a
common starting cap ball of radius r_start=c_δ s^9/k and fixed
outer housing collar radius r_*>0. One can improve a common
tiny-radius chain as follows: at its current radius move the
ball outward a bounded number of steps until its center is
far enough from the housing, then double the radius. The smooth
fixed torus collar ensures all enclosing four-balls remain
in actual G_C. Repeat to r_*, then use fixed finite paths and
a fixed cover of S47. There is an integer q0 independent of s
such that this SPECIFIC construction has
log2(r_*/r_start)≤J_var
 ≤q0 log2(r_*/r_start)+C_δ.                            (P31)
The first local crossing and fixed target cover add fixed steps.
The resulting exponent obeys
c_δ s^-9≤1/β_var≤C_δ s^(-9q0).
All trace, radius-comparison and cover factors remain in C_Q.

For an explicit upper certificate one may majorize C_Q L_Z,
C_mol,4 and C_emb by one. At ε=1/4 this certificate has
Bhat≥8^(1/β_var-1), hence log Bhat≥c_δ s^-9 for small s.
Since e_h≥xδs²/2, its sufficient ordinary-size envelope
ϑ0 e_h C_emb C_mol,4 Bhat is not within any fixed
exposed radius for all fine grids. P29 is still more restrictive
if this envelope is used to pay the phase norm. Smoothing brings
additional σ^-j factors rather than removing this loss.

The ordinary construction P26a--P26c already gives a much smaller
ACTUAL-source price at the present state. The above grid comparison is
a calculation about THIS general all-target certificate.
It is not a necessary cost of the actual source and is not a
nonreachability proof. Some finite intermediate design might pass,
or a source-adapted construction might avoid the general Cauchy
exponent. No finite design comparison for the general phase implementation is
evaluated here. The separate ordinary step has the complete bounds above.
What is resolved at AUTHOR scope is the h question: none of the
constants actually used in S4--S8 needs exp(μ_ch/h) or a thin-neck
chain. For the general augmented route the remaining payment is its
finite-design normalized profile and P27--P30 useful-amplitude/geometry
intersection. For the cheaper actual ordinary route the next unpaid
arrow is eligibility and price of the NEW signed residual at B_t.
Neither gap is explained by an unrestricted interior inverse bound.

This concludes the single proposed R7 result. Its complete whole
proof, including Appendix A and the cost/source ledgers, remains
unverified and must be independently reviewed as one object.
