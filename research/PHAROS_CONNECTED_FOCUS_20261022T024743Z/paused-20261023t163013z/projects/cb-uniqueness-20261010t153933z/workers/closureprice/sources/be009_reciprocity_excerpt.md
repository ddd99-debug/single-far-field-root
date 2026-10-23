# Complete author proof attempt

execution_backend: PHAROS. stage11r2b, round32.
**AUTHOR_UNVERIFIED.** Definitions and quantifiers are in S.md. All
arguments below belong to this one candidate, not to separately
accepted lemmas. No gate is authorized in this task.

## 1. The actual target domain and its fixed observation norm

The meridional section of B is a disk of radius a=8/k centered at
(R0,0), R0=32/k, separated from the rotation axis. This gives a bounded
connected solid torus with analytic embedded boundary. Its complement
is connected: the complement of that disk in the meridional half-plane
is connected to infinity, and rotation joins its meridional copies.
The same statements hold for C with radius b=a-δ.

The only external analytic-boundary input is the following scalar
specialization of Morrey's boundary regularity theorem: a C∞ solution
of a second-order uniformly elliptic linear equation with real analytic
coefficients and real analytic Dirichlet data on an analytic boundary
piece is real analytic through that piece. The result is grounded by
Ma, Qian, Wu, Zhang, *Symmetry of hypersurfaces with symmetric boundary*,
arXiv:2211.06836v2, Theorem 4.6 and its Definitions 4.4–4.5; its primary
linear proof is Morrey, *Multiple Integrals in the Calculus of
Variations*, §6.6, particularly (6.6.24)–(6.6.40).

Here one applies it separately to Re U_B and Im U_B. Smooth up-to-wall
regularity is the complete exterior Dirichlet regularity in native
edce6d1507222d53, part 1. The operator -Δ-k² has positive principal
symbol |ξ|², unchanged in definiteness by analytic flattening. The
boundary value is the analytic function zero. The scalar Dirichlet
complementing condition follows directly: the decaying principal
half-space mode c exp(-|ξ|t) with zero boundary trace has c=0. In
Morrey's proof the localized tangential estimates (6.6.28)–(6.6.32)
give factorial derivative bounds; solving the elliptic equation for
the highest normal derivative and the induction (6.6.36)–(6.6.40)
give the same bounds for all normal derivatives. The convergent Taylor
series is the extension, and the equation continues by analyticity.
This invocation is qualitative; it supplies no numerical collar width.

Compactness of ∂B gives a finite covering and a common ε_B>0. Shrink
the boundary neighborhoods to tubular charts. Intersections can be
taken to meet the exterior side; there both local extensions equal
U_B. Analytic uniqueness glues the extensions in their overlaps. Thus
there is one single-valued W on G_B together with the full inward
collar of width ε_B. The chosen δ is less than ε_B/2. The part of
G_C not already in G_B is exactly that thin toroidal layer. Therefore
W is defined on **all** G_C. No continuation into K0 or the other
deep material of C is used anywhere in this proof.

The coordinates on Ω are

 X(θ,φ,t)=((R0+(a-t)cosθ)cosφ,
          (R0+(a-t)cosθ)sinφ,(a-t)sinθ),  0<t<δ.

They are orthogonal, |X_t|=1, and their volume factor is
J_t=(a-t)(R0+(a-t)cosθ). Since δ<1/k,

 J_min/J_max ≥ ((a-δ)(R0-a))/(a(R0+a)) ≥21/40.

Applying the one-dimensional Dirichlet inequality to t-slices of
smooth compactly supported u, then using H¹_0 density, gives

 ∫_Ω|∇u|² ≥ (21/40)π²δ^-2 ∫_Ω|u|² > k²∫_Ω|u|².          (1.1)

Tangential energy has only been dropped as a nonnegative term; no
angular mode is omitted. This proves nonresonance of the full layer.

Let P=P_C and V=U_C. Exterior uniqueness implies W=V+Pg, g=W|Γ_C,
because W-V is outgoing and has trace g. The actual source/radiation
normalizations are those of native edce6d1507222d53, part 1. Here is
a construction of the required fixed analytic kernel bounds that
does not use a spherical expansion of this housing. Let
Φ_k(z)=exp(ik sqrt(z·z))/(4π sqrt(z·z)), with the positive real square
root on positive real arguments. For real x off C, the Dirichlet
Green function, as a function of y, is

 G_C(x,y)=Φ_k(x-y)-E_C[Φ_k(x-·)|Γ_C](y),
 P_y(x)=∂_{ν_C,y}G_C(x,y).                                 (1.2)

The full fixed exterior solver E_C is bounded in the usual Sobolev
Dirichlet spaces, by the fixed outgoing inverse and boundary elliptic
estimates; an elementary construction of that inverse is also given
in §4 below. The sign in (1.2) follows from (Δ+k²)Φ_k=-δ and the
normal pointing from material into exterior. Green's formula then
gives Pf=∫_ΓC P_y f(y)dS_y.

The real K is at distance at least 3δ/4 from Γ_C. For z within a
sufficiently small fixed complex neighborhood of K, and y in Γ_C,
Re((z-y)·(z-y))>0 uniformly. The above square-root branch, Φ_k(z-y),
and all required y derivatives are holomorphic in z and bounded.
Apply the fixed linear solver and its DtN to this boundary function:

 P_y(z)=∂_{ν_y}Φ_k(z-y)-Λ_C[Φ_k(z-·)|Γ_C](y).               (1.3)

