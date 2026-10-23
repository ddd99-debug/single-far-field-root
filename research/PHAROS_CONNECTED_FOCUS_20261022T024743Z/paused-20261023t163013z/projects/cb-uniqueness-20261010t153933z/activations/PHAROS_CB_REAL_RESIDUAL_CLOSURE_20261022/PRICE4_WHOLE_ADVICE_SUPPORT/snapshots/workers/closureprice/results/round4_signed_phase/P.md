# Proof of the frozen-path phase normal form and canonical price test

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
All new deductions are internal to this one packet. Native predecessors
used are ac6edaca56e3ddfa, affc6ad13adab66d, be009316fe50f7a8,
9c6765dbbdd8695f, and edce6d1507222d53 at the scopes below.
R3 GM9dc8a48cd9b3792e and helper advice are not predecessors.
No external theorem is newly imported.

## 1. Exact finite source before any phase or norm operation

The normalized physical equations supplied by native affc/be009 at the
same six roots are
Z=t_h² A_n-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d),
Zα_h=b_h, U_D*=v_h^bg+w_h α_h.
Here F_h is the ordinary far field of all three physical lifts.
Set Hhat_h=w_h/t_h and c_h=t_h α_h. Dividing the matrix equation by
t_h proves (S3). In particular the exponentially small t_h cancels;
it provides no extra smallness for a normalized coefficient error.
Only the full sum has cancellation of the lift/complementary volume
forcing and is the homogeneous original total field.

For the full finite real-row model H_n=Σ_p Pδ,y_p r_p^T, put
F_n=H_n^∞, G_n=F_n*F_n, b_n=4πF_n(-d),
c0=(1,i,0)^T, ρ_n=-Im(c0*b_n)/(k||F_n c0||²),
and c_n=ρ_n c0. The accepted six-entry real symmetric interpolation
gives (A_n-ikG_n)c_n=b_n and 3/4<ρ_n<5/4.
Although c_n,3=0, the exact coefficient satisfies

  Δc:=c_h-c_n
    =(A_n-ikGhat_h)^(-1)[Δb+ikΔG c_n],                (P1)
  Δb=bhat_h-b_n, ΔG=Ghat_h-G_n.

No component or Gram entry of (P1) is removed. Its plus sign follows by
subtracting the two full equations. If G_n≥g_K I and
||ΔG||≤g_K/2, imaginary energy bounds the inverse by 2/(kg_K).
The accepted coefficient error is therefore
e_c=2(Δ_b+kΔ_G C_c)/(kg_K), where C_c bounds |c_n| on the
native finite box and Δ_b,Δ_G are its nonnegative scalar moduli.

On the complete exterior of Cδ, each normalized lift is outgoing and
homogeneous and has its actual aperture trace measure μ_h,j.
The difference v_h^bg-U_Cδ is outgoing and has trace ν_bg.
The complete Dirichlet kernel representation gives

  U_D*=U_Cδ+Eδ(ν_bg+Σ_j c_h,j μ_h,j),
  W0=U_Cδ+Eδ g,
  S=W0-U_D*=Eδ Ξ_h.                                   (P2)

These are separated kernel integrals when used on the outer collar.
No atomic datum is inserted into an H¹ inverse. For every aperture,
adding and subtracting its actual mass gives

  B_pj(x)=∫_A_p,h [Pδ,y(x)-Pδ,y_p(x)]dμ_h,j(y),
  S(x)=Eδg(x)-Eδν_bg(x)-Σ_p b_pPδ,y_p(x)
                                      -Σ_(p,j)c_h,jB_pj(x). (P3)

Every zero-mass spread B_pj stays in (P3). Both c_h,j and m_pj can be
complex. The conjugate of (P3) contains their conjugates as well as the
conjugated kernels. Real-row atomic algebra cannot replace this fact.

In particular, the finite-h third-component contribution to z0 is
-(Eδ μ_h,3)|Σ0 times
e_3^T(A_n-ikGhat_h)^(-1)[Δb+ikΔG c_n].
It enters j0, C_f(z0), T_0 and T_1. No identity forces it separately
zero or gives it a separate sign. The background and first two
components must be combined with it.

