# Whole proof of the signed-endpoint proposition

AUTHOR_RESEARCH_UNVERIFIED. All new arguments are internal to this one
packet. Mathematical inputs are accepted fact_ids 34fbf721b9d4334b,
affc6ad13adab66d, 9c6765dbbdd8695f and edce6d1507222d53, with
be009316fe50f7a8 supplying the native underlying complete source.
The R6/R7 author packets identify the question, not a correctness premise.
The frozen ac6, 4137 and a29 results are respected at their literal scopes;
none supplies new endpoint occupancy by substitution.

## 1. The remainder anchor and the angular tail are nonzero

Native34 supplies the complete Z0 and its real passive coefficient r*.
The coefficient -Jq0(y) of its physical point Poisson column is nonzero.
The conormal of the other term, -r*E0q0, is smooth on the entire wall.

The full outgoing kernel of native9c, Part I §4, with physical area and
material-to-fluid normal, satisfies off the diagonal
Re K0(z,y)=(2π)^-1 dist_local(z,y)^-3+O(dist_local(z,y)^-2),
while Im K0 is smooth. Its transpose symmetry allows the source point
to be fixed. Thus the conormal of Z0 is unbounded as z approaches y
along the wall through source-free points. Subtracting E0(q0f), whose
complete wall conormal is smooth, cannot remove this singularity.
If Z1 vanished on the observation annulus, interior unique continuation
on connected G_B0 would identify these fields there and on all G_B0.
Their conormals would then agree on every source-free wall patch,
contradicting the preceding singularity. This already proves x1>0.
Native edce §0, applied outside an enclosing sphere and then by
continuation, shows that zero complete FF4 would force the same zero
field. Consequently p1>0.

We need a stronger conclusion tied to the actual old finite profile.
Rotations about d preserve B0,p,q0 and the complete outgoing problem.
The solution with boundary q0f has exactly the azimuthal frequencies
present in f: integrate the solution against exp(-imα) over the
rotation parameter and use complete outgoing uniqueness. Hence
(I-Π_M)F_Vf0=0. This uses rotation covariance of the equation and
L²(S²); it does NOT assert full rotational invariance of the chosen
Cartesian H² norm.

Suppose, for contradiction, Htail=0. Rotation projection of the actual
outgoing Z0 field then has the same far field as Z0. Zero-far-field
uniqueness makes the actual field finite-band as a function of spatial
azimuth throughout G_B0. Fix θ≠θb close to θb. The complete circle
Y0(θ,φ) misses the source y. Passing to its fluid-side normal derivative,
which is smooth on this circle, gives a trigonometric polynomial in φ
of degree at most M.

Choose 2M+1 distinct azimuths φ_l, none equal to π. At these fixed
points the conormal is bounded as θ→θb, since all are separated from
the source. The matrix (exp(imφ_l))_(l,|m|≤M) is invertible: multiply
by exp(iMφ_l) to obtain a Vandermonde matrix with distinct exp(iφ_l).
It follows that every coefficient of the conormal polynomial is
bounded as θ→θb. Its value at φ=π is therefore bounded. This contradicts
the nonzero dist^-3 singularity at Y0(θ,π) approaching y. Thus χ>0.

Because the tail of F_Z1 is Htail, orthogonality in physical L²(S²)
gives χ≤p1. Also p1≤x1≤||Z1||Y+≤ξ0. All these numbers are determined
before δ,n,h. No finite angular projection of the physical source,
field, Gram, load or measured data has been made.

A finite polynomial f with the stated approximation exists. Native34
constructs a real analytic profile approximating Z0 in Y+ at arbitrarily
small fixed tolerance. Its product-Fejer convolution is a real finite
polynomial and converges uniformly; the full kernel bound
K_A=∫Σ0||q0(z)Obs P0,z||Y+ dS_z
turns uniform profile convergence into response convergence. Reserving
half the tolerance for each stage proves existence. The specific R6
polynomial also contains an odd added mode; its actual response error
and derivatives are already included in f and F_j here. Nothing in
the argument deletes that mode or changes the polynomial.

## 2. The second profile is selected before every microscopic parameter

