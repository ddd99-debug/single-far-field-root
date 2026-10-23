# N64 — free physical rows, uniform normalized C1, and occupied optical signs

execution_backend: PHAROS. Worker stage11n. AUTHOR_UNVERIFIED.
This is one complete candidate with P.md and SOURCE_COST_QUANTIFIER_LEDGER.md.
No native submission is authorized by TASK.md or the current COMMON.
R8, R38 and sub81 are method records; none is used as an accepted predecessor.

## Fixed physical objects

Fix k>0 and d in S² before choosing geometry, put e3=d, and keep only
p(x)=exp(ikx3), with coefficient one. A legal CB material is a nonempty
bounded path-connected open set with compact connected embedded one-sided
C∞ complete boundary and connected own exterior. U_D=p+s_D is its actual
sound-soft total field on that entire exterior, with material normal into
fluid and s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^-2). Every F below is complete
complex FF4 unless marked ∞, which means FF4/(4π).

The real Hilbert observation norm X is the squared-sum norm of
H²({50/k<|x|<52/k};C) and H²(S²;C); Yplus uses {46/k<|x|<54/k}
and the same sphere term. Cartesian multiindices through order two occur
once; the sphere uses its function, covariant gradient and Hessian with
ordinary area. Pairings are real parts of Hermitian pairings. Obs of a
total field means its total annular field and scattered FF4.

Set C_b={(sqrt(x1²+x2²)-32/k)²+x3²<b²}, B=C_(8/k),
x_c=(32/k)e1, b_*=237/(50k), and
Y_b(θ,φ)=((32/k+b cosθ)cosφ,(32/k+b cosθ)sinφ,b sinθ),
J_b(θ)=b(32/k+b cosθ). The cavity is K=B_(z1/k)(x_c), where
z1 is the first positive zero of the spherical Bessel function j1.
Its three real L²-normalized modes are
φ_j(x_c+rω)=N_cav j1(kr)Y_j(ω), Y_j(ω)=sqrt(3/(4π))ω_j,
q_cav=N_cav k j1'(z1)<0. All three modes and all six original real
quadratic cavity controls are retained.

Keep exactly the phase θ* and real finite Fourier outer profile f0
of fact ac6edaca56e3ddfa. Fact 60541c9bdc0832e4 supplies the actual
common family W_a on G_C_b* for its complete outer graph B[a f0],
on one fixed positive interval. P1 selects
b∈(3799/(800k),3801/(800k)), and a sign σ. Write f=σf0,
B_a=B[a f], and 𝒲_a=W_(σa). Fix a closed independent interval
J_out=[-2A_o,2A_o] inside that common-family and physical outer-graph
interval, with C_b compactly contained in every B_a by a common gap.
Every required finite mixed seminorm of 𝒲 on the housing neighborhood
is paid by fact 60541. Neither K nor the whole drilled fluid is declared
to be a common continuation domain.

Let P_y be the full physical-area Poisson kernel of C_b and V_C=U_C_b.
Set g=𝒲_0|∂C_b, f_tr=(Re g,Im g,cosφ), H^0=P f_tr,
T^0=Pg, c0=(1,i,0)^t, E0=||(T^0)^∞||², y*=Y_b(θ*+π,π),
D0=J_b(θ*+π)P_y* f_tr(y*)^t, and

 N0=-Im[c0*4πD0^∞(-d)]-2k Re〈(T^0)^∞,D0^∞c0〉,
 L=Obs[D0c0+N0 T^0/(kE0)], ell=||L||_X,
 V0=Obs E_B(q_B f), v0=||V0||_X,
 (L,V0)=η ell v0, 0<η≤1.                                      (S1)

P1 proves ell,v0,E0>0, positivity of the continuum three-column Gram,
g(y*)≠0, and the displayed signed pairing for this b and σ. It uses
the accepted shallow nonvanishing only as an analytic nonvanishing
test, not as a small-gap estimate at the deep housing.

## One independently declared finite row rectangle