The feedback row is the ORIGINAL row, not a new control. Its model
coefficient obeys
ζ=-2πe_src³[q_Cδ(y*)/ρ_n+S^-(y*)], e_src=s³/k,
where S^- is the full other-row conormal sum and ρ_n includes this row.
If S^-=g_* A_s+E_s, A_s real, then exactly

  Im(ρ_n ζ conjugate(g_*))
   =-2πe_src³ Im((q_Cδ+ρ_n E_s)conjugate(g_*)).           (P4)

The leading real A_s g_* part cancels from this local phase test.
Native affc proves E_s=O(1) at fixed δ by the actual shifted-grid
odd cancellation, including the smooth imaginary DtN kernel; hence
(P4) is O(e_src³), not an exact-zero statement. This comparison keeps
the feedback phase in the source and does not replace positive-h
complex aperture traces by that real-row model.

On the entire executed path, Σ_u is separated from Γδ and lies in
the paid continuation collar of the OLD W0. Thus z_u=S-W0=-U_D*
there. The outgoing field U_Bu-U_D* has boundary trace z_u, so
complete exterior uniqueness proves R_u=Obs E_u z_u.
For any y∈Γδ, the old Poisson column is itself outgoing outside B_u
and equals E_u of its restriction to Σ_u. This verifies exact
transfer to the whole current Poisson response. No continuation
of U_Bu into its material is used.

## 2. The source-linear remainder has a paid coefficient

This paragraph reconstructs the needed R3 estimate internally.
Let Kδ={dist(x,Σ0)≤δ/4}. It has positive separation from Γδ.
For every fixed j let K_j,0 and K_j,1 bound the C^j(Kδ) norm of
Pδ,y and its first physical source derivative. Chart equivalence is
included if the aperture diameter is specified in Euclidean distance.
These constants are finite: write
Pδ,y(x)=∂ν_y Φ_k(x-y)-Λ_Cδ[Φ_k(x-·)|Γδ](y).
The separated free-kernel loads have all fixed derivative bounds;
the full fixed inverse, boundary regularity and Sobolev embedding
give the stated bounds, including complete angular far-field derivatives.

Let H0=Eδ(Re g,Im g,cosφ), G_j=||Eδg||Cj(Kδ).
For the actual shifted periodic grid, four integrations by parts for
the Banach-valued function
Jδ(θ)Pδ,Yδ(θ,φ)(Re g,Im g,cosφ)^T
give coefficient bounds M_j,4(1+|l|²)^-2.
This sequence is summable in two dimensions. The grid kills every
frequency except l=nq. The nonzero surviving terms have sum at most
C_Q M_j,4 s⁴, with C_Q the convergent fixed lattice sum. Grid shifts
have modulus-one phase factors and do not alter this bound.
Absolute convergence and uniform Fejér convergence justify termwise
evaluation, so this is the actual signed quadrature identity.

The native perturbations have total row size ≤s⁸; removal of the
specified far row costs ≤V_*s², where V_*=sup Jδ|(Re g,Im g,cosφ)|.
The retained feedback has size ≤C_ζ s⁸. Since s≤1,

  ||H_n-H0||Cj(Kδ)≤D_j s²,
  D_j=C_Q M_j,4+K_j,0(V_*+1+C_ζ).                       (P5)

Use a full observation/source norm N also controlling the linked
far-field evaluation at -d. The identical proof gives D_N s².
The passive quotient is differentiable on the already qualified
column neighborhood: its denominator k||H∞c0||² is bounded below
by kE0/2, while its numerator and denominator derivatives are bounded.
Its finite Lipschitz constant C_ρ includes BOTH quotient terms.
The original-load identity gives ρ(H0)=1, hence
|ρ_n-1|≤C_ρD_Ns². Therefore

  ||Eδg-H_n c_n||Cj(Kδ)≤A_j s²,
  A_j=C_ρD_NG_j+(5√2/4)D_j.                            (P6)

