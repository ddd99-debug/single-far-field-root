started_at_utc: 2026-10-22T06:38:30.154439+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a16255-2b9c-7a43-9112-e34ee457cd2d
--------
user
Run_id: 20261022T063830Z_9024d680f972. Statement: # Same-body toroidal physical approximation and actual conormal zeros

Worker stage11r2b, continuation round32, 2026-10-22.
execution_backend: PHAROS. **AUTHOR_UNVERIFIED.** This is one complete
author proposition. No fact_submit, gate, independent acceptance, or
original equal-far-field pair is claimed.

## Objects fixed before the accuracy is chosen

Fix k>0 and d in S², and retain the sole incident field
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3), e3=d. A legal CB material is a nonempty bounded open set
with path-connected material, connected compact embedded one-sided C∞
complete boundary, and connected own exterior. Write U_D=p+s_D for its
actual sound-soft total field. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

In these coordinates put ρ(x)=sqrt(x1²+x2²), R0=32/k, a=8/k, and

    B={(ρ-R0)²+x3²<a²},        x0=R0 e1.

The actual field U_B has a positive complete inward analytic collar;
fix one width ε_B>0, reduced below the tubular radius of ∂B. Fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and

    C={(ρ-R0)²+x3²<b²},        Ω=B\closure(C).

The complete continuation W of U_B is defined on all of
G_C=R³\closure(C). It is not assumed to extend through the deep
material of C. Set Γ_C=∂C, V=U_C, and g=W|Γ_C. Let P_C be the full
outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
P_y(x), so W=V+P_Cg. For outgoing v, v^∞ denotes its ordinary far field,
namely its FF4 coefficient divided by 4π.

Fix the complete real collar

    K={x:dist(x,∂B)≤δ/4}.

Before choosing any quadrature, choose η>0 so that the full Poisson
kernel and V extend boundedly and single-valuedly to the complex
2η-neighborhood of K, including one source tangential derivative.
The proof constructs such an η from the fixed separation from Γ_C.
Put O_η={z in C³:dist(z,K)<η} and X=H∞(O_η), with sup norm.
For an outgoing v put

    ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)).

Differences of total fields are outgoing and are measured in Y.
For a complex function of two real chart variables, the C¹ norm below
is the maximum of its sup norm and the sup of the Euclidean operator
norm of its real derivative.
All of B,C,δ,K,η,X and the original k,d,p are fixed as the requested
accuracy changes. In particular this norm contains a fixed positive
complex neighborhood of the entire real observation collar.

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). This closed reference cavity fits inside C
with more than 2/k clearance. Its complete k² Dirichlet kernel is
three dimensional, with real L²(K0)-orthonormal basis

    φ_j(x0+rω)=N j1(kr)Y_j(ω),
    Y_j(ω)=sqrt(3/(4π)) ω_j,  j=1,2,3,
    q0=N k j1'(z1)<0.

Here q0 is a cavity normalization constant, not the actual material
conormal. Each φ_j is extended by zero outside K0.

## Candidate proposition

For every ε>0 there is a finite physical channel design and h_ε>0 such
that, for every 0<h<h_ε, one and the same actual legal CB material D_h
has all the following properties.

1. **Physical complete approximation.** closure(D_h) is contained in B,
   dist(closure(D_h),∂B)≥δ, and B\closure(D_h) is connected. The
   complete original-plane field satisfies

       ||U_Dh-W||_Y<ε.                                      (S1)

   Thus the entire wall residual is small, as is the full complex
   FF4 difference F_Dh-F_B. This is not a free-density or finite-mode
   approximation. B is a fixed genus-one observer, outside the known
   spherical/ellipsoidal graph classes used by c9/536/c20.

2. **Only one degree-one cavity and its required finite routes.**
   Choose finite distinct inner directions ξ_p and physical outer
   points y_p in Γ_C. In z=kx coordinates join kx0+z1ξ_p to ky_p
   by disjoint smooth embedded curves of lengths ℓ_p, straight and
   normal near both ends, with interiors in k(C\closure(K0)). Drill radii

       r_p(h)=ℓ_p h(1+β_p h)

   in dimensionless coordinates, round the corners at dimensionless
   width h²/100, and use only six protected real cavity-wall controls
   u in R⁶. Their actual root u_h is O(h³). The complete boundary has
   genus m when there are m routes. Every channel is present with
   positive radius and the full complement is retained.

3. **Actual rank-two zeros on this D_h.** Put

       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),

   where ν_Dh points from material into its own fluid and μ² is the
   first Dirichlet eigenvalue of the unit disk. The design protects
   two spherical patches about x0±R e3 from every mouth and tuning
   support. There are r_m in (0,1/4) and ρ_m in (1/2,3/2), independent
   of h at this finite design, such that in the charts

       Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤2r_m,
       a_m=-q0 ρ_m sqrt(3/(4π))>0,

   one has

       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)

   For h small enough that the error in (S2) is ≤a_m r_m/16,
   each chart contains exactly one zero in |s|≤r_m, located in
   |s|<r_m/4. Its real derivative has smallest singular value
   at least a_m/(2t_h) in s coordinates. On the annulus
   r_m/2≤|s|≤r_m,

       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
       ∂_θ arg q_h(Ψ_±(r cosθ,r sinθ))≥1/2.                (S3)

   The second formula means the derivative of a local argument;
   its integral around a circle is 2π. No global single-valued angle
   on an annulus is asserted. These are actual U_Dh zeros and phase
   margins, not zeros transferred from the different π/k body of 710.

4. **The quantitative information actually supplied.** For the fixed
   finite design there are positive constants c_m,C_m,h_geo,m and a
   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
   aperture traces. There are nonnegative error functions E_m(h)→0
   and e_c,m(h)→0, and a nonnegative quadrature bias Q_m that can
   first be made arbitrarily small, such that

       ||U_Dh-W||_Y≤Q_m+E_m(h),
       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)

   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
   at least c_m h/k, the rounding scale is h²/(100k), and a complete
   normal tubular radius of ∂D_h is at least c_m h²/k. The outer
   gap is at least δ, and the protected chart radius is Rr_m.
   To obtain (S1)–(S3), first choose Q_m<ε/2, then choose the same
   positive h to satisfy E_m(h)<ε/2, the right side of (S4) less
   than a_m r_m/16, and h<h_geo,m. These finitely many eventual
   conditions have a common positive interval.

No rate for e_mass,m relative to h² is claimed. The finite design,
its route clearances, β bounds, six-control inverse, r_m and constants
may depend on ε. There is no uniform residual/reach, residual/safe-step,
M/real-wall-residual, or changing-body physical-response budget. In
particular this proposition does not authorize a zero-wall iteration,
assert a second exact zero wall, or establish a distinct original CB pair.

## Proof status and provenance

P.md is the complete proof attempt. All new claims are internal to that
one object and are not promoted to verified predecessors. The fixed
outgoing source conventions cite native edce6d1507222d53, part 1.
The n35 target-adapted construction and n36 collar analysis are credited
as author methods and reconstructed, including the receiver conjugation
correction. The actual one-port zeros of native 710f3a7e2925744b are
not an input to (S2). The accepted uniqueness classes are used only to
state their topological nonapplicability, never to infer existence of a
counterpair. External boundary analyticity and its precise reading scope
are recorded in SOURCE_READINGS.md.
. Proof:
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

## 3. Finite target-adapted geometry with protected zero patches

Write f=(f1,f2,f3), and consider the kernel (P_y,4πP_y^∞) into Y.
Partition the compact smooth Γ_C into finitely many positive-area
measurable cells of geodesic diameter at most τ, with boundaries of
area zero and distinct sample points y_p. A finite coordinate atlas
and subdivision of coordinate rectangles provide such a partition.
Set v_p=∫_(cell p) f dS. The induced operator norm from C³ to Y
obeys

 ||∑_p P_(y_p)v_p^T-H^0|| ≤K_Y,1 τ∫_ΓC|f|_2dS.           (3.1)

Here and below the far-field component is included in the notation.
Perturb each v_p to a real r_p with arbitrarily small total
∑|r_p-v_p|, so that it is nonzero, all directions ξ_p=r_p/|r_p|
are distinct, and no ξ_p equals ±e3. At each successive choice only
finitely many rays and two fixed lines are forbidden, so their
complement meets every open ball. The additional error is at most
K_Y,0∑|r_p-v_p|. Therefore

 H_j^m=∑_p r_(p,j) P_(y_p) → H_j^0                        (3.2)

in the full field/far-field operator norm to any requested accuracy.

For this finite list choose two caps about ±e3 whose closed doubled
charts miss every ξ_p; choose r_m in (0,1/4) still smaller. Choose a
third nonempty open cavity patch whose closure misses those caps and
all the inner endpoints. This will support the six retuning controls.
No fixed lower bound on these patch sizes as m changes is asserted.

The reference ball K0 fits in C. The formula
j1(z)=(sin z-z cos z)/z² puts z1 between π and 3π/2<5. A ball
centered on the core circle with radius z1/k lies in the distance-b
tube about that circle, with at least b-R>2/k margin.
C\closure(K0) is connected. For example, a path in the torus that
meets K0 can be moved onto a small surrounding spherical collar
contained in C; that collar is connected. Its open interior paths
can then be perturbed as needed.

Use dimensionless coordinates z=kx. At each specified endpoint take
a short fixed straight segment normal to its wall, directed through
the material. They can be chosen in disjoint neighborhoods, missing
the protected cavity patches. Connect the remaining segment ends by
polygonal arcs in k(C\closure(K0)). Perturb finitely many vertices in
small open boxes. Intersection of two nonadjacent one-dimensional
segments in three dimensions imposes a proper lower-dimensional
condition. There are finitely many such conditions, and their union
does not fill the vertex box. This selects disjoint embedded arcs,
also avoiding the protected neighborhoods. Smooth their corners at
a sufficiently small fixed scale, preserving the straight ends,
and reparameterize by arclength. Compactness gives positive mutual
clearances, positive distances from unintended walls, and positive
tubular radii. Denote these curves by γ_p and their lengths by ℓ_p.

Let μ² be the disk ground eigenvalue and ψ1 its positive normalized
eigenfunction. On the disk energy trace space E, the sum of the
complete tube and half-space energies is the positive form D0+Λ_H,
where D0=sqrt(-Δ_disk) and Λ_H is the DtN of the zero-extended trace
in a half-space. Define

 f_in=(D0+Λ_H)^-1 1,  A_in=<f_in,ψ1>,
 f_out=(D0+Λ_H)^-1(2μψ1),
 η_cell=A_in∫ f_out=2μ A_in²,  γ=-q0 η_cell/k³.             (3.3)

Section 7 proves A_in>0 and the cell law; hence γ>0. After the
actual finite route lengths are fixed choose

 β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]).                 (3.4)

Every β_p is finite. Fix a compact box about these values. Drill
dimensionless radii ℓ_p h(1+β_p h), positive for all sufficiently
small h uniformly on the box. These are the only channels used.

Here is a full smooth construction. Take material-positive defining
functions G_in=(|z-kx0|²-z1²)/(2z1) and a smooth G_C for the solid
toroidal housing, agreeing near its wall with
[(kb)²-(sqrt((z·e1)²+(z·e2)²)-kR0)²-(z·e3)²]/(2kb).
It is smooth near C, which is
separated from the rotation axis, and can be extended to a smooth
strictly negative function outside a larger toroidal neighborhood.
It has no additional zero. Around each extended γ_p take
G_p=(dist(z,γ_p)²-r_p(h)²)/(2r_p(h)), extending it to a large
strictly positive value outside its fixed tubular neighborhood with
cutoffs in squared distance. The extensions through both walls
prevent an artificial tube cap. Define

 Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0},              (3.5)

