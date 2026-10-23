---
fact_id: be009316fe50f7a8
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [edce6d1507222d53, c9b870abbc056ca4, 536348d713ad1b11, c20a00c4648e849b]
glossary_introduces: {}
external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
---

## statement
# Same-body toroidal physical approximation and actual conormal zeros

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

## proof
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

## intuition
One fixed inward toroidal housing supports a complete target-adapted three-moment physical source. The unchanged proof couples the full original-plane approximation to actual protected degree-one conormal zero charts on the same finite positive-h body, and explicitly excludes a residual/reach or nonlinear correction budget and an exact CB pair.