This uses the complete passive load/radiation formula, not just a
real scalar chosen independently.

The original paid positive-h moduli from ac6 P §8.2 and affc P §6 are
K_0^+,K_1^+>0, M_TV, e_mass, d_ap, C_bg h³, H_K,C_c,e_c, with

  e_H^+=√3(K_0^+e_mass+K_1^+d_ap M_TV),
  Eplus=C_bg K_0^+h³+e_H^+C_c+(H_K+e_H^+)e_c
                                      ≤s²ell η/32.     (P7)

Here e_mass is the SUM of mass errors per column; the aperture-spread
term uses the total variation and diameter. All are the already
qualified numerical expressions at the same n,h. They are not
selected again for a new derivative order.

Put H_j=K_j,0 σ_max Σ_p|r_p|, where σ_max is the original finite-box
strength bound, and
L_j=max(1,K_j,0/K_0^+,K_j,1/K_1^+,H_j/H_K).
The full mass-plus-spread formula gives
||Hhat_h-H_n||Cj(Kδ)≤L_j e_H^+.
Together with the background and (P1),

  ||U_D*-(U_Cδ+H_n c_n)||Cj(Kδ)≤L_j Eplus.
  ||S||Cj(Kδ)≤s²(A_j+L_j ell η/32).                    (P8)

The second line follows by (P2),(P6). Since
e0≥c0_src s²ell, c0_src=1-η/16>0, define

  S_j=(A_j+L_j ell η/32)/(c0_src ell).                  (P9)

This proves (S17) with no trace/e quotient. Constants in (P9) can be
large at the frozen positive gap. An observation error bound by itself
would not imply (P8); termwise comparison of the positive original
source moduli is essential.

For r≤3 and each fixed j, differentiation of the straight map gives
∂_u^r S(Y_u(y))=D^r S(Y_u(y))[fν0,...,fν0].
The finite chain and product rules with (P9) therefore give explicit
constants S_(r,j) with

  sup_u ||∂_u^r(S∘Y_u)||Cj(Σ0)≤S_(r,j)e0.              (P10)

They are finite sums of S_l, l≤j+r, and the fixed C^(j+r) norms of
Y0,ν0,f. Define W_(r,j) by the corresponding forward suprema for
W0∘Y_u. The old continuation is already paid, so these are finite.

The complete original outer weak problem on a fixed truncated
exterior has operator A(u), fixed original-plane load L_p and bounded
inverse on this path. Its derivatives satisfy

  w^(r)=-A(u)^(-1) Σ_(l=1)^r binom(r,l) A^(l) w^(r-l),
  w=A(u)^(-1)L_p.                                      (P11)

This follows by r differentiations of A(u)w=L_p. The coefficient
derivatives are finite chain-rule sums in the fixed collar map,
its inverse and determinant. The entire outer-sphere outgoing
operator remains. The full local boundary estimates applied to
(P11) control every fixed conormal derivative and all parameter
derivatives needed here. Taking physical normals, rather than just
a gradient component in coordinates, includes their inverse-transpose
factor. The area formula is
ω_u=det DΨ_u |DΨ_u^-T ν0| on Σ0.

Set ζ_u=conjugate(q_u∘Y_u)ω_u and let
Q_(r,j)=sup_u||∂_u^r ζ_u||Cj(Σ0). This gives forward-defined finite
Q_(r,j); they are independent of any division by the residual.
All of (P10),(P11) concern the fixed finite path. They neither give
a class uniform under later arbitrary motion nor require a new h.

## 3. Exact phase cancellation at the second derivative

Split the ACTUAL pulled phase density into

  j^S(u)=Im((S∘Y_u)ζ_u),
  j^W(u)=-Im((W0∘Y_u)ζ_u), j(u)=j^S(u)+j^W(u).          (P12)

This is linear splitting inside one physical equality. It is not the
assumption of a new inner obstacle whose field is W0.

At u=0 the actual shape derivative from native 9c, reconstructed from
the zero moving-wall trace, is
U'_0=-E0(qf). Differentiating its scalar conormal pullback gives

  q1=-Λ(qf)-H f q.                                     (P13)