where m_s is min convolved with a fixed even nonnegative smooth
product probability density supported in (-s,s) in each coordinate.
Concavity and zero mean give m_s≤min, |m_s-min|≤s. Its partial
derivatives are nonnegative and sum to one; it agrees with the
unique active affine coordinate when the gaps exceed 2s.
Only a wall function and its one tube function can be active at a
corner. The wall gradient has a nonzero axial component in the
straight normal end collar, whereas the tube gradient is transverse.
Their positive convex combination cannot vanish. At a single active
constraint its gradient is nonzero. This proves a smooth embedded
one-sided full wall, with Dhat_h in k(C\closure(K0)).

The unrounded wall is a torus with m disks removed and a sphere with
m disks removed, joined by m annuli. It is connected, with Euler
characteristic (0-m)+(2-m)=2-2m, so genus m. In a corner the two
active defining functions are independent coordinates. Translation
in their (1,1) direction increases min and its mollification at unit
speed; their zero graphs differ by at most h²/100. A cutoff
translation identifies the rounded and cornered surfaces locally,
so this topology is preserved. Every nonempty bounded material
component has boundary, and its adjacent component is locally
constant along a connected one-sided wall. Hence there is exactly
one material component. It is path connected because it is open.
The cavity, all channels, and the connected exterior of C are joined
through positive openings, proving connected own fluid. Inside B
the complete layer Ω is connected and joins those same channels,
so B\closure(D_h) is connected as well.

Choose χ≥0, smooth and positive on a smaller part of the protected
third cavity patch. For a Frobenius-orthonormal basis T_α of Sym_3,
use f_u(ω)=χ(ω)∑_(α=1)^6 u_α Y(ω)^T T_αY(ω). A radial cutoff
near the cavity defines the ambient map

 T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω,

equal to the identity outside that patch collar. Its derivative is
within 1/2 of the identity for small |u|, and the contraction
x=y-(T_u(x)-x) proves global invertibility. It is identity near all
tubes, junctions, Γ_C and both polar charts. The actual body is
D_(h,u)=T_u(k^-1 Dhat_h). These changes preserve every connectedness
condition and closure(D_(h,u))⊂closure(C)⊂B. In particular the outer
gap is at least δ, independently of m and h.

## 4. Complete complementary inverse and real outgoing Schur root

Fix an outer truncation sphere S_T containing the whole torus and
all constructions. All following spaces are subspaces of the one
ambient H¹(B_T), with its usual norm. Put

 V_h={v in H¹(B_T):v=0 a.e. on D_(h,0)},
 ℓ_j(v)=∫_K0 φ_j v,       W_h=∩_(j=1)^3 ker ℓ_j in V_h.

The bilinear pullback form, with **no conjugation**, is

 B_u(v,w)=∫_(B_T)(A_u∇v·∇w-k²J_u v w)
                    -<Λ_T Tr v,Tr w>,
 J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.              (4.1)

Boundary duality in (4.1) is bilinear. Energy tests below explicitly
insert conjugation. Λ_T is the complete outgoing DtN, with every
spherical multiplier k(h_l^(1))'(kT)/h_l^(1)(kT).

We first justify the entire closed-cavity complement. The radial
transform v(r)=r u_l(r) gives -v''+l(l+1)r^-2v=λv on (0,R), with
the regular zero condition at zero and v(R)=0. At l=0 the eigenvalues
are (nπ/R)². The first l=1 zero z1 lies in (π,3π/2); there are no
earlier zeros because sin z-z cos z stays positive up to π and its
first subsequent zero is the first root of tan z=z. It is simple by
the ODE, and its eigenfunction is positive before that zero. The
l≥2 radial form is strictly larger than the l=1 form, due to the
strictly positive potential increment [l(l+1)-2]/r². Higher l=1
radial eigenvalues are strictly larger by the one-dimensional
Dirichlet Sturm problem. The l=0 first eigenvalue is smaller and its
second larger since π<z1<2π. Thus the complete k² kernel is exactly
span{φ1,φ2,φ3}. Compact Dirichlet resolvent gives a bounded inverse
on its full orthogonal complement. No other cavity mode is removed.

For clarity the full exterior inverse requires no interior spectral
assumption on C. The spherical j_l,y_l Wronskian gives nonzero real
Hankel denominators and

 Im[k(h_l^(1))'(kT)/h_l^(1)(kT)]
                         =1/(kT²|h_l^(1)(kT)|²)>0.

The finite Hankel formula

 h_l^(1)(z)=(-i)^(l+1)e^(iz)z^-1
             ∑_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j

gives the multiplier -(l+1)/T+O((l+1)^-1), including fixed z
derivatives. One explicit check factors out the highest inverse
power. The remaining coefficients are (-iz)^a/a! times
∏_(b=0)^(a-1)2(l-b)/(2l-b); their difference from the exponential
series is O(1/l) on fixed compact disks, using the bound Ca²/l for
a≤l/2 and the factorial tail for the other indices. Cauchy's formula
then gives the derivative estimate. Thus Λ_T-Λ_Lap is compact
H^(1/2)→H^(-1/2), where Λ_Lap has multipliers -(l+1)/T.

The real quadratic energy

 Q(v)=∫|∇v|²-<Λ_Lap Tr v,conjugate(Tr v)>

controls ||v||_H1². Otherwise normalized v have vanishing gradient
and outer trace; compact L² convergence gives a constant with zero
trace, hence zero, contradicting normalization. The mass and
outgoing-minus-Laplace terms are compact perturbations. Restrictions
to closed zero-material spaces are therefore Fredholm of index zero.
A homogeneous outgoing zero-wall solution has zero far field by
imaginary energy, vanishes outside S_T by its complete spherical
expansion, and vanishes in its connected own fluid by unique
continuation. This supplies the fixed full exterior inverse for C
and each D_(h,u), consistently with native edce part 1.

At h=0 the zero-material space is the direct sum of H¹_0(K0) and
the exterior-of-C space with zero Γ_C trace up to S_T. Call it V_0;
it is contained in every V_h because smoothing only enlarges fluid.
Any H¹-bounded sequence in V_h has weak limit zero in C\closure(K0):
away from the finite limiting arcs it is eventually zero, and those
arcs have measure zero. Ambient H¹ membership supplies the limiting
zero traces on Γ_C and ∂K0. Moments pass to the weak limit. Hence
weak limits of W_h lie in W_0. The restriction B_0|W_0 is invertible
by the full cavity complement and the complete exterior inverse.

If the W_h inverse norms were unbounded, choose unit approximate
null vectors w_h. Test their equations against every fixed member
of W_0, which belongs to W_h. The weak limit is a null vector in
W_0, and hence zero. Test next against conjugate(w_h), also in W_h.
The compact mass and boundary corrections tend to zero, while Q
controls its unit H¹ norm. This contradiction proves a uniform
W_h'→W_h inverse at this fixed finite design. A form-norm Neumann
series extends it to a fixed small complex u ball. These complex
parameters describe coefficients on a fixed function space, not
physical complex bodies.

Let w_j∈φ_j+W_h be B_u-orthogonal to W_h and put
Z_ij=B_u(w_i,w_j). At u=0 integration by parts in K0 gives
B_0(φ_j,t)=∫_(∂K0) q0 Y_j t. The supported aperture caps have total
area O(h²). The fixed-sphere H¹→H^(1/2)→L⁴ trace bound yields a
dual norm O(h^(3/2)). Thus the full inverse gives

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|),
 ||Z(h,0)||≤Ch³.                                         (4.2)

The second inequality follows by orthogonality and a second cap
trace bound on w_j-φ_j. In particular (4.2) is O(h^(3/2)) on the
complex ball |u|≤c h².

Derivatives of the lifts have zero moments, so differentiating
their equations gives exactly

 D_u Z_ij[v]=(D_u B_u[v])(w_i,w_j).                        (4.3)

Second derivatives on a fixed small ball are uniformly bounded.
For two cavity eigenfunctions, the variation integrand is the
divergence of
V(∇φ_i·∇φ_j-k²φ_iφ_j)-(V·∇φ_i)∇φ_j-(V·∇φ_j)∇φ_i.
Its boundary flux is -(V·n_K0)∂_nφ_i∂_nφ_j. Replacing the lifts
by φ_i,φ_j in (4.3) costs O(h^(3/2)). Hence the six-coordinate
real derivative at zero tends to

 u↦-R³q0²∫_S² f_u Y Y^T.                                 (4.4)

This is invertible onto Sym_3: its matrix in the basis T_α is the
negative constant -R³q0² times the Gram of the six functions
Y^TT_αY in L²(χdω). A quadratic form zero on an open spherical
patch is zero on the whole sphere by analyticity, and its values
on the coordinate axes and their pairwise sums determine all its
coefficients. That Gram is positive definite.

For every bounded real symmetric target A the contraction

 u↦L_h^-1(t_h²A-Re Z(h,0)-R_h(u)),
 L_h=D_u Re Z(h,0),  ||R_h(u)||≤C|u|²,

maps a ball |u|≤C_Ah³ into itself and contracts there for all small
h. The inverse of L_h is uniformly bounded at the fixed design,
and t_h²=o(h³). Therefore there is the same actual real root

 Re Z(h,u_h(A))=t_h²A,       |u_h(A)|≤C_Ah³.               (4.5)

This tunes the opened outgoing problem, not a second closed-cavity
eigenvalue equation. Its ball is contained in |u|≤c h² for small h.

## 5. Exact source, original load, full radiation and background

The three moments give the direct decomposition
v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,

 B_u(w_j,v)=∑_i Z_ij ℓ_i(v).

For real u write w_j^phys=w_j∘T_u^-1 and
σ_j=(φ_j/J_u)∘T_u^-1. The exact volume-forcing equation is

 -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)

This is not discarded when a lift is used outside the cavity. Let
v_h∈W_h solve B_u(v_h,t)=L_p(t), t∈W_h, where

 L_p(t)=<∂_r p-Λ_Tp,Tr t>.

The actual full total field and its coefficient vector satisfy

 U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
 (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)

where F_h has the ordinary far-field columns of the lifts. The last
equality is the complete plane/outgoing Wronskian on S_T. It is
evaluated outside the entire source and material. The complementary
field retains the opposite forcing
-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
exactly in U_D. This explains both physical homogeneity and the
linked original load without prescribing any individual port load.

The bilinear form is symmetric, hence Z^T=Z. For z∈C³, the field
∑z_jw_j has moment vector z. Insert its complex conjugate in its
form equation and take imaginary energy at S_T. The radiation
term is k||F_hz||², with every angular component present. It follows
that

 (Z-Z*)/(2i)=-kF_h*F_h.

Because Z^T=Z, its Hermitian imaginary part is its entrywise imaginary
part, a real symmetric matrix. Consequently

 G_h=F_h*F_h is real symmetric,
 Z=Re Z-ikG_h.                                           (5.3)

All cross terms are retained. A real symmetric A and positive G give
||(A-ikG)^-1||≤1/(kλ_minG), by taking the imaginary part of the
Hermitian pairing. This is an operator-norm statement.