For a fixed sufficiently high Sobolev index, its trace estimates and
Sobolev embedding bound the right side and one tangential y derivative
uniformly. A bounded complex-linear map preserves Banach-valued
holomorphy, so this constructs the single-valued holomorphic extension,
not merely a real-analytic germ. Choose η with the same bounds on
O_{2η}. Define finite constants

 K_X,0=sup_y ||P_y||_X,
 K_X,1=sup_y ||∇_ΓC,y P_y||_X.                             (1.4)

The same fixed exterior solution followed by its complete far-field
map gives y→P_y^∞ in C¹(Γ_C;C⁰(S²)). One direct way to see the
uniform angular bound is to use Green's formula on one fixed outer
sphere, where the far-field kernel is an exponential exp(-ikθ·x)
and its normal derivative. The traces there are smooth in y, and
the sphere is compact. No angular truncation occurs. Put

 K_Y,j=max(K_X,j,4π K_∞,j),  j=0,1,

where K_∞,j are these complete far-field bounds. Thus P maps finite
trace measures into Y, and its kernel is Lipschitz in the source point
for that norm. As V=p-P(p|Γ_C), it has the same fixed holomorphic
extension. So does W=V+Pg. This proves the observation-domain and
bounded-norm assertions before any m or h is selected.

On a smaller fixed complex tube, Cauchy's formula additionally
controls every fixed real derivative on the entire real collar and
on ∂B by its X norm. The width and constants are fixed housing data.
They are not radii of analytic continuation through the drilled wall.

## 2. Actual three-profile data, real Gram and passive compatibility

Both W and V are invariant under rotations about the d-axis: rotating
their complete problems leaves B or C and p unchanged, and uniqueness
identifies the rotated fields. In particular g is axisymmetric.

Suppose Re g and Im g were linearly dependent over R. There would be
a phase χ for which Im(e^-iχ g)=0. That imaginary part of W has zero
trace on both walls of Ω. Equation (1.1) makes it zero in Ω, and
unique continuation on the connected G_C makes it zero in G_B. But
along x=td its imaginary part is sin(kt-χ)+O(t^-1). Taking a sequence
on which the sine equals one is a contradiction. This includes the
possibility g=0. Thus f1=Re g and f2=Im g are independent.

Choose the third real profile

 f3(y)=y1/sqrt(y1²+y2²) on Γ_C.

It is smooth, analytic, nonzero and has azimuthal modes ±1, whereas
f1,f2 have azimuthal mode zero. They are real-linearly independent.
Set H_j^0=Pf_j, F_j^0=(Pf_j)^∞, G^0=(F^0)*F^0, and
b_j^0=4πF_j^0(-d). Complex field spaces use the Hermitian L² far-field
inner product; all finite matrix norms below are operator norms.

The Gram is real symmetric on **any** fixed real housing for real
profiles. To prove this here, exterior reciprocity gives
∫f_i Λ_C f_j=∫f_j Λ_C f_i, with bilinear duality. The complete
conjugated Green identity gives

 ∫_ΓC(f_i Λ_C f_j-f_j conjugate(Λ_C f_i))
                    =2ik∫_S² conjugate(F_i^0)F_j^0.

Its left side is twice i times the real number
Im∫f_iΛ_Cf_j. Thus every entry of G^0 is real. Far-field vanishing
for P(∑z_j f_j) forces that entire outgoing field to vanish by Rellich
and its trace to vanish. Real independence implies complex independence
by taking real and imaginary parts, so G^0 is positive definite.
Rotational covariance moreover makes G^0_13=G^0_23=0. Define

 g_*=min(det(G^0_[1,2])/tr(G^0_[1,2]),G^0_33)>0,
 c0=(1,i,0)^T,     E0=c0*G^0c0=G^0_11+G^0_22>0.           (2.1)

These are actual fixed positive numbers, independent of quadrature;
no favorable lower bound over targets or frequencies is asserted.

The linked original-plane load is

 4π(Pf)^∞(-d)=∫_ΓC f ∂_{ν_C}V dS                         (2.2)

for real or complex f. For example, subtract the bilinear exterior
Green identities for Pf and p-P(p|Γ_C); the pure outgoing-outgoing
Wronskian at infinity vanishes and the plane/outgoing Wronskian is
4π(Pf)^∞(-d) with the ordinary far-field convention. Equivalently
evaluate that Wronskian on the outer sphere using the complete plane
and outgoing spherical expansions. This is the same fixed original
p, not a separately chosen port illumination.

The imaginary energy of W in Ω vanishes; W=0 on ∂B and its trace on
Γ_C is g. With the material-to-exterior normal this says
Im∫_ΓC conjugate(g)∂_{ν_C}W=0. Since W=V+Pg and the full outgoing
flux is Im∫conjugate(g)Λ_Cg=k||(Pg)^∞||², (2.2) gives

 Im(c0*b^0)+k c0*G^0c0=0.                                (2.3)

All terms use the same g, actual V and exterior P. The thin-layer
nonresonance proved the independent phases; the optical identity
itself follows from the actual layer field, including every mode.