Indeed the gradient pullback derivative is
∇U'_0+D²U_B0 fν0. The normal derivative of the normal contributes
-∇Σf·∇ΣU_B0=0. The wall Helmholtz equation is
∂ννU_B0+Hq+ΔΣ(U_B0|Σ0)+k²U_B0|Σ0=0,
and hence ∂ννW0=-Hq. These are the physical scalar conventions;
density pullback separately adds ω'_0=Hf.

The outgoing source S has trace z0 on Σ0, so ∂νS=Λz0.
Differentiate the first term of (P12). The contribution
-Hf z0 conjugate(q) from (P13) cancels the area contribution.
Consequently

  j^S(0)=j0,
  (j^S)'(0)=Im(fΛz0 conjugate(q)-z0 conjugate(Λ(qf)))
                                               =C_f(z0). (P14)

For the second term of (P12), W0|Σ0=0 and
(W0∘Y)'_0=fq. Thus j^W(0)=0 and
(j^W)'(0)=-Im(f|q|²)=0 exactly.
Because Y_u is straight, (W0∘Y)''_0=f²∂ννW0=-Hf²q.
In the second phase derivative the q'' and area'' terms multiply
W0|Σ0=0, and the area' terms multiply a real scalar. The surviving
terms are

  (j^W)''(0)
   =Im(Hf²|q|²-2fq conjugate(q1))
   =2f Im(q conjugate(Λ(qf)))
   =-2f Im(conjugate(q)Λ(qf))=2c_f.                    (P15)

This calculation is where use of the true outer q and physical
density, and the straight graph convention, matters.

The shell energy of U_D* on B0\closure(D*) is legitimate over the
complete shell, including all inner wall/fluid branches. Its inner
trace is zero. At Σ0 its value is -z0 and its derivative is q-Λz0.
The imaginary shell energy and the outgoing diagonal Green identity
of native edce give

  Im∫conjugate(z0)q
     =Im∫conjugate(z0)Λz0=κ||F_R0||L²².                (P16)

Taking the negative conjugate proves the first line of (S12).
The complete paired outgoing identity, applied to z0 and qf, is

  ∫[conjugate(qf)Λz0-z0 conjugate(Λ(qf))]
                    =2iκ〈F_V,F_R0〉L².               (P17)

Its imaginary part is the second line of (S12). The diagonal version
with qf is the third line:
∫c_f=-Im∫conjugate(qf)Λ(qf)=-κ||F_V||².
Native ac6 gives V≠0. If F_V vanished, Rellich and exterior uniqueness
would force E0(qf)=0 and V=0. Thus its far-field norm is strictly
positive. In particular c_f is not the zero function.

The three integrals assemble into
-κ||F_R0-aF_V||². This checks the interference sign and the factor
two against the physical variation R'_0=-V. It does not imply
pointwise phase alignment or a sign for a weighted master-X pairing.

## 4. Exact remainders and the whole new Poisson response

All Taylor statements below are integral identities on the already
executed compact interval [0,a]. No asymptotic member is substituted.
Put A0_area=area(Σ0). From (P10) and the Q_(r,0) bounds define

  J^S_r=A0_area Σ_(l=0)^r binom(r,l) S_(l,0) Q_(r-l,0),
  J^W_r=A0_area Σ_(l=0)^r binom(r,l) W_(l,0) Q_(r-l,0).