Extend V=U_C by zero into C. It belongs to W_0⊂W_h and T_u is
identity on its nonzero support. Its complementary residual is
the complete outer-aperture trace functional ∫_ΓC(∂_νV)t. The fixed
smooth torus H¹→L⁴ trace estimate and cap area O(h²) give dual
norm O(h^(3/2)). The full complementary inverse thus implies

 ||v_h^phys-V||_H1≤Ch^(3/2),
 ||Tr_ΓC v_h^phys||_L1≤Ch³.                               (5.4)

The second bound uses Hölder on the full aperture trace and the
same ambient H¹ estimate; V has zero Γ_C trace. Outside C the
difference is exactly P applied to that trace. Equations (1.4)
therefore give ||v_h^phys-V||_Y≤C K_Y,0 h³. In particular the full
background, not just three coefficients, is controlled.

## 6. Complete receiver energy and curved relative transmission

Work in dimensionless coordinates, where the tube equation is
(Δ_z+1)w=0. Constants may depend on k and the fixed finite routing.
For this section r_p=ℓ_ph(1+β_ph). Fix M>4 and cut tube p at
s=M r_p and s=ℓ_p-M r_p in its fixed straight end collars. One
receiver consists of **all** outer stubs, all rounded outer mouths,
and the entire exterior of C up to S_T. It is not a collection of
independent terminal impedances.

The receiver energy is explicitly **sesquilinear**, linear in its
first argument:

 a_rec^E(v,w)=∫_rec(∇v·∇conjugate(w)-v conjugate(w))
          -<Λ_dim Tr v,conjugate(Tr w)>.                  (6.1)

Λ_dim is the dimensionless complete outgoing DtN on the truncation
sphere. This is B_rec(v,conjugate(w)), not B_rec(v,w). The bilinear
Schur convention in (4.1) is not used for a quadratic energy.
There is no artificial cut boundary term in (6.1).

For every homogeneous outgoing receiver solution, with arbitrary
admissible complex traces on its artificial cuts and zero material
trace, one has for all sufficiently small h

 Re a_rec^E(w,w)≥c||w||_H1(rec)².                         (6.2)

Here is the full compactness proof in the toroidal receiver. Reflect
across each straight cut into a further strip of length r_p and
cut off in a second strip. Transverse Poincare bounds the cutoff
cost r_p^-2||w||² by its transverse energy, giving a uniform ambient
H¹ extension, zero beyond those strips inside C. If (6.2) failed,
normalize receiver solutions to H¹ norm one and pass to a weak
ambient limit. It has zero trace on Γ_C away from the finitely
many mouth points, and is zero in the interior of C. It solves the
homogeneous outgoing exterior problem away from those points.
For a point, a cutoff in a ball of radius s has gradient-square
integral O(s); use such cutoffs on smooth tests and then H¹ density
to remove every point from the weak equation. Thus the limit is
a zero-wall outgoing solution on all G_C, and is zero by §4.
Compact mass and outgoing-minus-Laplace boundary terms then tend
to zero. The positive gradient plus Laplace outer energy controls
the receiver H¹ norm: it controls the ambient extension by §4,
and the extension gradient costs at most a fixed multiple of the
receiver gradient by the strip estimate. This contradicts the
normalized unit norm and proves (6.2).

This explicit conjugation is the repair required by the complete
n35 reader. Without it, replacing w by iw reverses a bilinear
quadratic form and makes a positive inequality impossible. Nothing
in the argument restricts physical cut data to real values.

For the three lifts, |u|≤ch², the inlet flux magnitudes are O(h³).
Indeed φ_j=0 outside the cavity and (4.2) bounds the field there
by Ch^(3/2) in H¹. Rescale a straight inlet strip by r_p and values
by r_p. Transverse Poincare bounds the full scaled H¹ norm. Local
homogeneous elliptic estimates up to the smooth zero side wall
bound the value/conormal pairing on a smaller strip, which scales
back as r_p³. This uses all transverse modes. The physical
coefficients are Euclidean on these strips even for complex u,
because the controls are supported away from every channel.

Put

 B_h=μ/h-C_*,  b_(p,h)=B_h/(ℓ_p-2Mr_p),
 wgt_p(s)=exp(b_(p,h)(s-Mr_p)).

All weights equal one at the inlet cuts and equal exp(B_h) at
the receiver. Choose the fixed C_* sufficiently large, depending
on the finite curves, M and the compact β box, that

 b_(p,h)=μ/r_p-O(1),       μ/r_p-b_(p,h)≥c_*>0.            (6.3)

The positive deficit c_* can dominate the fixed curvature bounds.
Use a relatively parallel normal frame E_i along each γ_p, defined
by E_i'=-(γ_p''·E_i)γ_p'. Differentiation verifies its orthonormality.
The disk section is rotation invariant, and the exact tube metric is
diag(g_p²,r_p²,r_p²), g_p=1-r_p c_p(s)·t, |t|<1. No torsion
coefficient has been dropped.

Test the homogeneous equation with wgt² times the conjugated field
in the tubes and with exp(2B_h) times its conjugate in the receiver.
The conormals cancel at the common interfaces. With W=wgt w the
axial energy is g_p^-1|∂_sW|²-b_(p,h)²g_p^-1|W|²; the other
terms are g_p r_p^-2|∇_tW|²-g_p|W|², with the measure factor r_p².
Transverse Poincare, g_p=1+O(r_p), and (6.3) leave a positive axial
term, the nonnegative transverse excess, and c h^-1|W|². The
O(r_p) threshold perturbation is O(1/h) and is paid by c_*; it
does not impose exp(ε/h) loss. Apply (6.2) to the entire receiver.
The inlet flux bound O(h³) gives

 ∑||wgt_p w_j||_L2(tube p)²≤Ch⁴,
 ||w_j||_H1(rec)≤Ch^(3/2)e^-μ/h,
 ||Tr_ΓC w_j||_L1≤Ch³e^-μ/h.                              (6.4)

The final bound uses the uniform receiver extension, the fixed Γ_C
L⁴ trace bound and total aperture area O(h²). The full exterior
interaction of all mouths occurs in (6.2)–(6.4). These estimates
hold on the complex |u|≤ch² control ball: only the inlet data
change with u, and their uniform bound was already proved.