Choose one finite even n, s=2π/n, m=n² and d_r=3m. Use the shifted grid
θ_i=θ*+(i+1/2)s, φ_j=(j+1/2)s. The fixed outer mouths are y_p=Y_b(θ_i,φ_j).
Start with the real physical-area rows s²J_b(θ_i)f_tr(y_p), delete the
coefficient row at (i,j)=(n/2-1,n/2-1), and make the explicit initial
regularization in P2 of total Euclidean row change <s^8. Denote the
result by a_p^*. Every row has length at least s^8/(4m), its direction
is separated from all other directions and ±e3, and the deleted channel
is present with a nonzero row. Fix a protected control patch Q, all six
quadratic controls on it, and one set of disjoint normal-ended routes
γ_p^* from x_c+(z1/k)a_p^*/|a_p^*| to y_p. All actual clearances, length,
speed, tubular and finite derivative bounds are fixed at this stage.
Explicitly choose a Frobenius-orthonormal basis T_1,...,T_6 of real
symmetric 3×3 matrices, a nonnegative smooth χ_Q supported in Q and
positive on a smaller patch, and a fixed radial cutoff χ_ctl equal
to one near r=z1/k. The controls are, extended by identity,
T_u(x_c+rω)=x_c+[r+(z1/k)χ_ctl(r)χ_Q(ω)
Σ_l u_l Y(ω)^tT_lY(ω)]ω. Their support collar is separated from
all mouths, the housing and the observation sphere.

Physical row coordinates are x=(x_pj)∈R^(3m), not normalized by their
small base lengths. Set a_p(x)=a_p^*+x_p. P3–P4 give an explicit positive
number r_n from ONLY these finite row/direction/control/route data and
the model Gram/passive margins, before h. Put

 Q_out=[-2r_n,2r_n]^(3m),  Q_in=[-r_n,r_n]^(3m),
 R_out=J_out×Q_out, R_in=[-A_o,A_o]×Q_in.                         (S2)

All first, second and third row coordinates are free. The outer graph
parameter a is independent of every row. The physical inner body depends
only on x. Define the block row norm and scalar coordinate norm by

 |w|_row,1=Σ_p |w_p|_R³,  |w|_coord,1=Σ_pj |w_pj|.
 |w|_row,1≤|w|_coord,1≤sqrt(3)|w|_row,1.                         (S3)

The admissible unit direction set {|w|_row,1≤1} and both rectangles
are declared before h or any actual output direction.

For each x transport the base centerlines by the explicitly prescribed
radial-star angular flow in P3, then reparametrize by ACTUAL dimensionless
arclength and denote lengths by ℓ_p(x). This single multi-parameter map
is part of the data; separate noncommuting coordinate flows are not
implicitly identified. Circular cross-sections and rounded junctions
are rebuilt from their distance functions, not carried as ellipses.
Before the shrinking-neighborhood chart corrections, P4 constructs a
fixed-width ambient extension of the exact fractional-arclength
reparameterization. Its additional pre-h radius guard is included in
r_n. This repairs the specific missing term in the rejected R8 gate;
R8 remains unaccepted and its original packet is unchanged.

Define H(x)=Σ_p P_y_p a_p(x)^t, F=H^∞, G=F*F, b_load=4πF(-d),
E=c0*G c0, N=-Im(c0*b_load), ρ=N/(kE). On Q_out the declared bounds are
G≥g_*I>0 and 3/4≤ρ≤5/4. Define the complete real symmetric target by

 A_j1=Re(b_load,j)/ρ-kG_j2,
 A_j2=Im(b_load,j)/ρ+kG_j1,
 A_13=A_31, A_23=A_32, A_33=0.                                  (S4)

The two prescriptions for A_12 agree. In all three equations,
(A-ikG)ρc0=b_load. Third-row changes are physically retained even
though this model's coefficient c=ρc0 has c3=0.

Let (λ_ν,ψ_ν) be ALL real L² disk Dirichlet eigenpairs with ψ1>0,
μ²=λ1. Let D_disk have multipliers sqrt(λ_ν), and Λ_half be the positive
half-space DtN of the zero-extended disk trace. Their common energy
space is the completion of compactly supported disk traces in
Σν sqrt(λν)|〈f,ψν〉|²+∫R²|ζ||Fourier(E_zero f)(ζ)|²dζ,
with unitary Fourier factor (2π)^-1. Put

 γ_cell=-2μ q_cav〈(D_disk+Λ_half)^-1 1,ψ1〉²/k³>0,
 β_p=μ^-1 log(|a_p|/[γ_cell sqrt(3/(4π))ℓ_p³]),
 R_p=hℓ_p(1+hβ_p), ε_round=h²/100, t_h=h³ exp(-μ/h).             (S5)