Product differentiation of (P12) gives
sup||∂_u^r j^S||L1≤J^S_r e0 and
sup||∂_u^r j^W||L1≤J^W_r. Let C_S=J^S_2, C_W=J^W_3.
The exact error in (S10) is

  E_j=∫_0^a(a-u)(j^S)''(u)du
               +(1/2)∫_0^a(a-u)²(j^W)'''(u)du.         (P18)

Equations (P14),(P15) and integration prove (S10),(S11).

For fixed λ>0, the kernel
k_u(y)=Obs P_Bu,Yu(y) r_λ(q_u(Y_u(y)))
is smooth in the finite path parameter and boundary point with values
in Yplus. To justify this for all observer derivatives, express the
Poisson column by the full Green formula with the observer outside
the collar. The boundary loads are smooth separated kernels.
Differentiate the same complete inverse as in (P11), then take the
physical normal and source pullback. Full sphere representations
give the same assertion for all angular derivatives through order
two. None of this applies an H¹ inverse to a point Dirac trace.

Let K_r=sup_(u,y)||∂_u^r k_u(y)||Yplus for 0≤r≤3.
Then ||∂_u^r K_u||L1→Yplus≤K_r.
Derivatives of r_λ have explicit rational denominators bounded below
by λ²; they add finite λ-dependent constants, not a hypothesis
that q_u is nonzero.

The derivative formula (S13) follows independently as follows.
For a FIXED pulled density j, the scalar Dirichlet load of K_u j is
h_u(Y_u)=r_λ(q_u(Y_u))j/ω_u.
Its material derivative at zero is
(Dr_λ(q)[q1]-Hf r_λ(q))j.
If an outgoing moving-domain field has scalar boundary load h_u,
differentiating h_u=w_u(Y_u) gives the Eulerian derivative trace
h'_material-fΛh0. The complete exterior solver applied to that trace
gives (S13), including full far field. Omitting the -fΛ term would
omit the changing Poisson response.

Now define T^S(u)=K_u j^S(u) and T^W(u)=K_u j^W(u).
Their sum is exactly T_(u,λ). At zero,
T^S(0)=T_0 and (T^S)'(0)=T_1 by (P14),(S13).
Since j^W and its first derivative vanish at zero,
T^W(0)=(T^W)'(0)=0 and (T^W)''(0)=2K_0c_f=2T_2.
In particular no derivative of K multiplies a nonzero lower-order
old-field phase at this order.

The exact observation remainder is

  E_T=∫_0^a(a-u)(T^S)''(u)du
               +(1/2)∫_0^a(a-u)²(T^W)'''(u)du.        (P19)

Valid explicit constants are

  C_S,λ=K_2 J^S_0+2K_1 J^S_1+K_0 J^S_2,
  C_W,λ=K_3 J^W_0+3K_2 J^W_1+3K_1 J^W_2+K_0 J^W_3.  (P20)

Here K_0 in products denotes the norm constant; K_u applied to a
density denotes the operator. This harmless notation distinction
does not identify a bound with a value. Equation (P20) and (P19)
prove (S14),(S15). The source-linear first response is explicitly

  T_1=Obs E0[
       r_λ(q) Im(fΛz0 conjugate(q)-z0 conjugate(Λ(qf)))
       +(Dr_λ(q)[q1]-Hf r_λ(q)) Im(z0 conjugate(q))
       -fΛ(r_λ(q) Im(z0 conjugate(q)))].                (P21)

Insert the complete finite source (P3) for z0 inside EVERY occurrence
in (P21). This operator is real-linear; one may not pull a complex
c_h,j through Im or through it. This is the full source/phase ledger
rather than a limiting expression for the dominant removed row.

Since a≤e0/(4v0), (S15) also gives
||E_T||≤[C_S,λ/(32v0²)+C_W,λ/(384v0³)]e0³.
This is a valid size statement with an explicit coefficient. That
coefficient was not part of the original e_* selection. It therefore
cannot be declared smaller than a needed frozen-state margin.
The exact remainder (P19), not just this upper bound, remains in (S18).

For the observable nonzero certificate, the complete one-exterior
Green formula of native edce, with origin zero and coefficient-one p,
states for any smooth outgoing w with trace b

  ∫_Σ0 b conjugate(q)
       =F_w(d)-2iκ∫_S² F_w conjugate(F_B0).             (P22)

The wall sign follows from the fluid inner normal -ν0; the plane
flux gives -F_w(d) at infinity and the outgoing/conjugated-outgoing
flux is 2iκ times the full far-field pairing. Taking imaginary parts
defines the continuous real functional

  ell_B0(w)=Im F_w(d)-2κ Re〈F_B0,F_w〉
           =Im∫b conjugate(q).                        (P23)