Fix a nonnegative smooth β supported in the unit angular disk, with
integral one, and σ0<1 so the disk about (θb,π) has no periodic overlap.
Set
Nσ=∫β(u)J0(θb+σu1)du,
bσ(θ,φ)=σ^-2 β((θ-θb)/σ,(φ-π)/σ)/Nσ.
Its PHYSICAL integral is one, and Jmin≤Nσ≤Jmax.
For B_j=max_|α|≤j||∂^αβ||∞ and the fixed torus conversion A_j,
||bσ||Cj≤A_j B_j Jmin^-1 σ^(-j-2).

The actual kernel map z↦q0(z)Obs P0,z is C1 into Y+ by native34 §2,
including the entire FF4 H² term. Let C_loc be J times its angular
Lipschitz bound on this disk. Then
||A0(-Jbσ-r*)-Z0||Y+≤C_loc σ.
Smooth bσ by the positive periodic heat kernel of time θheat>0.
Its first angular moment is at most C_H sqrt(θheat); derivative
convolution is contractive. Thus, with C_an=J K_A sqrt(2)C_HB_1/Jmin,
||A0(-Jbσ,heat-r*)-Z0||Y+
 ≤C_loc σ+C_an sqrt(θheat)σ^-3.                       (P1)

Choose
σ=min(σ0,ζ/[4(1+C_loc)]),
sqrt(θheat)=min(1,ζσ³/[4(1+C_an)]).
Both errors in (P1) are ≤ζ/4. Put g=-Jbσ,heat-r*-f.
Then ||A0g-Z1||Y+≤ζ/2≤ζ. The Gaussian Fourier multiplier
exp(-θheat|m|²) gives convergence on every fixed complex angular strip,
so this ONE profile is real analytic. Its derivative bounds are
G_j≤F_j+|r*|+J A_jB_jJmin^-1σ^(-j-2).                  (P2)
No physical-area preservation is attributed to angular heat convolution;
its change was included in (P1). The nonzero response proves g≠0.

The construction can have very large G_j and very small x1,p1,χ.
No bound uniform over successively more accurate initial f is asserted.
Those quantities and all their reciprocal costs are fixed now, before δ.

## 3. Complete outer forward problem and two-profile costs

We rebuild the generic outer calculation instead of citing ac6 with a
different f. Take a complete Fermi collar of Σ0, width
ρ0<min(reach(Σ0)/8,1/(4k)), inside41/k, with a fixed cutoff equal
to one near the wall. Write H_b(y+zν0)=χ_col(z)b(y)ν0 and Ψ_b=I+H_b.
The finite product/chain rules give
||H_b||Cj≤E_j||b||Cj,
where E_j is the sum of the fixed Fermi-chart, cutoff and ν0 derivative
products through order j. Require E_1rB<1/4 and E_0rB<ρ0/4.
The inverse equation x=z-H_b(x) is a contraction, so every such map
is a complete ambient diffeomorphism preserving all CB properties.

For F_b=DΨ_b, j_b=det F_b and α_b=|F_b^-Tν0|, the exact formulas are
ν_b∘Ψ_b=F_b^-Tν0/α_b,   dS_b∘Ψ_b=j_bα_b dS0.          (P3)
Reduce rB so j_bα_b≤4 and a positive complete reach r_out is preserved.
One obtains such a reach bound by the finite normal-tube atlas:
keep the differential lower singular values on near-point charts and
the positive separation of their compact nonlocal complement.
Both margins persist under a sufficiently small C² perturbation.

On Ω0=B_(45/k)\closure(B0) retain the complete outgoing sphere operator.
On each harmonic of degree l its multiplier is
k(h_l^(1))'(45)/h_l^(1)(45), with EVERY mode included. For the
zero-wall H¹ space define
A_b(u,v)=∫Ω0[j_bF_b^-1F_b^-T∇u·∇bar v-k²j_bu bar v]
                  -<Λ45Tr u,Tr v>,
ℓp(v)=<∂r p-Λ45p,Tr v>.
The coefficient-one plane load ℓp is unchanged. Native9c gives the
complete reference inverse κ0=||A_0^-1||.