For relative curved propagation fix one route and write r,ℓ,c,g
for its radius, length, curvature vector and metric factor. Put
U=g^(1/2)w. Differentiating the exact Laplacian gives

 H_r=-∂_s g^-2∂_s-r^-2Δ_t+V_r,
 V_r=-|c|²/(4g²)-r(c''·t)/(2g³)-5r²(c'·t)²/(4g⁴).         (6.5)

This is the actual Euclidean Laplacian in tube coordinates; V_r
and the needed fixed derivatives are bounded, and zero on straight
end collars. Let L_⊥=-Δ_disk-μ² on ψ1^⊥. Its full inverse has
norm at most (λ2-μ²)^-1. The positive simple disk ground state is
radial, because rotations preserve its normalized positive ground
state. Thus <ψ1,(c·t)ψ1>=0. Define

 χ(s,t)=2μ² L_⊥^-1[(c(s)·t)ψ1(t)],
 κ_r=sqrt(μ²/r²-1),
 V_+(s,t)=exp(κ_r s)[ψ1(t)+rχ(s,t)].                       (6.6)

The inverse includes every transverse eigenfunction in ψ1^⊥.
Dirichlet regularity bounds χ in H² and its fixed s derivatives;
χ vanishes on the disk wall and on straight end collars. On
substitution in (H_r-1)V_+, the order r^-1 terms are exactly

 exp(κ_rs)r^-1[L_⊥χ-2μ²(c·t)ψ1]=0.

All remaining terms are bounded after removal of exp(κ_rs): use
g^-2=1+2r c·t+O(r²), ∂_sg^-2=O(r), rκ_r=O(1), and (6.5).
Therefore the residual R_r=(H_r-1)V_+ obeys

 ||exp(-κ_rs)R_r||_L2((0,ℓ)×disk)≤C,                     (6.7)

supported away from the straight ends. Since physical tube measure
is comparable to r²dsdt, (6.4), together with bounded comparison
of exp(κ_rs) and wgt, gives ||exp(κ_rs)U||_L2(dsdt)≤Ch.
The bilinear Green identity for U and V_+ therefore has residual
pairing O(h³) after the factor r² is restored.

At straight cuts expand the actual field in the complete disk basis.
The Wronskian with exp(κ_rs)ψ1 extracts exactly the first decaying
coefficient and annihilates its reflected coefficient and all
other transverse modes. If A_inlet is that coefficient referenced
to s=0 and A_out the incoming-to-exit coefficient referenced to
s=ℓ, the two endpoint Wronskians differ by

 -2κ_r r²[A_out exp(κ_rℓ)-A_inlet].

As κ_r r² is comparable to h, this proves

 A_out exp(κ_rℓ)=A_inlet+O(h²).                            (6.8)

The whole field was used in the residual pairing. This estimate
does not assume a first-mode approximation of the actual tube
solution, and it remains absolute when the leading coefficient
vanishes.

For completeness retain the entire incoming high tail at the exit.
Choose a fixed positive straight end length s0. The full two-end
trace/conormal block in disk mode j has matrix

 κ_j [[coth(κ_js0),-csch(κ_js0)],
      [-csch(κ_js0),coth(κ_js0)]],
 κ_j=sqrt(λ_j/r²-1).

The weighted estimate and scaled elliptic trace bounds control both
endpoint sequences in the natural H^(1/2),H^(-1/2) sequence norms
by the first-mode exponential times a fixed power of h^-1. Solving
the two exponential coefficients gives incoming contributions
exp(-κ_js0) from the upstream trace and exp(-2κ_js0) from the
downstream trace. After division by the first-mode exponential,
the whole j≥2 incoming sequence on a fixed scaled exit slice is
bounded by

 C h^-N exp[-(sqrt(λ2)-μ)s0/(2r)]→0.                       (6.9)

Indeed csch x≤C exp(-x) for x≥1, and any remaining polynomial
weight in κ_j is absorbed by half the exponential; the supremum
over all j is then controlled by the displayed spectral gap.
The exit-reflected coefficients are retained; they belong to the
full exit cell below. Finally the actual radii give

 κ_(p,h)ℓ_p=μ/h-μβ_p+O(h).                                (6.10)

Equations (6.8)–(6.10) supply the relative propagation and its
prefactor, not an absolute resolvent error divided by exp(-μ/h).

## 7. Entire aperture cells, physical row weights and same-root transfer

We specify the disk energy space used in (3.3). For a disk trace f,
with ψ_j the complete orthonormal Dirichlet basis and E_0f its zero
extension to R², set

 ||f||_E²=∑_j sqrt(λ_j)|<f,ψ_j>|²
           +∫_R² |ζ||Fourier(E_0f)(ζ)|²dζ.

The terms are the exact energies of the decaying semi-infinite tube
extension and half-space extension. They control L² of the disk,
so 1 and ψ1 are bounded functionals. Their sum D0+Λ_H is coercive
E→E' and has a unique inverse.

Attach the lower half-space to the positive tube, with background
-t3 in the lower half-space. Continuity of normal flux gives
-1+Λ_H f_in=-D0 f_in. Its harmonic solution is nonnegative: test
with the negative part after cutoffs. The background is nonnegative
in the lower half-space; the correction lies in homogeneous H¹
and L⁶, which pays the cutoff errors. The negative-part energy is
zero. The nonzero background and the strong maximum principle give
a positive interior trace. Hence A_in=<f_in,ψ1> is positive.

For the exit attach the negative tube to the upper half-space and
prescribe the incoming growing component exp(-μt3)ψ1 in the
negative tube. Its complete trace equation is
D0 f_out-2μψ1=-Λ_H f_out. Symmetry of the energy inverse gives

 ∫ f_out=2μ<ψ1,(D0+Λ_H)^-1 1>=2μA_in.                    (7.1)

Every transverse mode remains in this equation. Two cell solutions
with the same prescribed linear or growing part differ by a
zero-wall finite-energy solution. Cutoff energy testing makes
that difference zero. This proves cell uniqueness, (3.3), and γ>0.

At u=0 extend w_j-φ_j through the material by zero and beyond the
outer sphere with a bounded cutoff extension. Its gradient squared
norm is O(h³) by (4.2). Blow up an inner mouth by its dimensionless
radius r_p and divide the field value by r_p. This is bounded in
the homogeneous H¹ class and L⁶ on the rescaled ambient space. The
cavity sphere tends to its tangent plane; the relative rounding
width h²/r_p tends to zero. With the local tube pointing toward
positive t3, the background is

 φ_j/r_p → (q0/k)Y_j(ξ_p) min(t3,0).

The Helmholtz mass term is multiplied by r_p² and vanishes. The
full lift forcing in (5.1), O(h³) at u=0, also vanishes after
this rescaling. Every other mouth escapes to infinite scaled
distance. Compact tests identify any weak limit as the complete
entrance cell with the displayed background. Zero extension
preserves the zero-wall condition. Tests away from the corner,
followed by energy-space density on the limiting Lipschitz cell,
justify the identification without a uniform smooth-corner bound.
The just-proved uniqueness identifies every subsequential limit.
Compact traces and local elliptic regularity on a fixed positive
scaled straight slice give

 A_inlet/r_p → -(q0/k)Y_j(ξ_p) A_in.                       (7.2)

The coefficient is obtained by the value and derivative projections,
which cancel the reflected component exactly. One does not identify
an inlet trace alone with a one-way amplitude. This argument applies
to each of the three moments, including a zero Y_j(ξ_p).

Combine (7.2), (6.8) and (6.10). Near outer mouth p divide the
receiver field by r_p exp(-κ_(p,h)ℓ_p) and blow up by r_p. Its
uniform extension from (6.4) gives bounded local energy and L⁶.
The target wall Γ_C tends to its tangent plane; the fact that it
is toroidal only contributes a curvature error tending to zero.
The incoming negative-tube component is exactly
-(q0/k)Y_j(ξ_p)A_in exp(-μt3)ψ1. By (6.9) every other incoming
mode tends to zero. Subtract this growing component. The remaining
trace is in E, its reflected modal extension decays toward negative
infinity, and its half-space part has finite energy. Other mouths
again escape to infinity. The full receiver energy and L⁶ bounds
exclude an extra constant or other non-energy field. Exit uniqueness
therefore identifies the entire limiting cell.

Compact L² trace convergence applies on each fixed rescaled disk.
The actual Γ_C is a C¹-small graph in this scaling. The rounded
fringe has vanishing rescaled area and bounded L⁴ trace, so its
L¹ mass tends to zero. Restoring physical area r_p²/k² and using
(7.1) yields

 ∫_(aperture p)Tr_ΓC w_j^phys dS
   =[-q0η_cell/k³]r_p³ exp(-κ_(p,h)ℓ_p)Y_j(ξ_p)
                         +o(h³ exp(-μ/h)).                (7.3)

The statement is per entry, with an absolute normalized error when
Y_j(ξ_p)=0. Since the design is finite, all three-column limits hold
in operator norm. Compactness in a fixed β box gives the same
conclusion uniformly there, by the preceding subsequence argument.
Its full exterior interactions were already retained in (6.4).

At u≠0 the traces are Banach-valued holomorphic functions of the
six complex controls, on |u|≤ch², with L¹ norm at most C t_h by
(6.4). The Cauchy estimate on a half-sized ball gives

 ||D_u Tr_ΓC w_j||_(C6→L1)≤Ct_h/h².

For the actual root |u_h(A)|≤C_Ah³ this implies

 ||Tr w_j(u_h(A))-Tr w_j(0)||_L1≤C_A h t_h.                (7.4)

Thus (7.3) and its total-variation bound transfer to the **same**
real outgoing root. This is a relative estimate. Replacing it by an
absolute polynomial error would not suffice.

In particular, at that root put the complete aperture measure
μ_(h,j)=t_h^-1 Tr_ΓC w_j^phys dS. Then

 sup_h max_j||μ_(h,j)||_TV=M_TV,m<∞,
 μ_(h,j)(aperture p)→γℓ_p³ exp(μβ_p)Y_j(ξ_p).             (7.5)

The formula (3.4), including the actual route length cubed, makes
the right side exactly r_(p,j). It does not fit a weight to an
unknown transmission constant. No extra mode or chamber is used.
The entire outgoing exterior column limit is therefore H^m.

## 8. Linked finite passive correction and full approximation errors

Let F^m=(H^m)^∞, G^m=(F^m)*F^m and b_j^m=4πF_j^m(-d).
For real coefficients r_p, the reciprocity argument of §2 applies
also to point-trace measures by approximation in the separated
field/far-field norm (or directly to the smooth far-field kernel).
Thus G^m is real symmetric. The convergence (3.2) gives G^m→G^0
in operator norm and b^m→b^0 in Euclidean norm. Explicitly, with
δ_F the ordinary far-field operator error,

 ||b^m-b^0||≤4π δ_F,C0,
 ||G^m-G^0||≤(2||F^0||_L2+δ_F,L2)δ_F,L2,
 δ_F,L2≤sqrt(4π)δ_F,C0.                                  (8.1)

There are no dropped radiation cross terms. Put
δ_b=||b^m-b^0||, δ_G=||G^m-G^0|| and E_m=c0*G^m c0.
Choose quadrature so fine that

 δ_G<min(g_*/2,E0/4),
 sqrt(2)δ_b+2kδ_G<kE0/4.

Then G^m≥g_*I/2, E_m≥E0/2. Define the actual finite rescaling

 ρ_m=-Im(c0*b^m)/(k E_m),    c^m=ρ_m c0.                  (8.2)

The optical identity (2.3) gives

 |ρ_m-1|≤2[sqrt(2)δ_b+2kδ_G]/(kE0)<1/2.

The same b^m,G^m now satisfy
Im((c^m)*b^m)+k(c^m)*G^m c^m=0 exactly. The smallest singular
value of [Re c^m,Im c^m] is ρ_m≥1/2. The derivative of
ρ↦ρ Im(c0*b^m)+kρ²E_m at ρ_m is kρ_mE_m≥kE0/4.
These are independent phase and passive margins; neither an
arbitrary load nor an independently specified Gram is introduced.

Here is the complete real symmetric interpolation. For c=x+iy,
b=u+iv and real symmetric G, the equation (A-ikG)c=b is
A X=Y, where X=[x,y], Y=[u-kGy,v+kGx]. If X has rank two, a
symmetric A exists exactly when X^TY is symmetric. Its one
off-diagonal condition is Im(c*b)+kc*Gc=0. For sufficiency set

 Q=X(X^TX)^-1/2,  R_*=Y(X^TX)^-1/2,
 A=R_*Q^T+Q R_*^T-Q(Q^TR_*)Q^T.                          (8.3)

Then Q^TQ=I, Q^TR_* is symmetric, and A Q=R_*, hence AX=Y.
Moreover ||A||≤3||Y||/σ_min(X). Apply this to c^m,b^m,G^m;
it gives a finite real A_m, bounded as the quadrature improves.
The complete third coordinate is retained even though c3^m=0.

Define the quadrature/passive bias

 Q_m=||H^m c^m-Pg||_Y
       ≤ρ_m sqrt(2)||H^m-H^0||_(C3→Y)
                    +|ρ_m-1| ||Pg||_Y →0.                (8.4)

This changes the three-dimensional column image with the target
approximation. It is not density of one frozen three-column image.

Now freeze the finite design, A_m and β. At the root u_h(A_m) let
d_h be the maximum geodesic distance on the physical Γ_C from an
aperture point to its specified center;
d_h≤C_mh. Let

 e_mass,m(h)=max_j ∑_p |μ_(h,j)(aperture p)-r_(p,j)|→0,
 e_H(h)=sqrt(3)[K_Y,0 e_mass,m(h)+K_Y,1 d_h M_TV,m].        (8.5)

The exact Poisson representation of each complete exterior lift,
together with (7.5), proves

 ||t_h^-1 w^phys-H^m||_(C3→Y)≤e_H(h).                     (8.6)

This is weak concentration with bounded total variation, not
total-variation convergence of a smooth aperture density to atoms.
It controls every point of the fixed complex collar and every
real far-field direction simultaneously.

Write g_m=λ_minG^m>0 and

 Δ_G(h)=||t_h^-2G_h-G^m||,
 Δ_b(h)=||t_h^-1b_h-b^m||.

Both tend to zero by (8.6) and the full far-field identities. The
Gram error is bounded by (2||F^m||+δ_h)δ_h, with δ_h the L² norm
of t_h^-1F_h-F^m, and the load error by 4π times its C⁰ norm.
Using (4.5), (5.2), (5.3) at the same root gives

 [A_m-ik t_h^-2G_h](t_hα_h)=t_h^-1b_h.

For Δ_G≤g_m/2, the full inverse bound yields

 ||t_hα_h-c^m||≤(2/(k g_m))
                   [Δ_b+kΔ_G||c^m||]=:e_c,m(h)→0.         (8.7)

No small imaginary entry or cross term has been omitted. From
(5.4), (8.6) and (8.7), the full actual field error is at most

 E_m(h)=C_m K_Y,0 h³+e_H(h)||c^m||
                 +(||H^m||+e_H(h))e_c,m(h)→0.             (8.8)

Together with (8.4) this gives exactly

 ||U_Dh-W||_Y≤Q_m+E_m(h).                                (8.9)

The incident planes cancel in this difference, so its far-field
component is precisely F_Dh-F_B in FF4. The target W vanishes on
the entire ∂B, not throughout its collar. Thus (8.9) supplies the
complete-wall residual bound and its genuine homogeneous outgoing
difference extension. No zero extension through material and no
single layer with an unremoved jump at ∂B is substituted for W.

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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its cited sources, and write the verdict JSON to the requested path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g '*edce6d1507222d53*' -g '*710f3a7e2925744b*' -g glossary.json .." in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../workers/stage11b/results/launch-20261021/C_TRANSVERSE_SOURCE_ZERO_DESCENT/sources/FACT_edce6d1507222d53.json
../workers/stage11b/results/launch-20261021/C_COMPLETE_SECOND_WALL_STATIONARY/sources/FACT_edce6d1507222d53.json
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/NATIVE_edce6d1507222d53_STATEMENT.md
../delivery/inputs/materials/research_archive/AGENTS.md
../workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/native/edce6d1507222d53.json
../workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/native/edce6d1507222d53_STATEMENT.md
../workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/native/edce6d1507222d53_RAW_FACT.md
../materials/history-preservation-20261021/archive/AGENTS.md
../fact_graph/facts/edce6d1507222d53.md
../fact_graph/facts/710f3a7e2925744b.md
../workers/stage11b/results/launch-20261021/X_ORIGINAL_WALL_GENERIC_EXCLUSION/SOURCES/NATIVE_edce6d1507222d53_STATEMENT.md
../materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../subagents/sub58/review_binding/X_GENERIC_EXCLUSION_WHOLE_20261021T2048/NATIVE_edce6d1507222d53.json
../subagents/sub58/review_binding/X_GENERIC_EXCLUSION_WHOLE_20261021T2048/START_PACKET/SOURCES/NATIVE_edce6d1507222d53_STATEMENT.md
../stages/20261014T075449Z/authors/B/round08/native/PREDECESSOR_edce6d1507222d53.json
../stages/20261014T075449Z/baseline/native/edce6d1507222d53.json
../workers/stage11a/results/launch-20261022/C2_INDEPENDENT_TRANSVERSE_SOURCE_AUDIT/sources/FACT_edce6d1507222d53.json
../workers/stage11a/results/launch-20261022/SAME_BODY_TOROIDAL_SEED_WHOLE_GATE/inputs/edce6d1507222d53.json
../stages/20261014T075449Z/independent/A_relative_source_01/inputs/edce6d1507222d53.proof.md
../stages/20261014T075449Z/independent/A_relative_source_01/inputs/edce6d1507222d53.statement.md
../stages/20261014T075449Z/authors/A/round09/dependencies/edce6d1507222d53.native.json
../stages/20261014T075449Z/authors/A/round09/dependencies/edce6d1507222d53.proof.md
../stages/20261014T075449Z/authors/A/round09/dependencies/edce6d1507222d53.statement.md
../workers/stage11n/results/annular_response_n41/sources/FACT_710f3a7e2925744b.md
../workers/stage11n/results/annular_response_n41/sources/FACT_edce6d1507222d53.md
../workers/stage11n/results/launch-20261022/C2_TARGET_ADAPTED_COLUMNS/SOURCE_710f3a7e2925744b.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../workers/stage11n/results/launch-20261022/C2_COMPLETE_PHYSICAL_SOURCE_GATE/original_a31/sources/FACT_edce6d1507222d53.json
../workers/stage11n/results/launch-20261022/C2_COMPLETE_PHYSICAL_SOURCE_GATE/audit/FACT_edce6d1507222d53.json
../stages/20261013T030350Z/results/D2/continuation03/sources/FACT_edce6d1507222d53_NATIVE_READBACK.json
../workers/stage11n/results/launch-20261022/C2_COMPLETE_PHYSICAL_SOURCE_GATE/original_b18/sources/FACT_edce6d1507222d53.json
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../stages/20261013T030350Z/results/max2/round35/INPUT_GRAPH_edce6d1507222d53.md
../stages/20261013T030350Z/results/max2/round35/NATIVE_PREDECESSOR_edce6d1507222d53.json
../stages/20261013T030350Z/results/max2/round34/native_edce6d1507222d53.json
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261012T174825Z/results/max2/round32/PREDECESSOR_edce6d1507222d53_GRAPH.md
../stages/20261012T174825Z/results/max2/round32/PREDECESSOR_edce6d1507222d53_NATIVE.json
../stages/20261013T030350Z/results/max/round35/dependency_graph/edce6d1507222d53.md
../stages/20261013T170103Z/authors/A/round05/sources/edce6d1507222d53.md
../stages/20261013T170103Z/authors/A/round05/sources/edce6d1507222d53.json
../stages/20261013T030350Z/results/max/round35/native_dependencies/edce6d1507222d53.json
../stages/20261013T030350Z/results/max/round36/dependency_graph/edce6d1507222d53.md
../stages/20261013T030350Z/results/max/round36/native_dependencies/edce6d1507222d53.json
../stages/20261013T170103Z/baseline/native/edce6d1507222d53.json
../stages/20261013T170103Z/independent/A04/checker/sources/predecessors/edce6d1507222d53.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../stages/20261013T030350Z/baseline/native/edce6d1507222d53.json
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/edce6d1507222d53.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.

## intuition
The complete coefficient-one plane source makes equality of the translation and rotation radiation fields rigid: a real Killing flow crossing a physical wall would force the scattered wave to have constant modulus on an open fluid set. Full wall tangency then forces axial incidence and rotation invariance. The same original derivative traces have a quantitative mismatch on the exact accepted cosine collar; their full current matrix retains the source load and diagonal joint matching kernel.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 最新明确执行：高强度终点攻坚，保留六个实际在途份额

2026-10-22 06:36UTC记录，用户逐字：“我建议现在进入高强度攻坚。”完整materials/high-intensity-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已读，原话和执行转达append-only登记INSTRUCTIONS。立即在已授权三维原题反例campaign中执行；动态约六actual workers/helpers、main自主机制/派工、及时消费返回并补有用不同后继。不是改原题、增角色预算或放宽终点，不新增模型账号/费用预算，不恢复二维。

当下已运行a41全samebodyseed必要gate前置、n41同设计实际环带响应/全残差、r2b33近零scalar费用、sub61 L2adjointselection、sub62局部Gevrey PDE支持、sub63孔口cell量化来源。保留全部有价值在途与唯一冻结gate，不为此回执另开角色/审核/上传。现有tasks含精确来源、已付部分、真正缺口、兄弟边界及失败停止条件。main综合优先级为同一设计seed→实际response→同尺度费用→完整实零壁，不能靠更多条件模块宣称前进。

A36accepted3079与N37修订accepted91c17995419db195已main原生确认；后者仅固定body/profile的完整双向物理归一响应，原拒绝和成本发散保留，不自动给endpoint。samebodyseed仍AUTHOR、独立整读无gap并非接受。Rethlas原审正面/失败/实际阅读范围准确继承，禁止重复研究或整库重证。

下一既有控制06:45:31UTC（香港14:45:31），下一宏审10:15:31UTC（18:15:31）；完整返回/关键失败先到先判。高强度不顺延失败设计：若实际残差/safe尺度、全余项或独立PDE/选择输入仍无新证，停该具体拼接，不堆腔/口/模态或换名延长。原Goalactive，二维停止。实际回执human_report/HIGH_INTENSITY_ACK_20261022.md，旧并发/方向被后续命令覆盖的历史仅沿革。

---

# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

06:15:31UTC宏审当前决定：A36已验；N37原gate wrong/P5，完整同S修订cb022965b16d67ac经whole独立读后由a40作唯一在途gate，未当接受。r2b32同体torus小残差＋actual q零点作者候选a57548fcb044f7fd在sub63 whole读；n41直接核同体环带共振响应与真实残差。N40 adaptive/retained three-ball product费用仍不够，旧弱误差插值＋传播组合停放；R2A14直接高CS selfmap停放。R2A15已自然返回，fixed球片正面保留但moving-base Gevrey M1缺。后继r2b33只探actual nearseed相对scalar价格；sub61核L2 adjoint-range选择，sub62定向primary Gevrey boundary输入。未试成不能计进展，具体native启动以STATE为准。原题pair未得。下一control06:45:31UTC、macro10:15:31UTC，原12:00与06:15止损已执行，不重置；自然返回先判。用户13:29仅状态询问，报告更新不另增gate/上传。

06:32终态覆盖：N37修订已整包接受91c17995419db195，a40自然完成；固定body/profile/序列范围及实际归一几何cost发散保留，不当uniform。a41同体seed整包必要gate准备，sub63完成seedwhole no-gap advice后转精确cell误差率来源；sixactual任务见STATE。旧N37拒绝不改写，C127历史信用不减。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg -n '\"(CB|FF4|c9|536|c20|n35|n36)\"|c9|536|c20' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '1,230p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.


exec
/bin/bash -lc "rg -n -i -C 4 'do not cite|must not cite|禁止引用|不得引用|Morrey|Ma,|2211|sources' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
154-- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
155-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
156-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
157-
158:## Do not cite / superseded
159-
160-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
161-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
162-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。

web search: 
exec
/bin/bash -lc "sed -n '230,355p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against

exec
/bin/bash -lc "sed -n '158,188p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）


web search: https://arxiv.org/html/2211.06836v2
codex
The native source fact supports the scattering conventions used here, and the arXiv search found the cited boundary-analyticity theorem. I’m checking its hypotheses and then the channel transmission argument, where relative error at the exponentially small scale is essential.
web search: 
web search: 'Definition 4.4'
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Morrey Multiple Integrals Calculus Variations "6.6.24" ...
web search: 
web search: https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf
web search: 
web search: site:math.sci.hokudai.ac.jp/~jimbo/morrey.pdf "6.6.32" "6.6.36" ...
codex
The geometry, three-dimensional cavity eigenspace, and six-control retuning are consistent so far. I’m now checking whether the entrance-cell and curved-tube estimates justify the stated aperture masses on the same retuned body.
2026-10-22T06:43:06.744657Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
exec
/bin/bash -lc "sed -n '1,165p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},

exec
/bin/bash -lc "rg --files ../fact_graph/facts -g 'c9*.md' -g '536*.md' -g 'c20*.md'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/536348d713ad1b11.md
../fact_graph/facts/c20a00c4648e849b.md
../fact_graph/facts/c9b870abbc056ca4.md

exec
/bin/bash -lc "sed -n '1,170p' ../fact_graph/facts/c9b870abbc056ca4.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c9b870abbc056ca4
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [f0504a2b98a31670]
glossary_introduces: {}
external_refs: [{"key": "C043-phase031-B", "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness", "year": 2026, "cited_for": "Theorem B; complete original proof and review, commit 5afeef3da02a27edf671e3b35f90083fd504ec03; exact prefix and hashes in SOURCE_SCOPE.md", "source_type": "reviewed historical project manuscript"}, {"key": "C137-packet002", "title": "C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family", "year": 2026, "cited_for": "Lemma 2 and Lemma 6 original-load/gluing only; commit 99e34bc1c748dda09f0130ed9220dc87be4813da", "source_type": "reviewed historical project manuscript"}, {"key": "C139-P1-P2", "title": "C139 — B_all: full physical closure and explicit predecessor interface", "year": 2026, "cited_for": "Exact P1/P2 and PROOF §§2.1–2.6, all positive starting radii; commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df", "source_type": "reviewed historical project manuscript"}, {"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "year": 2012, "cited_for": "Chapter II Theorem 5.9, Lemma 8.1(a), proof of Proposition 8.2; exact saved 2012-06-21 primary text read", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"}, {"key": "Denkowski2014", "authors": ["Maciej P. Denkowski"], "title": "A c-holomorphic effective Nullstellensatz with parameter", "arxiv": "1406.5310v1", "year": 2014, "cited_for": "Lemma 2.1 integral method only, directly reproduced; no use of Theorem 1.1 or infinite-dimensional parameter specialization", "grounding": "sources/consumer_author/SEARCH_RECORD.json", "theorem_id": "Lemma 2.1"}]
---

## statement
# A strong analytic neighborhood of every fixed sphere has a singleton full CB fiber

execution_backend: PHAROS. Author: stage11a, continuation round22.
Status: AUTHOR_UNVERIFIED, one complete integration proof; no fact_submit.
The two new source modules are reproduced internally in P.md and are not
asserted to be accepted predecessors. The direct native predecessor is
f0504a2b98a31670, used only at its accepted parts 2 and 5.
The frozen status prose in its saved statement predates its acceptance.

## Physical class and analytic norm

Fix \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and \(c\in\mathbb R^3\).
The original incident field is \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. A legal CB obstacle \(C\) is a nonempty bounded open
subset of \(\mathbb R^3\) with path-connected material, complete compact
connected embedded one-sided \(C^\infty\) boundary, and connected complete
exterior \(G_C=\mathbb R^3\setminus\overline C\). Handles are allowed.

Its actual sound-soft total field \(U_C=p+s_C\) solves
\[
 (\Delta+k^2)U_C=0\ \text{on all of }G_C,\qquad
 U_C|_{\partial C}=0,
\]
where \(s_C\) is outgoing. The complete complex FF4 convention is
\[
 s_C(R\theta)=\frac{e^{ikR}}{4\pi R}F_C(\theta;d,k)+O(R^{-2}).
\]
Define its full same-experiment fiber by
\[
 \mathcal F_{k,d}(C)=
 \{B:B\text{ is any legal CB obstacle},\
       F_B(\theta;d,k)=F_C(\theta;d,k)\ 
                         \text{for every }\theta\in\mathbb S^2\}.
\]
No a priori geometric, analytic, spectral, size, response, or proximity
condition is imposed on \(B\) beyond this original class.

On complex vectors the dot product is bilinear and the norm is Hermitian.
For \(\sigma>0\) put
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\}.
\]
For \(f\) holomorphic on an open neighborhood in \(Q\) of
\(\overline{Q_\sigma}\), real on the real sphere, put
\[
 \|f\|_\sigma=\sup_{\overline{Q_\sigma}}|f|,\qquad
 D_f=\{c+r\omega:\omega\in\mathbb S^2,\ 0\le r<a+f(\omega)\}.
\]
The positive radial function includes a neighborhood of \(c\) in this
material. The closure of \(Q_\sigma\) is compact: if \(\omega=u+iv\in Q\),
then \(u\cdot v=0\) and \(|u|^2=1+|v|^2\).