No new incident wave or observation is introduced by this identity.
H²(S²) point evaluation is bounded by C_ev. For precision, in the
stated covariant norm its square is
(4π)^-1 Σ_(l=0)^∞ (2l+1)/(1+[l(l+1)]²).
Indeed the H² norm of a degree-l spherical harmonic has multiplier
1+λ_l²: the integrated Hessian norm is λ_l²-λ_l and the gradient
norm is λ_l. The addition formula followed by Cauchy–Schwarz gives
the displayed convergent series. One can instead use any larger
fixed Sobolev point-evaluation bound.
Thus |ell_B0(w)|≤C_opt||Obs w||X with
C_opt=C_ev+2κ||F_B0||L².

The trace of T_2 is r_λ(q)c_f, so

  ell_B0(T_2)=∫ |q|² c_f/(|q|²+λ²).
  |ell_B0(T_2)+ν_f|
   ≤∫ λ²|c_f|/(|q|²+λ²)
   ≤(λ/2)∫|f||Λ(qf)|=(λ/2)L_f.                       (P24)

We used |c_f|≤|f||q||Λ(qf)| and
λ²|q|/(|q|²+λ²)≤λ/2, which follows from
(|q|-λ)²≥0. No division by q or zero-sublevel theorem is used.
Since ν_f>0, L_f>0. If λ≤ν_f/L_f, then
ell_B0(T_2)≤-ν_f/2, proving (S16).
This is an actual physical coefficient of the executed path, with a
known forward-data lower certificate. It is not a lower certificate
for the sum in (S14): T_0,T_1 and the remainder may interfere with it.

## 5. Exact canonical sign and all fixed derivative prices

The algebraic pointwise identity is
z-q Re(z conjugate(q))/(|q|²+λ²)
 =λ²z/(|q|²+λ²)+i q Im(z conjugate(q))/(|q|²+λ²).
Applying the entire current solver proves (S6). Combining its exact
phase expansion with R=H+D proves (S18), with no triangle inequality.

For any of the two observation Hilbert spaces Z=X or Yplus,
the separated Poisson kernel and smooth real m give
H=∫p_x q(x)m(x)dS_x as a Bochner integral.
Linearity in the second inner-product slot gives
(R,H)_(Z,R)=∫m Re(q〈R,p_x〉Z)dS.
For m from (S5) this is (S7). Its squared norm also has the exact
forward Gram expression

  ||H||Z²=∫∫m(x)m(y)
      Re[conjugate(q(x))q(y)〈p_x,p_y〉Z]dS_x dS_y.       (P25)

This retains the fixed Cartesian observer and the complete H² FF4
observer. Replacing (P25) by a diagonal or rotation-averaged kernel
would change the requested test. Expanding ||R-H||Yplus² gives (S8).

The physical derivative is -E_a(q_a m) from the zero moving-wall
trace with original p fixed. Therefore the derivative of the
master-X squared norm divided by two is -Π_λ.
This sign is different information from the boundary L² identity
Re∫conjugate(z)q m=∫[Re(z conjugate(q))]²/(|q|²+λ²)≥0.
No accepted bound compares those two signs. The prior outgoing
diagnostic GMadd14224bf777cc9 refutes the weakened scalar-plus-trace
inference but does not realize a legal inner material; it cannot
decide this actual sign either.

For completeness the costs of the actual specified m are finite
and source-linear. Let C_Y,j bound composition by Y_a and all its
inverse chart conversions, and let W_path,j bound
fν0·∇W0∘Y_u in C^j. Since W0|Σ0=0 and e0≤64e/47,

  ||z_a||Cj(Σa)
   ≤(64/47)C_Y,j[S_j+W_path,j/(4v0)]e=:Z_j e.          (P26)

All constants are native geometry or forward data, not a quotient
of the resulting profile by e. On fixed charts let Q_j bound q_a
and let d_j bound derivatives of |q_a|²+λ² of order j≥1.
For a derivative majorant of its reciprocal set
I_0=λ^-2 and

  I_j=λ^-2 Σ_(r=1)^j binom(j,r)d_r I_(j-r).             (P27)