Take the supremum of derivatives of det F and det F F^-1F^-T on
||F-I||≤1/4 and multiply by E_1 and the fixed form constants. This
defines finite c_A,c_1,c_2 satisfying
||A_b-A_c||≤c_A||b-c||C1,
||DA_b[u]||≤c_1||u||C1,
||D²A_b[u,v]||≤c_2||u||C1||v||C1.
Choose κ0c_A rB≤1/4. The full inverse is at most4κ0/3<K_B=2κ0.
The pulled total field is exactly u_b=A_b^-1ℓp. For any two directions,
D²u_b[u,v]=
 A_b^-1DA_b[u]A_b^-1DA_b[v]u_b
 +A_b^-1DA_b[v]A_b^-1DA_b[u]u_b
 -A_b^-1D²A_b[u,v]u_b.                               (P4)
Consequently its H¹ norm is bounded by
(2K_B³c_1²+K_B²c_2)||ℓp||||u||C1||v||C1.

A fixed sphere trace and the separated complete Green representation
bound outgoing differences from H¹(Ω0) into Y+ with constant C_obs.
All x derivatives through two and angular covariant derivatives through
two of its sphere kernels are separated and bounded. This pays the
master norm directly, without an inward or complex domain of a moved body.
Differentiating its full zero trace proves the physical Eulerian identity
D[Obs s_B[b]][u]=-V^u[b].                              (P5)
The actual normal in (P3), rather than an old conormal, occurs here.

Let C2=C_obs(2K_B³c_1²+K_B²c_2)||ℓp||. Enlarge positive constants to one
as needed and take
M_f=max(1,C2 F_1²/2), L_f=max(1,C2 F_1²),
M_g=max(1,C2 G_1²/2), L_gg=max(1,C2 G_1²),
L_fg=max(1,C2 F_1G_1).
Then on the paid ball
||N_f(t)||Y+≤M_f t²,
||Vf(t)-Vf0||Y+≤L_f t,
||V^g[tf]-A0g||Y+≤L_fg t,                             (P6)
and along arbitrary b+ug the analogous remainder is ≤M_g u² and
the response difference is ≤L_gg|u|. These are complete outer-field
bounds derived from (P4), not an unnamed target inverse.

Native9c II.2 gives the local H4 estimate on fixed complete wall collars
with W3,infinity coefficient control. The coefficients of A_b satisfy
those bounds on a C6 ball. Apply its difference equation to u_b-u_c
and its H² forcing, then trace the normal derivative. This gives uniform
pulled H4 and actual C1 conormal bounds H_B,Q_B. At the wall the cutoff
is constant, so F_bν0=ν0 and
(q_B[b] u_b^normal)∘Ψ_b=u ∂ν0u_b.
This scalar identity does not remove the physical area factor (P3).

For every higher fixed j, differentiate the coefficient equation through
the required j+6 orders, use tangential difference quotients and recover
the last normal derivative from ellipticity. The forcing is the complete
Leibniz sum, not a derivative of a small-h transmission assertion.
For the finite family b=af+vg with
|a|F_6^++|v|G_6^+≤rB/2, each needed coefficient bound is a finite
polynomial in E_i,F_i,G_i through i=j+6. Induction, the full inverse and
trace give C_field,j and the current-profile bounds C_g,j,C_g,4H,C_Vg,+.

For inverse maps, differentiate Ψ_b∘Ξ_b=I:
DΞ_b=(F_b∘Ξ_b)^-1,
D^jΞ_b=-(F_b∘Ξ_b)^-1
 Σ_(partitions π,|π|≥2)(D^|π|Ψ_b∘Ξ_b)
                   [D^|B1|Ξ_b,...,D^|B_|π||Ξ_b].       (P7)
The right side uses only lower inverse derivatives. Together with (P3)
and its reciprocal derivatives this gives finite C_geom,j and
C_regraph,j, including physical areas, normals, their reciprocals and
path lengths. Uniform reach pays the nearest-normal regraph inverse.
Along a parameter segment the cost is the corresponding constant times
its parameter length. The same construction gives finite actual
state-dependent prices for arbitrary smooth b in the C6 ball; higher
prices depend on its displayed higher seminorms. No all-order uniform
bound on an arbitrary C6 ball is being asserted.