For any fixed \(0<\rho<a/4\) and \(L_{\rm ann}>a\), write
\[
 K_{\rho,L_{\rm ann}}=\{x\in\mathbb R^3:\rho\le|x-c|\le L_{\rm ann}\},
 \quad
 T_\tau=\{z\in\mathbb C^3:\operatorname{dist}(z,K_{\rho,L_{\rm ann}})<\tau\}.
\]

## Scoped external results and accepted native input

The following historical results are used as explicit external results,
with their original proofs, exact immutable bindings, and actual original
reviews preserved in sources/ and SOURCE_ACCESS.md. Their original
correct returns do not verify this new integration. They are not new
hypotheses on \(f\) or on a competitor.

**C043 phase031(B), absolute capacity uniqueness.**
For compact \(K\subset\mathbb R^3\), define
\[
 \operatorname{cap}_N(K)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K}}\int_{\mathbb R^3}|\nabla\eta|^2.
\]
For every \(k,R>0\) there is \(\epsilon_{043}(k,R)>0\), uniform in
the center and the real unit incident direction, such that any bounded
open one-sided smooth reference \(C\), with connected complete exterior,
\(\overline C\subset B_R(c)\), and
\(\operatorname{cap}_N(\overline C)<\epsilon_{043}(k,R)\), is uniquely
determined among all obstacles of that admissible class by the complete
complex far field for the same coefficient-one plane. That historical
class also allows multiple material components and the empty obstacle;
only its legal-CB subcase is needed here. The competitor has no
containment, capacity, or nesting premise.
Source: local-C043-phase031, theorem B, commit
5afeef3da02a27edf671e3b35f90083fd504ec03. The complete S/P and actual
review are saved. This is absolute capacity, not the capacity of a
symmetric difference.