Use the exact signed cavity/housing functions, tube functions
(dist(z,γ_p)²-R_p²)/(2R_p) in z=kx_phys, the original even mollified
minimum at width ε_round, and finally the original six-control map T_u.
This defines D(h,x,u). In the complete truncated fluid at radius 45/k
retain the full outgoing DtN, all three moments, and the original plane
load. On the untuned fluid let L_i z=∫K φ_i z and W=ker L. The
pulled bilinear form is
B_u(z,t)=∫[J_u DT_u^-1DT_u^-t∇z·∇t-k²J_u zt]
-〈Λ_45/k Tr z,Tr t〉, J_u=det DT_u. The three lifts satisfy
L_iw_j=δ_ij and B_u(w_j,z)=0 for every z∈W. Define
Z_ij=B_u(w_i,w_j). The background v_h∈W solves
B_u(v_h,z)=〈∂r p-Λ_45/k p,Tr z〉 for z∈W. Physical fields
are composed with T_u^-1. P4–P5 give the further row pullback,
with its exact transported moment densities.

## Proposed uniform physical transfer

There exist h0>0 and finite constants fixed by the preceding finite
data, independent of h, for which all 0<h<h0 have the following properties.

1. The complete complementary inverse and receiver bounds hold uniformly
on Q_out. The SAME small six-real-root branch satisfies
Re Z(h,x,u_h(x))=t_h²A(x), |u_h|≤C_u h³. For every scalar row coordinate
index α,β, |∂αu_h|+|∂αβu_h|≤C_u' h³. Exact simultaneous low-jet charts
Ξ_h preserve K, C_b and the protected controls. If s_j=φ_j∘Ξ_h, then
the pulled correction w_j-s_j and its row derivatives of order ≤2 are
O(h^(3/2)) in H¹. The modes s_j and the moment densities have nonzero
order-one derivatives; all are included.

2. The full normalized cap measures of each physical lift, pulled to
fixed cap coordinates, have total variation bounds M0,M1,M2 for every
coordinate derivative through mixed order two, uniformly on Q_out.
The complete background satisfies
||∂^α Obs(v_h^phys-V_C)||_Yplus≤B_|α| h³, |α|≤2.
All cells, forced receiver terms, length-scalar cut terms, reflected
modes and rounded fringes remain. These assertions are proved directly
before physical Gram convergence is used.

3. Define the aggregate actual cap-mass error e_mass,box(h) in P8.
It tends to zero uniformly on Q_out by the finite-grid argument there,
using only the constant-family C0 instance of accepted428d11a65fe08077.
This is a new uniformity proof; that fact is not invoked as a rectangle
theorem. With all suprema on Q_out set

 e_H=sqrt(3)(K_P0 e_mass,box+K_P1 d_ap M0),
 Δ_b=C_ev e_H, Δ_G=(2F_*+e_H/(4π))e_H/(4π),
 e_c=2(Δ_b+kΔ_G C_c)/(kg_*),
 E_box(h)=B0 h³+e_H C_c+(H_*+e_H)e_c.                           (S6)

Here K_P0,K_P1 are the full Yplus kernel/source-gradient bounds,
d_ap≤C_ap h/k, H_*=sup||H||, F_*=sup||F||, C_c=sup|ρc0|,
and C_ev is the fixed FF4 H² point-evaluation/load bound, including
the three-vector factor. For Δ_G≤g_*/2, the exact original-plane fields are

 Hhat=t_h^-1 w^phys, Ghat=(Hhat^∞)*Hhat^∞,
 bhat=4πHhat^∞(-d), chat=(A-ikGhat)^-1 bhat,
 S_h(x)=Obs[v_h^phys+Hhat chat],
 S_mod(x)=Obs[V_C+H(x)ρ(x)c0],
 sup_Qout||S_h-S_mod||_Yplus≤E_box(h)→0.                        (S7)

The physical chat3 is not set to zero. The full PDE volume sources
cancel using all three equations and their complete density derivatives.

4. P9 gives explicit finite recurrences for every mixed second derivative
of S_h and S_mod. Let K2=1+max_(α,β)(C_phys,αβ+C_mod,αβ).
For F_h=S_h-S_mod, every unit block-l1 direction obeys
||D²F_h[w,z]||≤3K2 when |w|_row,1,|z|_row,1≤1.
On Q_in the uniform first derivative estimate is

 ||D F_h||_(row,1→Yplus)≤sqrt(3) ω_box(h),
 ω_box(h)=inf_(0<q≤r_n)[E_box(h)/q+K2 q/2]→0.                  (S8)

For a Euclidean parameter norm the corresponding factor is sqrt(3m).
For the scalar-coordinate l1 norm the factor is one. No parameter
dimension or row-normalization loss is suppressed.

Given any positive δ0,δ1, all geometry/root thresholds and

 E_box(h)≤min{δ0, r_n δ1/(2sqrt(3)), δ1²/(6K2)}                 (S9)