This follows by differentiating D D^-1=1; choose the chart norm
as the sum over ordered derivatives, or include its finite
multiindex product constants in d_r.
A derivative majorant for Re(z_a conjugate(q_a))/e is
N_j=Σ_(r=0)^j binom(j,r)Z_r Q_(j-r).
Consequently
B_j(λ)=C_chart,j Σ_(r=0)^j binom(j,r)N_r I_(j-r)
bounds ||m||Cj/e. The same estimate gives the physical area/TV
price; directly |m|≤|z|/(2λ), so
||m dS_a||TV≤area(Σ_a)Z_0 e/(2λ).
All chart derivatives, q derivatives and small-λ losses remain.

These prices do not prove either Π_λ>0 or (S8). In particular no
new δ is chosen to make an inherited phase small and no new n,h
is chosen to pay C_S,λ or B_6. The regularization term G_(a,λ)
is kept EXACT in (S18). Any separate bound on it would still leave
the signed phase correlation and its original coefficients.

## 6. A necessary price test on the actual canonical collar path

This is a restricted necessary condition, not another conditional
H theorem or an executed update. Fix the actual new B_a, q_a and m.
If m=0, H=0 and the proposed path is stationary. Assume m≠0.

Choose a tubular collar of Σ_a with a fixed width ρ_a less than
one eighth of the current separation from D*, one quarter of its
complete outer reach, and the positive distance needed to stay
inside |x|<44/k. These are available positive numbers at the frozen
member. A fixed smooth cutoff χ realizes V_m=χ mν_a on this
complete collar. Define extension constants E_j so that
||V_m||Cj≤E_j||m||Cj in the fixed charts. E_j includes all
collar, normal, cutoff and chart derivatives.

Let M_6=||m||C6>0. Pick a fixed positive amplitude r_a so that
E_1 r_a≤1/4, E_0 r_a≤ρ_a/4, and the corresponding C²
perturbation is within a paid positive-reach/embedding neighborhood.
Also require K_a C_A r_a≤1/2, where K_a is the complete
current outer weak-inverse norm and
||A(V)-A(0)||≤C_A||V||C6 on that neighborhood.
The variational coefficients are
det(I+DV)(I+DV)^-1(I+DV)^-T and det(I+DV),
so C_A is an explicit polynomial/rational bound while
||DV||≤1/4. This gives a construction of r_a from finite
forward and geometric data, not an assumption about a successful
future output. Put θ_geo=r_a/M_6.

For 0≤θ≤θ_geo, Φ_θ=I+θV_m is a global ambient diffeomorphism:
the Lipschitz lower bound is at least 3/4, the map is identity
outside a compact set, and the inverse follows from the fixed-point
equation x=y-θV_m(x). The collar, its orientation and complete
topology are preserved. Its support misses D*, so the full inner
field, inverse, channels, mouths, roundings and six roots remain
exactly unchanged. The gap stays positive. Current reach is
preserved by the stated C² reserve; all observer domains stay fixed.
The current outer inverse is at most 2K_a by the Neumann series.

Let K=2K_a. The first and second derivatives of the full pulled
weak operator obey
||A'||≤a_1 M_6 and ||A''||≤a_2 M_6²,
where a_1,a_2 are explicit coefficient bounds on the above ball.
The original-plane load L_p is fixed because Φ_θ is identity
near the outer sphere. Differentiating as in (P11) gives

  ||w''||H1≤(2K³a_1²+K²a_2)||L_p|| M_6².              (P28)

Outside the collar the coefficients are unchanged and all
derivatives are outgoing homogeneous fields. Fixed interior
elliptic estimates between the collar and observer, followed by
the complete fixed-sphere Green map, give a constant C_obs
from the H¹ weak norm to the stated Yplus observation norm.
It includes the two full angular derivatives of FF4.
Therefore a valid complete constant is

  C_for=(C_obs/2)(2K³a_1²+K²a_2)||L_p||,               (P29)

