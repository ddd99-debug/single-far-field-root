# W8 author statement: full forcing and matched comparison construction

**Author-only, unreviewed. Classification D — NO_NEW_CARRYING_ESTIMATE.**
RH_MODE = RETHLAS_ONLY. Visibility: this workspace's W8 packet and bound sources.
The finite response target below is not asserted. The conclusions claimed here
are the supporting constructions and exact residual calculations in PROOF.md.
They have not received root's independent review.

## Frozen physical hypotheses and spaces

Keep the original k>0, d in S², p(x)=exp(ik d·x) with coefficient one,
finite even n, positive h, delta, a, nonzero real T-odd finite trigonometric
polynomial f, T=diag(-1,-1,1), all routes, rows, feedback, and source root.
B0 is the solid torus of major/minor radii 32/k and 8/k; Sigma=boundary B0
has material normal nu0. B_lambda has boundary y+lambda f(y)nu0(y);
the physical reference is always B_a. C_delta is the concentric housing of
minor radius 8/k-delta. The inherited source family has connected complete
own fluid and smooth entire wall, lies inside C_delta, and retains its
original source costs and positive geometry. The consumed original
inequalities are k delta<1/2 and a||f||infinity<delta/256.

E_src=D_src(1), D_in=D_src(3/5). With the single original chi,
W(y+r nu0)=chi(r)f(y)nu0, supp chi compactly contained in
(-3delta/2,-delta/2), chi=1 for |r+delta|<=delta/8.
Xi_lambda is its actual autonomous flow, E_lambda=Xi_lambda(E_src),
0<=lambda<=a. All lips, channels, cavities and walls are retained.
U_E is the actual complete sound-soft Helmholtz total field for p on
G_E=R³\closure E. Its scattered part is outgoing. Material normals point
into fluid. Only outgoing differences, not total fields, are observed.

The complete FF4 convention is
u(r omega)=exp(ikr)F_u(omega)/(4 pi r)+O(r^-2).
X, Y and Y2 are respectively H² on annuli (50,52)/k, (46,54)/k and
(45.5,54.5)/k, each direct-summed with H²(S²) of F_u.
Annular norms sum all Cartesian multiindices through order two once;
sphere norms sum the function, covariant gradient and covariant Hessian
squares with ordinary area. Hilbert products are conjugate-linear first.
All weak forms and continuous complex-linear dual functionals below use
raw bilinear pairings; an energy test inserts conjugation explicitly.

On Omega=B_(45/k)\closure E_src let
V={v in H¹(Omega): trace v=0 on the entire material wall}.
Let J_lambda=DXi_lambda, j_lambda=det J_lambda and
C_lambda=j_lambda J_lambda^-1 J_lambda^-T. Define
Bcal_lambda(v,t)=integral_Omega(C_lambda grad v·grad t-k²j_lambda vt)
 - <Lambda45^+ Tr v,Tr t>.
Lambda45^+ has every spherical outgoing Hankel multiplier
k(h_l^(1))'(45)/h_l^(1)(45). L_p(t)=
<partial_r p-Lambda45^+p,Tr t>. O maps a sphere trace to its complete
outgoing extension and its Y observation. The pulled total field solves
Bcal_lambda u_lambda=L_p. Full scattering invertibility is used; invertibility
of the restriction to a moment nullspace is not inferred or needed.

## Physical moments, including their normalization

Let x0=(32/k)e1, K0=B_(z1/k)(x0), with z1 the first positive zero of
j1(z)=(sin z-z cos z)/z². Let
phi_j(x0+r omega)=N j1(kr)sqrt(3/(4pi))omega_j, j=1,2,3,
where the original N>0 makes these real functions L²(K0)-orthonormal;
extend them by zero. T_(u1) is the original endpoint root map, unchanged,
with ||DT_(u1)-I||infinity<1/2 and T_(u1)(x0)=x0. On Omega put

sigma_j=(phi_j/det DT_(u1)) composed T_(u1)^-1,
m_j(v)=integral_(T_(u1)K0) sigma_j(x)v(x) dx.

These are bounded complex-linear functionals on V. Their supports are
in the closure of T_(u1)K0. Their right inverse is
e_j=phi_j composed T_(u1)^-1 in V: m_i(e_j)=delta_ij.
The support distance from supp W is at least (29-9pi)/(4k)>0.
Thus the moments and right inverse are fixed under the collar pullback.
No moment-complement inverse is a premise of the new construction.