## 4. Exact finite-source remainder with its passive and physical errors

Fix δ only after Sections1--3. At this stage the complete continuum
Gram retains its native diag(δ²,δ²,1) scaling; its inverse is not
claimed δ-uniform. Fix this δ thereafter.

Here is a signed decomposition of the native finite source. Let
H_raw=Σ_p Pδ,y_p v_p^T be the original shifted product rule with its
raw real rows v_p=s²Jδ(θ_i)fδ(θ_i,φ_j), and let r_p be the real
perturbations, with Σ|r_p-v_p|≤s^8. Before replacement let p0 be the
removed far row. The fixed feedback row is (Re ζ_fb,Im ζ_fb,0) at y*.
The symbol ζ_fb is the passive feedback coefficient, NOT the accuracy ζ.
Set
Q_n=H_raw-Hδ0,
P_n=Σ_p Pδ,y_p(r_p-v_p)^T,
B_n,fb=Pδ,y* (Re ζ_fb,Im ζ_fb,0),
Ξ_n=Q_n+P_n+B_n,fb+[s²Dδ-Pδ,y_p0 r_p0^T].
Then exactly
H_n=Hδ0-s²Dδ+Ξ_n.                                    (P8)

Native affc §§2--4 bounds the four terms by respectively O(s^4),
O(s^8), O(s^8), O(s^3) in the complete Y+ column norm at FIXED δ.
The last term includes the shifted position of the removed row.
The first estimate is the full periodic quadrature, not an atomwise
absolute-error replacement. The linked plane-load topology is retained
in the passive quotient.

Put ΔH=-s²Dδ+Ξ_n and
ε_ρ=ρ(H_n)-1+s²rδ.
The exact integral Taylor formula for the real quotient ρ gives
ε_ρ=Dρ(Hδ0)[Ξ_n]
   +∫_0^1(1-u)D²ρ(Hδ0+uΔH)[ΔH,ΔH]du.
The whole finite Gram stays positive in its native neighborhood.
Multiplying the complete source and quotient gives the EXACT remainder
ε_src=Obs[-ε_ρ Eδgδ+s²(ρ_n-1)Dδc0-ρ_nΞ_n c0].       (P9)
Thus ||ε_src||Y+≤C_src(δ)s³. The signs are determined, not free.
The passive even term rδEδgδ stays in Lδ. All three columns enter
ρ_n, G_n, b_n and A_n. Although c_n,3=0, the third equation remains
part of the six-entry real interpolation problem.

Now freeze n, all n² rows/endpoints, routes and source boxes.
Native affc §6 gives the same-root exact source in S and the identity
for c_h-c_n. Use its original quantities
e_H,nat+=sqrt(3)[K0+ e_mass(h)+K1+ d_ap(h)M_TV],
Δb_nat=sup||τ_h^-1b_h-b||, ΔG_nat=sup||τ_h^-2G_h-G||,
e_c,nat=2(Δb_nat+kΔG_nat C_c)/(k g_K),
E_nat+(h)=C_bg K0+ h³+e_H,nat+ C_c
                         +(H_K+e_H,nat+)e_c,nat.       (P10)
The sups are on the native compact finite boxes. Here g_K is their
positive full Gram lower eigenvalue, C_c the full coefficient bound,
H_K the limiting three-column observer bound, and K0+,K1+ the housing
kernel and first source derivative bounds. The symbols K0+ and K1+
are single constants, not the operation of adding zero or one.
At ΔG_nat≤g_K/2 the complete imaginary energy estimate bounds the
normalized inverse by2/(kg_K). The exact representation by physical
aperture measures proves ||ε_phys||Y+≤E_nat+(h).

The complementary trace contributes C_bg h³, all three normalized
lift measures have bounded TV and mass error e_mass→0, and their
diameters d_ap→0. The background cancels the forced lift sources in
the complete physical PDE. Every term in (P10) tends to zero at the
fixed finite design. These are the original native moduli, not enlarged
load/Gram envelopes silently substituted into old smallness conditions.
We will impose a NEW accuracy restriction on them in the initial choice.