**C137, fixed complete outgoing inverse and physical load.**
For the fixed real annulus \(\mathcal A=\{x:a<|x|<b\}\), \(b>a\),
let \(V=\{v\in H^1(\mathcal A;\mathbb C):\operatorname{Tr}_{|x|=a}v=0\}\)
with its full \(H^1\) norm and anti-dual \(V'\). The full outgoing
DtN \(\Lambda_b\), whose degree-\(\ell\) multiplier is
\(k(h_\ell^{(1)})'(kb)/h_\ell^{(1)}(kb)\), is bounded
\(H^{1/2}(S_b)\to H^{-1/2}(S_b)\), with norm at most \(1+1/b+k\)
in the area-normalized spectral sphere norms. The operator
\[
 \langle B_0w,v\rangle
 =\int_{\mathcal A}(\nabla w\cdot\nabla\bar v-k^2w\bar v)
       -\langle\Lambda_b\operatorname{Tr}_bw,\operatorname{Tr}_bv\rangle
\]
has a finite inverse \(V'\to V\) for every \(k>0\).
All outgoing angular modes are retained; the complete radial extension
of trace \(g=\sum g_{\ell m}Y_{\ell m}\) is
\(\sum g_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}/h_\ell^{(1)}(kb)\).
The actual total-field load is
\(\langle(\partial_r-\Lambda_b)p,\operatorname{Tr}_bv\rangle\).
Source: local-C137-packet002, Lemma 2 and Lemma 6 equation (6.1)
and its gluing proof, commit 99e34bc1c748dda09f0130ed9220dc87be4813da.
Only this fixed inverse, full radial representation, and original-load
scope is used. The new complex coefficients and their holomorphic
inverse family are proved internally.

**C139, complete sphere continuation and positive-radius common-germ law.**
Put \(A=ka\), \(h_\ell^{(1)}=j_\ell+i y_\ell\), where \(j_\ell,y_\ell\)
are the spherical Bessel functions, and let \(P_\ell\) be the Legendre
polynomial with \(P_\ell(1)=1\). The complete series is
\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
                     h_\ell^{(1)}(t)\right]P_\ell(\mu).
\]
P1 gives its holomorphic realization on \(\mathbb C^*\times\mathbb C\),
full finite-derivative convergence on compact punctured real sets, and
the actual homogeneous sphere continuation
\[
 \widetilde U_0(x)=e^{ikd\cdot c}
 W_A\left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c.
\]
It solves Helmholtz, equals the actual ball field outside \(B_a(c)\),
is invariant under rotations about \(c+\mathbb Rd\), and equals
\(p+O(|x-c|^{-1})\) uniformly at real infinity.
Set \(W_A^\sharp(t,\mu)=\overline{W_A(\bar t,\bar\mu)}\).
P2 says that every nonconstant holomorphic disk germ \(\gamma\)
into \(\mathbb C^*\times\mathbb C\) with
\(W_A\circ\gamma=W_A^\sharp\circ\gamma=0\) and positive real
initial radial coordinate \(b>0\) has \(b=A\).
This includes ramified germs and all positive radii. It assumes
no obstacle, center position, simple zero, or unramified projection.
Source: local-C139, PROOF P1/P2 and §§2.1–2.6, commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df.
Those sections reconstruct both inputs in the stated range, including
the full outgoing tail and arbitrary center ends; the original review
explicitly checks them. Thus the spherical application below does not
silently erase a conditional premise of the native fact.