can be imposed by ONE initial h, after the rectangle, all finite jets,
K2 and both tolerances are fixed. Then sup_Qin||DF_h||_(row,1→Yplus)≤δ1.
This is an estimate on an independently declared family, not at a
direction chosen before that family exists.

## Same initial choice and actual occupied sign transfer

The data above can be selected in the same joint initial choice as the
new deep R38 construction. P1–P2 and P10 reconstruct all needed source
and sign arguments internally. Base rows/routes/defining functions,
control maps, mode/moment normalization, calibration and A are shared
literally. At x=0 the root uniqueness identifies the same D_h; equality
of row sums alone is not used to identify a physical body.

Let M_f be the maximum azimuthal Fourier index of f0, j0=M_f+1, and
Π_j0 the L² far-field projection onto that azimuthal mode. Then

 χ=||Π_j0 F_L||_L²>0, δ_*=(χ/(8ell))²∈(0,1/64].                 (S10)

All source/outer-response constants, δ_* and a constant C_w≥1 in
P10 precede final n,h. Choose n initially to meet P10's source,
outer-chart, angular-gap and quadratic-defect inequalities. Choose
the rectangle from that n. Finally choose h once by (S9), with

 δ0=s^6, δ1=δ_*/(64C_w),                                      (S11)

and all other finite physical thresholds. Freeze this n,h and family.
Only then define from the ACTUAL fields

 R0=Obs(U_B-U_D_h), a_H=(R0,V0)/(4v0²), B^+=B_(a_H),
 R=Obs(U_B+ -U_D_h), e=||R||_X, V=Obs E_B+(q_B+ f[a_H]),
 v1=||V||_X, r=R/e, t=V/v1, θ=(r,t), g_tan=t-θr.               (S12)

The transported outer profile is f[a](y+a f(y)ν_B)=f(y)ν_B·ν_Ba.
Then a_H∈(0,A_o], ell s²/2≤e≤2ell s², θ≥35η/68, and
1-θ²≥δ_*. This is a NEW jointly selected actual first outer output;
there is no assertion about the old frozen N58 member.

For the same fixed columns set Kz=Obs Σ_p z_p P_y_p,
ξ_p=a_p1^*+i a_p2^*, ηvec=ρ(0)ξ,
N_at(z)=-Im Σ_p conj(z_p)4πP_y_p^∞(-d),
D_at(z)=k||Σ_p z_p P_y_p^∞||², Q_at=N_at-D_at,
dη=D_at(ηvec)>0. At a=a_H put

 q_a,p=s²J_b(θ_p)𝒲_a(y_p), q_v,p=s²J_b(θ_p)(-∂a𝒲_a(y_p)),
 z_R=q_a-ηvec, z_V=q_v,
 ζ0=(1+θ)z_R-(e/v1)z_V,
 b_corr=DQ_at(ηvec)[ζ0]/dη, ζ=ζ0+b_corr ηvec,
 w_p=(Re(ζ_p/ρ(0)),Im(ζ_p/ρ(0)),0).                            (S13)

This actual post-h direction satisfies |w|_row,1≤C_w e. Thus
w/(C_w e) belongs to the predeclared admissible unit family, with
no change to h. The path x=λw lies in Q_in whenever
|λ|≤r_n/(C_w e). All three row coordinates remain available even
though this particular direction chooses the third one to be zero.

The complete physical residual derivative, with B^+ fixed, is
C_phys=-DS_h(0)[w]. The candidate concludes

 (r,C_phys)≤-31e/32,
 (g_tan,C_phys)/e≥31δ_*/32>0.                                  (S14)

These are actual norm-descent and angle-increase derivatives. On
θ≤3/4 the latter is at least 13/32. They follow from a reconstructed
finite model margin and the full derivative debit ≤δ_*e/64, not by
differentiating a C0 error. A useful finite angular restoration interval,
renewed controller, or cumulative geometry estimate is NOT concluded.

All actual bodies are legal; channels are ≥ℓ_min h/(2k), reach is
≥c_geo h²/k, and the housing/outer gap remains positive. P11 records
every finite geometry, normal/area, regraph and full-field price, including
the possible inverse C_data[1+2/(kg_*t_h²)] and higher spatial rounding
costs h^(2-2j). Uniform normalized exterior C2 is not uniform ambient
C2. The deep R9 cost comparison and useful interval remain unpaid.
Fixed-n quadrature and physical intercept errors are not asserted to
decay with future residuals. Old-h N62/N63 results are unchanged.
No invariant iteration, exact equal-FF4 pair or general CB resolution
is claimed. The entire new proposition remains AUTHOR_UNVERIFIED.