Finally integrate (P5) from0 to t. Combining it with (P8)--(P10)
gives (E1) exactly and (E2) by the triangle inequality. Thus the
actual surviving term is tZ1; the old tVf0 is gone. The constant
ξ0 only bounded Z1 from above and is not a lower bound on it.

## 5. A finite joint initial intersection, including the next receiver

Choose δ within native34's interval and the actual original continuation
collar, with δ≤1/(2k) and C_Lδ≤ζ/4. Restricting the available collar
width to4δ realizes the native initial housing convention at this δ.
This does not continue any new outer field into the shell.

Fix v_-=x1/2, v_+=2x1, μ=1/2, τ=1/4 and e* exactly as in S.
All outer constants precede δ; e* now depends on δ and is positive.
Let F_j^+=max(1,F_j). Choose a finite even n above every native affc
source/grid/feedback/phase threshold at this δ, with
C_src(δ)s/δ≤ζ/4,                                      (P11)
and with t=s²δ satisfying the following explicit finite list:
M_f t≤ζ/4, L_fg t≤ζ,
L_f t≤min(ξ0,vf/4,χ vf/[16(x1+ζ)]),
t(F_6^++8G_6^+)<rB/8,
s²(F_0^++8G_0^+)<1/32,
2x1t<e*/4,
M_f t<vf/64.                                         (P12)
The final inequality is an extra harmless reserve for the actual first
prefix. If the particular R6 f has a designated nonaffinity interval,
also require t below that fixed positive interval. Include every original
initial source constraint, including the positive Gram, real feedback
contraction and nonzero distinct route directions. Each added right-hand
side is positive before n and independent of h. Since s→0 along even n,
one finite n satisfies the intersection. No uniform estimate of
C_src(δ) as δ→0 is used.

Freeze the complete finite source. Preserve native root/complement/
geometry restrictions, literal radii and rounding, and require at one h:
h<h_geo, h max|β_p|≤1/2, ΔG_nat(h)≤g_K/2,
E_nat+(h)≤min(ζt/4,d_n/4),                             (P13)
together with the native q-transfer tests
CΨ E_q,1(h)≤λ_min r_s/64, E_q,2(h)≤1,
CX E_q,1(h)/[Bmin min(1,s³/k)]<min(j_*r0/32,j_*/32).
All mouths, including rounding, must fit their native caps and the
feedback mouth must have diameter<(s³/k)/8.
Here d_n is the accepted finite source-box reserve; λ_min,r_s,CΨ,CX,
Bmin,j_*,r0 are the original finite source-chart margins at this n.
The native same-root aperture theorem makes every error modulus tend
to zero and all geometric/root inequalities hold on an eventual
positive interval. Hence (P13) has a strictly positive solution h.
No C1 dependence on a moving thin route is assumed or differentiated.

At this h define the full inner inverse cap
K_D=2 C_design[1+2/(k g_K τ_h²)],
and choose reach and fluid-core lower numbers strictly below the actual
native positive bounds c_mh²/k and c_mh/k. Choose finite smooth ambient
C6 and pulled H4/C1 caps with strict slack at the identity and actual field.
These a priori native/fixed-body declarations occur before the path.
They never shrink e* or require a new n,h.

For a marked actual zero, let Q*(z)=(Re q_D*,Im q_D*) in a fixed
physical chart centered there. Let λ*>0 be its derivative's smallest
singular value and choose r*>0 with derivative variation≤λ*/4.
The class demands derivative difference<λ*/8 and value
difference<λ*r*/16 from this actual reference on that disk.
The map z↦z-[DQ*(0)]^-1Q(z) is then a contraction on |z|≤r*/2,
and replacing Q by Q-w proves a q-image disk |w|≤λ*r*/16.
Its Jacobian has positive absolute lower bound (5λ*/8)².
The fixed annulus λ*r*/64<|w|<λ*r*/32 has positive nonzero q and
paid inverse/area derivatives by differentiating q∘q^-1=I.
These are actual same-root charts. At our endpoint D never moves.