## Actual forcing, comparison, and claimed supporting conclusions

Let C_lambda^H=Xi_lambda(C_delta), U_lambda^H=U_(C_lambda^H);
V_lambda^H is its zero extension inside that housing, then pulled back.
Let A0=boundary C_delta intersect G_Esrc, including the entire fringe,
J_S=|cof DXi_lambda nu_H0|, and q_lambda^H=partial_nu_H U_lambda^H.
Define on V

rcal_lambda(t)=integral_A0 J_S(q_lambda^H composed Xi_lambda)t,
s_lambda=u_lambda-V_lambda^H,
Gcal_lambda=Obs(U_Blambda-U_lambda^H),
F_lambda=Gcal_lambda-O s_lambda.

The author proves Bcal_lambda s_lambda=rcal_lambda and
dot s_lambda=Bcal_lambda^-1 hcal_lambda, where
hcal_lambda=dot rcal_lambda-Bcal'_lambda s_lambda.
The proof gives the full material derivative of q, area derivative,
virtual-cap jump, localization commutators, full modal cut blocks and
physical cell scaling (A_p rho_p)^-1.

The comparison uses s0, the actual housing fields, and the known outer
family, without substituting the unknown s_lambda. A fixed common-exterior
cutoff times
d_lambda=(U_Blambda-U_lambda^H)-(U_B0-U_0^H)
is combined with exact finite local Dirichlet solves on the entire fluid
inside sphere44. All artificial cut values are prescribed by the same
s0+cutoff*d_lambda; every material trace is zero. The local sources are
the entire rcal_lambda, including any cap passing through a cell. A
single complete outgoing spherical receiver is attached. Small auxiliary
cells guarantee local coercivity on the whole frozen interval; this
subdivision changes no physical parameter.

The resulting tilde s_lambda belongs to V, tilde s0=s0, and
O(tilde s_lambda-s0)=Gcal_lambda-Gcal_0 exactly.
Its residual ell_lambda=rcal_lambda-Bcal_lambda tilde s_lambda is
minus the sum of all outward conormal jumps on its artificial cuts.
The proof specifies those jumps by full local solution operators and
all source terms. The sphere45 defect is zero for this construction;
the sphere44 jump is retained. Neither local matching nor this exact
exterior cancellation bounds that residual's observed propagation.

## Unpaid target and scope

Let V0=Obs E^+_(B0)(q_B0 f), v0=||V0||_X>0.
For completeness L is the original complete leading source observation:
on Gamma_delta use Y_delta(theta,phi), area factor
J_delta(theta)=(8/k-delta)(32/k+(8/k-delta)cos theta),
g=trace of the original complete collar continuation of U_B0,
f_vec=(Re g,Im g,cos phi), H=E^+_(C_delta)f_vec, c0=(1,i,0)^T,
y_bar=Y_delta(theta_*+pi,pi), and
D=J_delta(theta_*+pi)P_(y_bar)f_vec(theta_*+pi,pi)^T.
Here P_y is the full Poisson column per unit physical area,
F=H^infinity and D^infinity use ordinary far field FF4/(4pi),
b_D=4pi D^infinity(-d), E_rad=||F c0||L2(S²)², and
r_D=[-Im(c0* b_D)-2k Re<F c0,D^infinity c0>]/(k E_rad).
Then L=Obs(D c0+r_D E^+_(C_delta)g), with the original fixed theta_*.
Set S=(2pi/n)²||L||_X>0 and b=a v0/S.
The inherited W6 interface is e_in>=203S/1920,
||F0||_Y<=S/32 and b<=33/128. W6 is public correct only R1-R4,
native BLOCKED; W4 retains its historical limited scope, W5 is wrong,
and W7 has actual wrong/accepted=false, with no partial acceptance.

The target is ||F_a-F0||_Y<=S/48, or a certified actual earlier half-level
for F_lambda-Q_tail(lambda), Q_tail=Obs(U_Blambda-U_Ba).
For the constructed comparison this requires the unproved estimate
sup_(||zeta||Y*<=1)|sum_c <J_(a,c),Tr_c z_(a,zeta)>|<=S/48,
where J_(lambda,c) is the explicitly calculated sum of outward fluxes
and Bcal_lambda(t,z_(lambda,zeta))=zeta(Ot).
This is a remaining obligation, not a new paid estimate or an
observation-defined input norm. No half-level, path obstruction, endpoint
reentry, new fact, or W9 conclusion is claimed.