**Native reduction, fact_id f0504a2b98a31670, parts 2 and 5.**
For \(A_0=B_a(c)\), the preceding P1/P2 certify condition (W):
every connected component of
\(G_{A_0}\setminus\{U_{A_0}=0\}\) is unbounded.
For any fixed origin-centered \(0<R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\)
with \(\overline{A_0}\subset B_{R_{\rm amb}}(0)\), there is
\(\delta_{\rm red}>0\), depending only on these fixed data and \(k,d\),
such that every smooth ambient diffeomorphism \(\Psi\), equal to the
identity outside \(B_{S_{\rm amb}}(0)\), with
\[
 t(\Psi):=\sup_{\mathbb R^3}|\Psi-I|
            +\sup_{\mathbb R^3}\|D\Psi-I\|_{\rm op}<\delta_{\rm red},

exec
/bin/bash -lc "sed -n '1,150p' ../fact_graph/facts/536348d713ad1b11.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 536348d713ad1b11
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [f0504a2b98a31670]
glossary_introduces: {}
external_refs: [{"key": "NIST-DLMF-Ch30", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Chapter 30: Spheroidal Wave Functions", "arxiv": null, "year": 2026, "cited_for": "Convention check of 30.2.1, 30.3(i-ii), 30.13.1 and 30.13.3-11; weak form and uniform estimates are derived internally, not imported from fixed-m asymptotics.", "role": "primary_formula_crosscheck", "url": "https://dlmf.nist.gov/30.13", "version": "1.2.8, 2026-09-15"}, {"key": "DH24-scope-only", "authors": ["Jürgen Dölz", "Fernando Henríquez"], "title": "Parametric Shape Holomorphy of Boundary Integral Operators with Applications", "arxiv": "2305.19853v2", "year": 2024, "doi": "10.1137/23M1576451", "cited_for": "Scope comparison only: Proposition 2.5 and Corollaries 3.3, 4.8, 4.9 concern fixed-space parameter holomorphy and do not provide the spatial weighted estimate. Not a carrying premise.", "role": "scope_only_not_carrying"}, {"key": "C043_phase031_B", "authors": ["Historical C043 project manuscript"], "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness", "arxiv": null, "year": 2026, "cited_for": "Exact arbitrary-competitor uniqueness for an independently small absolute-capacity reference, applied to the whole B only after containment.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "local-C043", "theorem_id": "phase031 statement (B)"}, {"key": "C140_original", "authors": ["Historical C140 project manuscript"], "title": "Full axial prolate response and compact-segment common-curve rigidity", "arxiv": null, "year": 2026, "cited_for": "Exact all-mode reference continuation, all-complex-angle correlated phases, carrier radial constancy, and original whole-confocal-layer exclusion.", "commit": "c7189317c2cfe897a3077d80c41489dd2d02114f", "original_review_run": "20261015T114133Z_bedc304362fe", "paper_id": "local-C140", "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0", "theorem_id": "Lemmas 4.1–4.2, 5.1–5.3; C048(A) as applied at P607–617"}, {"key": "C142_exact_interface", "authors": ["Historical C142 project manuscript"], "title": "Reference-field identifiability criterion extracted from C142", "arxiv": null, "year": 2026, "cited_for": "Exact reference hypotheses certified before application of native f0504a2b98a31670 part4.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "paper_id": "local-C142", "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "theorem_id": "C0–C4 and section 2 declared analytic inputs"}, {"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "arxiv": null, "year": 2012, "cited_for": "Compact analytic fibers are finite; finite holomorphic projection gives the dimension bound; fixed side-boundary method reconstructed for perturbations.", "paper_id": "Demailly-CADG-2012-06-21", "theorem_id": "II-5.9; II-8.1(a); proof of II-8.2", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"}, {"key": "Denkowski2014", "authors": ["Maciej P. Denkowski"], "title": "A c-holomorphic effective Nullstellensatz with parameter", "arxiv": "1406.5310", "year": 2014, "cited_for": "Method source for the integral Hadamard division written and estimated directly; no parameter-space theorem is applied.", "grounding": "Exact Lemma2.1 Matlas result archived in this worker's round23 SEARCH_RECORD, copied into sources/HADAMARD_PRIOR_SEARCH_RECORD.json.", "paper_id": "arxiv:1406.5310v1", "theorem_id": "Lemma 2.1", "version": "v1"}, {"key": "C048_exact_A_source_supplement", "authors": ["Historical project authors; original exact source supplied"], "title": "Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion", "year": 2026, "cited_for": "Clause A with empty common outside obstacle; full Appendix F and sections 1-4 of P. Complete proof, request and actual original response supplied.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "original_prefix": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/", "proof_sha256": "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd"}, {"key": "C137_packet002_fixed_outgoing_foundation", "authors": ["Historical C137 project manuscript"], "title": "Complete outgoing sphere operator, fixed exterior inverse, and actual original-plane transparent load", "arxiv": null, "year": 2026, "cited_for": "Only real full outgoing foundation, fixed smooth real weak inverse and unchanged original load; all new confocal and weighted estimates remain internal.", "commit": "99e34bc1c748dda09f0130ed9220dc87be4813da", "paper_id": "local-C137", "proof_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38", "theorem_id": "packet002 Lemma 2 and first part of Lemma 6"}, {"key": "C139_original_local_analytic_and_Cauchy", "authors": ["Historical C139 project manuscript"], "title": "Exact original sphere proof: local finite analytic branches and physical Cauchy continuation mechanisms", "arxiv": null, "year": 2026, "cited_for": "Finite local parametrized analytic branches, closed pure curve components and actual-field Cauchy mechanism; no new sphere theorem or unproved transfer of sphere symmetry.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "paper_id": "local-C139", "proof_sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a", "theorem_id": "PROOF section 2.2 and local physical Cauchy argument"}]
---

## statement
# Strong analytic perturbed-prolate singleton full CB fibers

execution_backend: PHAROS. Worker stage11a, continuation round24.
Status: AUTHOR_UNVERIFIED complete unconditional candidate.
No fact_submit is authorized or made. This is not a verifier verdict.

The full weighted forward argument of stage11a round23 and the full
compact-core consumer of stage11r2b round24 are reproduced as internal
parts of this one proof. Neither is an accepted predecessor. The direct
native input is fact f0504a2b98a31670, parts 2 and 4, at its stated scope.
The exact originally reviewed C043 phase031(B), C137 packet002,
C140 reference-field and C142 criterion inputs retain their source
identities and original ranges. They are provided with the proof.

## Physical definitions

Fix k>0 and a real unit vector d in S^2 before any obstacle.
The only incident field is p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB obstacle A is a nonempty bounded open subset of R^3 with
path-connected material, a complete compact embedded one-sided C-infinity
connected boundary, and connected own exterior G_A=R^3\closure(A).
No genus restriction is imposed.

Let U_A=p+s_A be its actual sound-soft total field on its complete
exterior, solving (Delta+k^2)U_A=0 there and U_A=0 on its entire
boundary, with outgoing s_A. Use the full complex FF4 convention

    s_A(r theta)=exp(ikr) F_A(theta;d,k)/(4 pi r)+O(r^-2),
    theta in S^2.

For any such A define

    FIB_(k,d)(A)={B: B is any legal CB obstacle and
                    F_B(theta;d,k)=F_A(theta;d,k) for every theta in S^2}.

## Reference geometry and strong analytic neighborhood

Fix c in R^3, focal length f>0, and xi_0>1. For omega in S^2 write
eta=d·omega and omega_perp=omega-eta d, and set

    X(xi,omega)=c+f(sqrt(xi^2-1) omega_perp+xi eta d), xi>1,
    Sigma={c+s d: |s|<=f},
    xi(x)=(|x-c-fd|+|x-c+fd|)/(2f).

The square root in the real map is positive. For x outside Sigma, xi(x)>1
and the inverse angular coordinate is

    omega(x)=[x-c-(d·(x-c))d]/[f sqrt(xi(x)^2-1)]
                     +[d·(x-c)/(f xi(x))]d.

The reference ellipsoid is E={x:xi(x)<xi_0}. Its semiaxes are
f xi_0 and f sqrt(xi_0^2-1), with long axis parallel to the original d.

For S>0 define

    Q={omega in C^3: omega·omega=1},
    Q_S={omega in Q: |Im omega|<S},
    ||g||_S=sup_(Q_S)|g|.

The dot in Q is bilinear; complex norms are Hermitian Euclidean norms.
The closure of Q_S is taken in Q and is compact. Holomorphy near that
closure means holomorphy on an open neighborhood in the manifold Q.

Given g real on S^2 with xi_0+g(omega)>1, define the complete material

    D_g=Sigma union
        {x outside Sigma: 1<xi(x)<xi_0+g(omega(x))}.

## Proposed unconditional theorem

For every fixed k>0, d in S^2, c in R^3, f>0 and xi_0>1 there exist
finite S>0 and epsilon>0, chosen before g and before any competitor,
such that every g holomorphic near closure(Q_S), real on S^2, and
satisfying ||g||_S<epsilon defines a legal CB obstacle D_g with complete
boundary

    partial D_g={X(xi_0+g(omega),omega): omega in S^2},

and satisfies

                         FIB_(k,d)(D_g)={D_g}.

Equivalently, every original legal CB obstacle B with the same complete
complex FF4 data for this same coefficient-one p equals D_g.

The hypothesis places no extra analyticity, proximity, topology, size,
location, focal-segment containment, response norm, capacity, spectral
gap or nonresonance requirement on B. The actual whole-tube continuation
of U_(D_g) and its error bound are derived inside the proof, not assumed.
All constants may depend on all fixed reference and frequency data;
no uniformity over these parameters is asserted. The known-body class
is precisely the displayed strong analytic confocal graph neighborhood.
There is no conclusion here for arbitrary known-body topology, all
C^1-small analytic walls, or all CB pairs.

## proof
# Complete proof of the unconditional perturbed-prolate full-fiber candidate

execution_backend: PHAROS. Worker stage11a, round24. AUTHOR_UNVERIFIED.
The theorem proved here is exactly S.md; no forward continuation is an
external hypothesis of that theorem.

Part I reproduces the whole stage11a round23 forward statement and its
740-line proof byte for byte. Part II reproduces the whole stage11r2b
round24 consumer statement and its 1101-line proof byte for byte.
Their original status/scope sentences remain unchanged and apply
locally to those internal modules. In particular Part I's sentence
that it has no consumer and Part II's sentence that its forward input
is conditional do not replace the final theorem of this document.
Part III supplies that input and proves the integration without
inheriting a verdict from either module.

Authorship: stage11a authored the weighted forward module and this
integration; stage11r2b authored the compact-core consumer. Historical
C043/C137/C140/C142 inputs retain their original credit. The direct
native predecessor is f0504a2b98a31670, parts 2 and 4. The two GM IDs
are provenance, not accepted mathematical building blocks.

Notation is local within the verbatim modules. For the integration
the forward a_f=a equals the consumer f; their k,d,c,xi_0,X,Sigma,E
and g are identified physically in Part III. S is the angular input
width; L is a confocal level; mathsf R<mathsf S<mathsf L are physical
origin-centered radii. The consumer's P_g,Q_g are holomorphic
quotients, not the forward P(xi)=xi^2-1 or the quadric Q.
All section references within a verbatim module remain local to it.

The forward statement's phrase "full real joint basis" means a fixed
real-parameter orthonormal joint basis. As its proof explicitly writes,
the basis functions for m nonzero may be complex and satisfy
Z Psi_(n,m)=i m Psi_(n,m). No real-valued-basis assertion is used.

Unchanged source copies and original review bindings accompany
this proof under sources/forward and sources/consumer.
Supplemental exact C140 dependency originals, C142 actual review,
and the primary complex-analysis sources are also provided.
SOURCE_SCOPE.md records personal reading separately from supplied
bytes, source acceptance separately from new-author status, and
the access routes for the original repository.

## Part I. Complete internal forward argument

exec
/bin/bash -lc "sed -n '1,170p' ../fact_graph/facts/c20a00c4648e849b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c20a00c4648e849b
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [f0504a2b98a31670]
glossary_introduces: {}
external_refs: [{"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "arxiv": null, "year": 2012, "cited_for": "Compact analytic subsets of point-separated complex spaces are finite; a proper holomorphic map with finite fibers has source dimension at most target dimension. The fixed side-boundary proof for varying pairs is reconstructed internally in C V; no infinite-dimensional parameter theorem is used.", "grounding": "Fixed primary book directly read at text 5555-5618 and 6222-6292; no arXiv version or Matlas match claimed.", "paper_id": "Demailly-CADG-2012-06-21", "pdf_sha256": "d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1", "text_sha256": "b0b069f3a9c4ad24146d2c0fa3f2978e8ac99a43209a9e0893165fce9cee5c35", "theorem_id": "II-5.9; II-8.1(a); proof of II-8.2", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf", "version": "2012-06-21"}, {"key": "C048_original_fixed_foundation", "authors": ["Historical C048 project manuscript"], "title": "Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion", "arxiv": null, "year": 2026, "cited_for": "Only the fixed smooth-obstacle full outgoing inverse, trace/conormal realization and actual radiation foundation. The prolate whole-layer conclusion and unused amplitude pointer are not used as oblate inputs. Full source and actual review are appended.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "original_review_run": "20260917T190308Z_c30c32f81f82", "paper_id": "local-C048", "proof_sha256": "869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd", "theorem_id": "Complete Appendix F, original P lines 3-43"}, {"key": "C137_packet002_fixed_outgoing_foundation", "authors": ["Historical C137 project manuscript"], "title": "Complete outgoing sphere operator, fixed exterior inverse, and actual original-plane transparent load", "arxiv": null, "year": 2026, "cited_for": "Full actual outgoing operator, fixed real H1-to-anti-dual inverse, and unchanged coefficient-one total-field load. All oblate weighted, all-order and perturbed estimates are proved internally. No source-annihilator or triple-resonance conclusion imported.", "commit": "99e34bc1c748dda09f0130ed9220dc87be4813da", "original_review_run": "20261015T040241Z_62bfffa4d9dc", "paper_id": "local-C137", "proof_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38", "theorem_id": "packet002 Lemma 2 and first part of Lemma 6"}, {"key": "C139_local_curve_construction", "authors": ["Historical C139 project manuscript"], "title": "Exact original sphere proof: local analytic curves and physical Cauchy continuation", "arxiv": null, "year": 2026, "cited_for": "Complete local pure-curve construction, finite local parametrized branches and closed analytic curve components. Original sphere uniqueness retains its scope; no sphere symmetry transfer is invoked.", "commit": "6a5d2a2dc566e78aaf92dfedae0cbd329ba58848", "paper_id": "local-C139", "proof_sha256": "638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a", "theorem_id": "PROOF section 2.2, lines 88-95"}, {"key": "C140_compact_cut_laws", "authors": ["Historical C140 project manuscript"], "title": "Full axial prolate response and compact-segment common-curve rigidity", "arxiv": null, "year": 2026, "cited_for": "Complete compact-cut curve laws, retaining every cut-end cost, ramification and all local branches, with no global proper projection or finite-sheet premise. No prolate geometry is imported into the new theorem.", "commit": "c7189317c2cfe897a3077d80c41489dd2d02114f", "final_commit": "fd8d23eb97c6070b1a60b23fe233238d9f388389", "original_review_run": "20261015T114133Z_bedc304362fe", "paper_id": "local-C140", "proof_sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0", "theorem_id": "Lemmas 5.1-5.2, original P465-591"}, {"key": "C142_exact_oblate_reference", "authors": ["Historical C142 project manuscript"], "title": "Exact ellipsoid reference continuation, original-plane growth, and full-fiber uniqueness", "arxiv": null, "year": 2026, "cited_for": "Exact physical oblate reference and full outgoing all-mode continuation, nonzero phase correction, same-line curve input and separate whole-layer energy exclusion. All C0-C4 hypotheses are explicitly paid before f0504a2b98a31670 part 4; neither old exact uniqueness nor old review establishes the new perturbation theorem.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "criterion_review_run": "20261015T183053Z_461eca6eceb8", "criterion_sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "original_review_run": "20261015T174455Z_bf98fee39a42", "paper_id": "local-C142", "proof_sha256": "f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353", "theorem_id": "PROOF sections 1-9.1, through the direct oblate endpoint; exact C0-C4 criterion"}, {"key": "C043_phase032_method_credit", "authors": ["Historical C043 project manuscript"], "title": "Positive-capacity source, mass, mask and strong-gradient mechanisms", "arxiv": null, "year": 2026, "cited_for": "Historical positive-capacity retained-space, original mass/mask and two-distinct-source credit. The larger one-sided-confinement inverse and its physical H1 bound are proved entirely in internal module Z; no limiting-space or strong-convergence conclusion is imported.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "local-C043", "proof_sha256": "0c77852d872c22e5b05504a6dbc0b3c11d158014ac1fe0e68e6aa34899138457", "role": "historical_method_credit_not_premise", "theorem_id": "phase032 original A-C, method provenance only"}, {"key": "NIST_DLMF_oblate_conventions", "authors": ["H. Volkmer", "NIST Digital Library of Mathematical Functions"], "title": "Chapter 30: Spheroidal Wave Functions", "arxiv": null, "year": 2026, "cited_for": "Coordinate, metric and gamma squared = minus q squared separation convention check. Full all-degree/all-order bounds, complete inverse, propagation and physical sheet identities are proved internally, not imported from fixed-order asymptotics.", "grounding": "Original all-order Matlas query and primary readback preserved in author_original/sources/forward_original/sources/SEARCH_RECORD.json and PRIMARY_READBACK.txt.", "role": "formula_convention_crosscheck_not_uniform_estimate", "theorem_id": "30.14.1, 30.14.3-7 and 30.2.1", "url": "https://dlmf.nist.gov/30.14", "version": "1.2.8, 2026-09-15"}]
---

## statement
# Strong-analytic oblate neighborhoods with singleton full CB fibers

execution_backend: PHAROS. Worker stage11a, continuation round27.
Status: AUTHOR_UNVERIFIED. This is one complete author theorem and proof.
No native verification is authorized or performed in this assignment.

The complete forward statement F and complete conditional consumer
statement C follow as internal supporting statements. Their entire proofs
are included in P.md. The final theorem below supplies all of C's F1–F5
internally from F; it has no independent continuation or competitor
premise. No unverified global-memory entry is a predecessor.

Each marked source has local notation and equation numbering. In F,
u_D denotes the scattered field; in C, s_D denotes the scattered field
and u_D denotes the material-zero extension of the total field. In the
final theorem we use s_D for the scattered field and u_D for that zero
extension. These conventions describe identical physical fields after
this explicit translation; no amplitude or norm is renormalized.
F's E is C's A0, with the same disk K, map X and whole material D_g.
C's M_res, C_B and M_J remain distinct. Radial polynomials, physical
annuli and analytic quotient letters are local to their marked blocks.

All original source text, including its historical author-status and
scope clauses, is retained byte for byte. A sentence that a full-fiber
application is future work describes that source module in isolation.
The final theorem and final integration below are the new combined
claim. The sole native predecessor used at conclusion scope is
f0504a2b98a31670, parts 2 and 4, with its hypotheses paid internally.
Accepted 536348d713ad1b11 supplies method provenance, not an oblate
conclusion. Exact historical C142/C140/C139 inputs and their actual
source/review bindings are retained in P.md and SOURCE_SCOPE.md.


<!-- BEGIN COMPLETE_FORWARD_STATEMENT -->
# Actual all-mode oblate continuation and physical-face stability

execution_backend: PHAROS. Worker stage11a, continuation round26.
Status: AUTHOR_UNVERIFIED complete proof attempt. No fact_submit is
authorized or performed. This statement is not a new accepted fact.

Fix k>0, a real unit vector d, c in R^3, a>0, and s>0. The only incident
field is p(x)=exp(ik d·x), with coefficient exactly one. Put

    eta=d·omega, omega_perp=omega-eta d,
    X(xi,omega)=c+a[sqrt(1+xi^2) omega_perp+xi eta d],
    K={c+y:y·d=0, |y|<=a}.

For real xi>0 and omega in S^2 this map is a real analytic diffeomorphism
onto R^3\K. Write xi(x),omega(x) for its inverse. Extend xi by zero on K.
The reference obstacle is E=K union {x outside K:0<xi(x)<s}; its semiaxes
are a sqrt(1+s^2), a sqrt(1+s^2), as, and its short axis is parallel to d.

Let Q={omega in C^3:omega·omega=1}, with bilinear dot product, and let
Q_S={omega in Q:|Im omega|<S}. Complex vector norms are Hermitian.
Its closure in Q is compact. A perturbation g is holomorphic on a
neighborhood of this closure, real on S^2, with norm
||g||_S=sup_(Q_S)|g|. Define the whole material

    D_g=K union {x outside K:0<xi(x)<s+g(omega(x))}.

A legal CB obstacle here means a nonempty bounded open material with
path-connected material, a connected complete compact embedded
one-sided C-infinity boundary, and connected own exterior. For such a
body D let U_D=p+u_D be its actual whole-exterior sound-soft total field,
with outgoing u_D and FF4 normalization

    u_D(r theta)=exp(ikr)F_D(theta;d,k)/(4 pi r)+O(r^-2).

All modes and all complex far-field values are retained.

## Forward theorem

There are finite S,C>0 and epsilon>0, depending only on the fixed
k,d,c,a,s, and a connected conjugation-invariant open set
mathcal D in C^3 containing all of R^3\K, such that every allowed g
with ||g||_S<epsilon has the following properties.

1. D_g is a legal CB obstacle. Its entire boundary is
   {X(s+g(omega),omega):omega in S^2}. It is the image of E under a
   global C-infinity diffeomorphism equal to the identity near K and
   outside a fixed compact set. In particular the displayed disk is
   inside the open material, not a separately appended boundary.

2. The actual U_(D_g) has a single-valued holomorphic continuation H_g
   to mathcal D, solving sum_j partial_(z_j)^2 H_g+k^2 H_g=0 there.
   It agrees with the actual field on EVERY real point of its own
   exterior, and

       sup_(mathcal D)|H_g-H_0| <= C ||g||_S.                 (S1)

   Here H_0 is constructed by the same full outgoing inverse with
   g=0. On R^3\K it is the actual reference continuation supplied by
   C142, by equality on the exterior and analytic continuation.
   C142 is not assumed to supply the perturbed continuation.

   Thus, for every fixed compact T subset R^3\K, a tau_T>0 chosen
   independently of g gives T_(tau_T)(T) subset mathcal D and the
   same bound there. All fixed derivatives have bounds
   C_(T,r)||g||_S on a smaller tube. T may be the whole compact set
   {|x-c|<=R, dist(x,K)>=rho}, for preassigned finite R and rho>0,
   or any larger compact required by a later consumer. There is no
   restriction to a boundary collar or to an exterior compact.

3. More precisely, put b=s+2, h=1/4, and

       Omega={xi:-h<Re xi<b+2, |Im xi|<h}.

   There is a jointly holomorphic separated-coordinate field
   mathcal H_g on Omega x Q_1, with

       sup_(Omega x Q_1)|mathcal H_g-mathcal H_0|
                                  <= C_sep ||g||_S,          (S2)

   whose real positive-xi restriction agrees with H_g(X(xi,omega))
   wherever 0<xi<b+2. It is given by the normally convergent full
   outgoing expansion

       mathcal H_g(xi,omega)
         =exp(ik d·c)exp(ika xi eta)
             +sum_(n>=0, |m|<=n) A_(g,n,m) r_(n,m)(xi;b)
                                                     Psi_(n,m)(omega).

   Psi_(n,m) is an orthonormal full-sphere eigenbasis of
   -Delta_S+(ka)^2(1-eta^2), simultaneously diagonalizing longitude
   rotations; r_(n,m) is its ACTUAL outgoing radial solution normalized
   at xi=b. The coefficients are obtained from the complete physical
   total-field inverse and its original p load. All fixed derivatives
   converge normally on smaller product charts, including through
   xi=0. No m=0 assumption is imposed on g or this field.

4. Fix any closed interior annulus

       P={c+y:y·d=0, r_-<=|y|<=r_+},  0<r_-<r_+<a.

   There are a common complex neighborhood mathcal F_P of a fixed
   real cylinder {y+t d:y in P, |t|<=delta_P}, with delta_P>0, and
   two holomorphic fields H_g^+,H_g^- on mathcal F_P. All choices are
   independent of g. On positive real heights H_g^+ agrees with H_g;
   on negative real heights H_g^- agrees with H_g. They give the
   two PHYSICAL one-sided traces of the continuation fixed by the
   actual exterior:

       H_g^+(y)=lim_(delta down to 0)H_g(y+delta d),
       H_g^-(y)=lim_(delta down to 0)H_g(y-delta d).           (S3)

   Each limit is uniform on P. After fixed shrinkage of the
   neighborhood, for either sign and every fixed derivative order r,

       ||H_g^sign-H_0^sign||_(C^r on the closed cylinder)
                                         <= C_(P,r)||g||_S,
       sup_(mathcal F_P)|H_g^sign-H_0^sign|
                                         <= C_P||g||_S.     (S4)

   In particular, the bound for the physical heights +delta and
   -delta has NO negative power of delta and is uniform for
   0<delta<=delta_P. Its difference from the corresponding face
   difference is bounded by C_(P,1) delta ||g||_S.
   The separate absolute height-to-trace errors are at most M_P delta,
   with M_P fixed before g.


codex
The transmission argument retains the full receiver and transverse modes, and the control-parameter estimate transfers the aperture limits to the same real root. I’m checking the final zero-count and geometry bounds before assembling the report; I have not identified a blocking defect so far.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

2026-10-22T06:47:41.748805Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
codex
The full check found no critical errors or gaps. I’m writing a “correct” verdict for (S1)–(S4), limited to the stated approximation and same-body conormal zeros; it does not establish an exact equal-far-field pair.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7006139a0f2b8cf9437abd5ebbb5d03ecabc665d
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7006139a0f2b8cf9437abd5ebbb5d03ecabc665d
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7006139a0f2b8cf9437abd5ebbb5d03ecabc665d
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7006139a0f2b8cf9437abd5ebbb5d03ecabc665d
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T063830Z_9024d680f972/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
141,162
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through Sections 1–9. No critical errors, reasoning gaps, or hard-prohibition violations were found. Native fact edce6d1507222d53, part 1, supports the stated scattering conventions and regularity within its applicable scope. The boundary-analyticity input was matched by arXiv theorem search and checked against Theorem 4.6 and Definitions 4.4–4.5 of [Ma–Qian–Wu–Zhang, arXiv:2211.06836v2](https://arxiv.org/html/2211.06836v2); the cited linear derivative estimates were corroborated in [Morrey, Section 6.6](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf). The fixed collar construction and separated Poisson kernel justify the observation norm. The target profiles provide a positive real Gram matrix and the required original-plane compatibility. The geometric construction preserves the complete material, boundary, and exterior connectedness conditions. The cavity spectral argument accounts for the entire kernel and its complement, and the six controls yield the stated real outgoing Schur root. The conjugated receiver energy, curved-tube Wronskian estimate, high-mode bound, and complete entrance/exit cells establish the aperture limits; the holomorphic control estimate transfers those limits to that same root. The linked load and full radiation Gram then give the complete Y approximation. Local boundary regularity on the protected spherical patches proves the conormal C1 convergence, whose stated margins imply the unique transverse zeros and annular phase bounds. The geometric separation and curvature estimates support the positive-h tubular-radius bound. Choosing the finite quadrature before h establishes (S1)–(S4) simultaneously. The conclusion supplies neither a rate for the cell modulus relative to h squared nor an exact second zero wall or distinct equal-far-field pair.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