Equations (P11)--(P13) give E_end≤ζ. This pays all errors relative
to a newly proved NONZERO anchor, instead of dividing an old absolute
bound by an uncontrolled e_t. It establishes the first conclusion
in S, including the relative Y+ bound.

## 6. The actual previous path has the same endpoint and finite costs

This section reconstructs the needed R7 ordinary path internally.
Let D0=R_0/t-Vf0. Equations (P11),(P13) and the gap estimate give
||D0||Y+≤||Z1||Y++3ζ/4≤2ξ0.
Since vf≥x0-ξ0≥127x0/128,
c:=a/t=(1/4)[1+(D0,Vf0)_R/vf²] lies in[1/6,1/3].
Thus a is the ACTUAL prefix coefficient at this same h, not a
substitute source-limit coefficient. Taylor gives
R_a/t=(1-c)Vf0+D0+N_f(a)/t,
with e_a between x0t/2 and2x0t.
The normal graph throughout0≤u≤t lies in the complete paid ball.
Its height is≤tF_0<δ/32, hence the gap is>31δ/32.
Strict nesting, all CB topology, positive outer reach and the complete
inner channels persist. The two bodies have independent ambient maps.

Let u=t-a, Dlin=R_a-uVf(a). By (P6),(P12),
||Dlin||Y+≤2ξ0t+M_f t²+L_f t²≤4ξ0t.
For0≤λ≤1, the actual segment satisfies
R_(a+λu)=(1-λ)R_a+λDlin+Nλ, ||Nλ||Y+≤M_fλ²u².
Dividing by e_a≥x0t/2 yields
||R_(a+λu)||X/e_a
 ≤1-λ+(1/16)λ+(1/64)λ²≤1.
At the endpoint the sharper (E1) yields
e_t≤(x1+ζ)t≤2ξ0t≤e_a/16.
The ordinary initial prefix itself has no residual increase by the
same damped calculation in Section9, or by substituting a and
M_f a² in the squared norm; (P12) supplies its smallness reserve.

Each fixed outer ambient/inverse, area/normal, complete-field/conormal
and regraph cost from Section3 is≤C_j t cumulatively from B0 to B_t.
If a common shell isotopy is wanted, choose a collar width<δ/2
disjoint from D_h. Its cutoff adds the finite factors δ^-i through
the order used; it does not change either own-exterior PDE.
The inner displacement, background, lifts, source rows, roots, q and
fields are EXACTLY unchanged. Its full inverse remains in the pair,
whose cap is max(K_D,K_B). Nothing estimates it by an outer inverse.

## 7. The actual endpoint's new angle, price and optical divisor

Write R_t/t=Z1+E, ||E||Y+≤ζ. Let V=V^g[tf]=Z1+D.
Sections2,3 and (P12) give ||D||Y+≤2ζ.
Therefore e_t/t∈[x1-ζ,x1+ζ] and
||V||X∈[x1-2ζ,x1+2ζ].
The real pairing is at least
x1²-3ζx1-2ζ².
Its norm denominator is at most (x1+ζ)(x1+2ζ).
Since ζ/x1≤1/1024 this ratio exceeds9/10.
Also ||R_t-tV||Y+≤3ζt≤(6ζ/x1)e_t<e_t/64.
This proves the relative raw control estimate, using its true new e_t.

The separate FF4 calculation gives
Re<F_Rt,F_V>/t≥p1²-3ζp1-2ζ²≥p1²/2.                  (P14)
A positive full-X angle by itself would not prove this optical statement.
Its proof uses the complete L² FF4 signal p1 of the NEW anchor.

By (P3), ||g_(tf)||L²(∂B_t)≤2||g||L²(Σ0)=C_g,area.
The physical adjoint definition then gives
∫∂B_t b_t g_(tf)dS=2γ Re<F_Rt,F_V>≥γ t p1².
Cauchy--Schwarz and e_t≤2x1t prove (E6), with C_g,area as its denominator.
The same current profile has its already paid Cj/H4 transport bounds.
Thus u_B=-t g_(tf) has (E5) at every fixed order, for ONE profile.