enlarged if necessary for the finite fixed norm conversions.
Taylor's integral formula gives

  R_θ=R-θH+N(θ), ||N(θ)||Yplus≤C_for M_6² θ².         (P30)

This is the true original-plane forward response and not a freely
prescribed boundary update. For an additional sign check its
second Eulerian derivative at zero has trace
2mΛ_a(q_a m)+H_a m²q_a, obtained by differentiating the moving
zero trace twice. All complete DtN and curvature terms occur
in (P28)–(P30).

The reverse triangle inequality, the fact ||·||X≤||·||Yplus,
and the exact Hilbert identity give (S20):

  ||R_θ||X≥||R-θH||X-N_λθ²
          =sqrt(e²-2θA+θ²B)-N_λθ².

If ||R_θ||X≤γe, this forces
sqrt(e²-2θA+θ²B)≤γe+N_λθ².
The right side is nonnegative, so squaring is legitimate and
gives (S21). This is an actual necessary condition derived
with an upper Taylor error in the correct direction.
It neither says that satisfying it produces a successful step
nor supplies an optimal-control lower bound.

For the purely linear ray, if B>0 its unconstrained minimum
over θ≥0 occurs at θ=max(A,0)/B. Its squared value is
e²-max(A,0)²/B. Thus a strict linear-ray contraction requires
A>0, and a prescribed linear factor γ requires
A/(e√B)≥sqrt(1-γ²), in addition to any amplitude reserve.
This is a limiting audit of (S21), not a claim that A≤0 forbids
every nonlinear finite decrease.

Every fixed C^j cost on this path is finite and explicit:
displacement is θV_m; differentiating the inverse identity
gives
DΦ_θ^-1=(I+θDV_m)^-1 and higher derivatives as finite sums
of inverse first derivatives and θD^lV_m for l≥2.
Normal and physical-area changes use
DΦ_θ^-Tν/|DΦ_θ^-Tν| and
det DΦ_θ |DΦ_θ^-Tν|.
Composition and regraph on the finite collar atlas give the
corresponding finite chain-rule bounds, with denominators bounded
by 3/4 and the fixed chart Jacobian margins. Inserting (P27)
prices them by θ times finite expressions in B_0,...,B_j and e,
with polynomial factors on the fixed small ball.
Higher field/conormal seminorms follow by (P11) and full boundary
regularity with the required finite additional derivatives.
No all-order common analytic width or summable sequence is asserted.

## 7. Direct attempts, scope checks, and the precise unpaid quantity

First attempt: use positivity of the pointwise real projection to
pay the observed pairing. The complete formula is (S7)/(P25);
its kernel is nonlocal and includes phase. The positive boundary
integral is a different quadratic form. This attempt stops at
the actual correlation Re(q〈R,p_x〉X), with no sign comparison
provided by the source bounds.

Second attempt: use the optical scalar and source-linear transport
to make the entire phase harmless. The exact signed calculation
instead exposes the nonzero generated coefficient (P15) and its
observable certificate (P24), while retaining j0 and C_f(z0).
The cancellation of the first old-field phase is real, but it does
not cancel the inherited finite-source field. Even the explicit
O(e0³) remainder has constants outside the old e_* selection.
This attempt therefore does not pay (S18).

The already published outgoing diagnostic was checked at its exact
scope: it satisfies the scalar law and relative trace bounds while
the canonical density vanishes, but it lacks the legal inner-body
realization and full source (P1)–(P3). It is evidence against the
weakened inference only. No counterexample to the actual frozen
pair has been produced here.

The new positive result is the full actual phase normal form,
including the nonzero quadratic coefficient, exact current-Poisson
derivative, source-specific remainder prices, and the honest
necessary canonical-path condition. The first unproved physical
arrow is still a sign/size estimate for the complete correlation
(S7)/(S18) at the same frozen member. The alternative allowance in
TASK is met by deriving that first nontrivial actual coefficient
and the forward-data necessary price condition; no successful
canonical next step or invariant renewal is claimed.