For completeness the exact optical payer uses the original physical
Green/FF4 identity, not a new plane wave. Let
ℓ_D(Z)=Im F_Z(d)-2γ Re∫F_Z conjugate(F_Dh).
For the two actual coefficient-one scattering fields,
ℓ_D(R_t)=γ||F_Rt||L²².
On the current outer wall, the complete outgoing/incoming flux
polarization yields
ℓ_D(-Obs E_Bt(q_Bt u))=-∫ b_t u dS
for every real smooth u. One can obtain it by writing the trace
T=U_Dh|∂B_t, Q=∂ν U_Dh=q_Bt+Λ_Bt^+T,
T_tT=-F_Rt, and
(Λ_Bt^+-Λ_Bt^-)/(2i)=γ T_t*T_t.
These are the complete native edce Green/flux identities with physical
normals and FF4. Incoming Hermitian adjoints and outgoing bilinear
transpose kernels are not interchanged.

Hence the stated u_B,opt has exact scalar payment. Its normalized
coefficient is bounded by
||F_Rt||²/(2d_t e_t)≤e_t/(2d_t)≤2x1/p1²,
where d_t=Re<F_Rt,F_V>. Combining the actual Y+ residual ratio and the
complete outer response bound gives (E7). No payer is performed as
an uncharged physical preparation. We do not transfer a29's entire
frozen range theorem to this new pair, and no phase realization is used.

## 8. An actual separating functional for the old single direction

Define the real full-X functional
λ0(Z)=Re<Htail/χ,F_Z>L².
Its norm on X is≤1, λ0(Vf0)=0 and λ0(Z1)=χ.
Set V_old=Vf(t), v_old=||V_old||X and
λ_t(Z)=λ0(Z)-[λ0(V_old)/v_old²](V_old,Z)_R.             (P15)
It annihilates the ACTUAL old-profile response, not just its source limit.

The tail test and (P12) give
v_old≥3vf/4,
|λ0(V_old)|≤L_f t,
||λ_t||≤1+L_f t/v_old<2.
Furthermore
λ0(R_t)≥t(χ-ζ),
|λ0(V_old)(V_old,R_t)_R/v_old²|
 ≤2L_f t²(x1+ζ)/vf≤χt/8.
Thus λ_t(R_t)≥t(7χ/8-ζ)>χt/2.
In particular λ_t is not zero. Normalize Λ_t=λ_t/||λ_t||.
Then ||Λ_t||=1, Λ_t(V_old)=0 and Λ_t(R_t)≥χt/4.
For every real scalar c, the dual inequality gives
||R_t-cV_old||X≥χt/4≥[χ/(8x1)]e_t.
This proves (E8) at the SAME actual finite n,h endpoint.

This is a genuine lower distance for the restricted response line.
It is not inferred from a sufficient upper-price envelope. The small
number χ/x1 is retained. There is no conclusion that the old direction
fails the particular tolerance1/4, and no conclusion about all real
outer profiles, full two-wall controls or nonlinear excursions. The
preselected g explicitly supplies a much better full-target estimate.

## 9. The independent receiver class is occupied, with its genuine budgets

Use the five tests in S with the constants fixed at the stated stages.
They do not mention successful outputs or membership in the source family.
The entire inner tests have strict slack at D=D_h by construction.
The actual outer field and inverse pass by Section3. The endpoint
b=tf has ||b||C6<rB/8, gap>31δ/32, and legal CB topology.
Section7 gives v_-<||V||<v_+, angle≥9/10>μ and
0<e_t≤2x1t<e*/4.

For the geometric next-use reserve, e_t≤2x1t and v_-=x1/2 give
2e_tG_j^+/v_-≤8tG_j^+.
Thus the two explicit tests in (P12) imply
||tf||C6+2e_tG_6^+/v_-<rB/8<rB/2,
gap-2e_tG_0^+/v_->31δ/32>δ/2.
The two response reserves follow from e_t<e* and its displayed
definition. Every one of the five tests is therefore evaluated at
the current complete fields, normals, area and positive physical h.

For any input in this independent class, write v=||V||,
θ=(R,V)_R/(ev)>μ and a_g=τθe/v. The reserves put the entire
path b+λa_g g in the paid outer ball with gap>δ/2. Its exact
Taylor remainder is
R_λ=R-λa_g V+Nλ, ||Nλ||X≤M_gλ²a_g².
The linear squared norm is
||R-λa_gV||²=e²-λτ(2-λτ)θ²e².
The reserve M_gτe/v_-²<1/16 implies
||Nλ||≤λ²τθ²e/16.
Including both the cross term and the square of Nλ gives
||R_λ||²≤e²-λτθ²e²
 [2-λτ-λ/8-λ³τθ²/256]≤e²-λτθ²e².
The bracket is at least one for0≤λ,θ≤1 and τ=1/4.
Also ||R_1||≥e-a_gv-M_ga_g²≥47e/64.
This proves the rule's stated useful factor and positive output.
It does not assert that its output again satisfies the five tests.

Its complete fixed-order outer costs are C_j|a_g|≤τC_j e/v_-.
For the actual receiver, the constants can be evaluated on the finite
two-profile family of Section3. The previous prefix's C_j t must be
added if a later consumer executes the rule. Inner costs on the rule
are zero while max(K_D,K_B) remains the complete pair inverse cap.
No carrier frequency, compensator, phase normalization or mixed
phase/ordinary error is hidden here: both the phase and executed
inner slots are exactly zero.

The class's full-wall freedom is real. At its occupied endpoint take
a complete collar of ∂D_h of width
ρ_D<min(r_D/8,δ/64,1/(4k)) and a smooth normal extension H_D.
Let T_j=||H_D||Cj. On the fixed complete inner weak space the same
matrix differentiation gives
||A_D,σ-A_D,0||≤c_D σT_1,
||Obs(U_(I+σH_D)D-U_D)||Y+≤C_D,for σ,
||q_(I+σH_D)D∘(I+σH_D)-q_D||C1≤C_D,q σT_6.
One valid forward constant is
C_D,for=(4/3)C_D,obs K_D² c_D T_1||ℓp,D||.
Impose K_D c_DσT_1<1/4, the fixed geometric/C6/q-chart tolerances,
σ<δ/128, and all strict class slacks divided by these finite
variation constants. For the residual and angle take also
C_D,forσ<e_t/100. All right-hand sides are positive AFTER this
single h is fixed. Continuity with the displayed quantitative bounds
therefore gives a positive interval inside the same class.
Its complete Cj costs are C_D,jσ by (P3),(P7) on that collar.
An outward complete normal motion crosses the original housing on
any exposed unchanged housing patch. This is a priced local freedom,
not a global corridor and not part of the executed endpoint path.

## 10. Old witness, new quantifiers, and the first remaining arrow

The new proof uses the chain
k,d,B0,Z0 -> fixed old polynomial f -> χ,x1,p1,ζ
 -> one g and all outer constants -> δ,e*
 -> one finite n and all rows/routes/source boxes
 -> one positive h at the SAME six roots -> class caps -> actual paths.
Every proposed stronger inequality precedes the choice it restricts.
No profile, grid, gap, root, source or h is changed at B_t.

For an arbitrary older R7 frozen witness we have only (E1)--(E2),
with its actual signed errors. An old error upper bound of size ξ0t
does not prove the stronger comparison to χt. The argument does not
certify that older witness as a member of the new class, does not prove
its residual nonzero, and does not rule out a zero residual there.
Only the NEW initially strengthened family receives (E4)--(E8) and
the occupied five-test receiver conclusion.

The new endpoint is positively separated in both geometry and residual,
so it is not an exact counterexample. The positive optical divisor is
priced using p1, not the old p0. The ratio χ/x1 and constants G_j/x1,
x1/p1² may deteriorate under further profile refinement. The exact
quadrature/passive/physical errors at this fixed n,h remain present
under any next cancellation. No estimate in this manuscript makes them
relatively small at arbitrarily many later residual scales.

The first unpaid arrow is the true residual after a subsequent ordinary
call, with a next affordable predeclared controller and a joint trajectory
budget on this frozen physical design. Repeating the present initial
selection for each later remainder would be reselection, not renewal.
The lower distance in Section8 only blocks the original one-direction
linear mechanism; it is not a physical impossibility theorem.
The main exact CB problem remains open. This entire result remains AUTHOR.

