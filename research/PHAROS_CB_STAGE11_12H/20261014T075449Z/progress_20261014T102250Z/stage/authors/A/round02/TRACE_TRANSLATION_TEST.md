# A complete trace over the three original translation derivatives

Stage11r2 A02. AUTHOR_UNVERIFIED. This is an additional calculation inside
the same whole author work, not a new fact or independently accepted step.

## 1. Why this test and its full source

The fixed-incidence test has a first coefficient proportional to
(d.nu_1)^2-(d.nu_2)^2. The following different complete-source pairing
cancels that obstruction without choosing a different incident wave.
Fix any orthonormal basis z_1,z_2,z_3 of R³ and define

 v_(i,r)=(partial_(z_r)-ik(d.z_r))U_i,
 f_(i,r)=(z_r.nu_i)q_i, r=1,2,3.

These are THREE mathematical derivatives of the SAME actual U_i. Since
the differential operators annihilate the SAME coefficient-one p, all
v_(i,r) are outgoing. Their complete source is

v_(i,r)=-(partial_(z_r)-ik(d.z_r))S_iq_i throughout G_i.

Their common FF4 columns are ik[z_r.(theta-d)]F(theta), obtained by
differentiating the original compact-source representation. No additional
illumination or measured column is supplied. The sum of their radiation
norm integrands is k²|theta-d|²|F(theta)|², but the radiation part cancels
from each Hermitian antisymmetrization and does not sign (T2).

Their normal derivatives, with all original source terms, are

 Lambda_i f_(i,r)=(z_r)_T.grad_Gamma_i q_i
       -Hcurv_i(z_r.nu_i)q_i-ik(d.z_r)q_i.                    (T1)

For the SAME a_epsilon,b_epsilon, sum the three scalars (1.1) of the
whole manuscript. Call the result A_epsilon^tr. Its exact kernel is
the original own H_i(x,y) multiplied by nu_i(x).nu_i(y), and all
source phases, both wall signs and both complete own responses remain.
For each r, the forced correction is
L Y_(i,r)[h]=C_h v_(i,r), Y|Gamma_i=0, and

 A_epsilon^tr=-sum_(i,r)omega_i Im integral_G_i
       [V_(i,r)[a] C_b v_(i,r)-V_(i,r)[b] C_a v_(i,r)],         (T2)

where V_(i,r)[h] has outgoing full trace h conjugate(f_(i,r)).
This is the complete original-source pairing, not an assumed common
auxiliary solution on E. The full Calderon relation (9.2)--(9.5)
holds component by component with (T1).

## 2. The first cancellation and the retained curvature term

The sum over r of both squared normal factors equals one. Thus the
epsilon^N term is EXACTLY zero for this trace. Its next term is

 A_epsilon^tr=epsilon^(N+1) L1tr
                  +epsilon^(N+2)log(epsilon_0/epsilon)Llogtr
                  +O(epsilon^(N+2)),                         (T3)

with the same full-tail control as the whole manuscript. Put
M=(m+1)L_nm-(n+1)L_mn, D=L_nm-L_mn, T=T_nm. Then

 L1tr=alpha beta n m integral h_n h_m Omega
  {2tau(a-e)M+[3tau(x+y)+2(a'+e')]D
                         -Delta u[x-y+2(a+e)]T}ds.           (T4)

Indeed sum_r(z_r.nu_i)d_(i,j;r)=c_(i,j), where
c_(1,j)=-(j+1)e and c_(2,j)=(j+1)a, because nu_i.nu_(i,t)=0.
Summing all three terms of (5.2) yields (T4). No coefficient is
declared zero merely because the principal term canceled.

## 3. Full simplification of the logarithm

Here the matrix residue has a further cancellation that can be computed
completely. In the notation (4.3), put r_1=-e, r_2=a and

 w_(i,j)=nu_(i,t)+(j+1)r_i nu_i.

The traced two-component source vectors are h_j(w_(i,j),nu_i).
All derivatives in the residue act on these vector fields as well as
on h_j and the test weights. These frame derivatives cannot be suppressed.
On each wall set kappa=kappa_i, S=S_i, B=B_i, C=C_i and r=r_i.
Its orthonormal frame (T,E,nu) obeys

 T'=kappa E-Snu, E'=-kappa T-Bnu, nu'=ST+BE,
 nu_t=BT+CE.

Write c_j=(j+1)r, H0=B²+C², Z=B(S+C). Direct contractions give

 w_n.w_m=H0+c_n c_m,
 w_n.w_m'=H0'/2+(c_m-c_n)Z+c_n c_m',
 w_n.nu'=Z, nu.w_m'=c_m'-Z, |nu'|²=S²+B².                   (T5)

Contracting the matrix R_i from (6.1) therefore gives a scalar
differential operator O_nm^i of the form

 O_nm^i=(1/8)partial_s^4+P_i partial_s²+Q_i partial_s
                                          +multiplication,
 P_i=(H0+c_n c_m)/2+kappa(c_n+c_m)/2
                                   -3(S²+B²)/4-E_i,
 Q_i-P_i'=Delta[B r(4C-S)+kappa r']/2.                      (T6)

For example the nu-contraction of partial_s^4 contributes
-6|nu'|² partial_s²-6(|nu'|²)'partial_s before division by 8;
the b1 terms contribute b1(c_m-c_n)partial_s. These, (T5), and
b1=B(C-3S/2) account for every derivative term in (T6).
Its multiplication part cancels from the skew test exactly.
The fourth derivative has the same coefficient on both walls and
cancels in their signed difference. Define the explicit function

 P_nm=3(x²-y²)/4+[4-(n+1)(m+1)/2](a²-e²)
                                      -(N+6)(ay+ex)/2,
 Q_nm={tau(ey-ax-16ae)-x e'-y a'}/2-u P_nm.                (T7)

Then P_1-P_2=P_nm, and after the complete periodic integration by parts,

 Llogtr=-(2 alpha beta n m Delta M_n M_m/pi)
                                integral h_n h_m Omega Q_nm ds. (T8)

To check the last integration, for any scalar operator P partial²+Q partial
its skew on A h_n and B h_m equals
integral h_nh_m Omega[Q-P'-Delta u P]. Substitution of (T6) proves
(T7)--(T8). The named default-tier finite symbolic check
stage11r2a_a02_trace_check.py checks the two polynomial simplifications;
(T5)--(T6) supply their written verification.

For the assigned primitives, h_nh_m Omega=(I_R J_nm'-J_nm I_R')/|tau|.
Thus the new renormalized complete-source scalar tests the explicit
weight Q_nm/|tau|, while the original B logarithm tests the constant
sign(tau). The trace removed the explicit squared-incidence factors
and the fourth longitudinal derivative from the logarithmic comparison.
The original fields, amplitudes and geometry still depend on the fixed
incident wave. The trace did not
turn that remaining weight into a constant or a positive square.

## 4. Complete cross-wall and sum-source payment

The trace still sums own-exterior diagonal maps; it does not create the
cross-wall blocks of B. For that same B the signed diagonal logarithms
cancel, both cross blocks are Cnm sigma_n/(2pi)int h_nh_m tau Omega,
and its lambda=-1 sum source is precisely (8.3) of the whole manuscript.
None is a term in (T2) without an additional comparison of the full
Green responses. The whole original source of (T2) is stated in (T1)
and the preceding volume formula; all complementary own fluids remain.

Consequently this additional test is evaluated through the relevant
logarithmic scale, including the retained curvature power. It supplies
the new complete source relation (T2)--(T8), but it has not removed a
surviving physical freedom. Neither A_epsilon^tr=0 nor a sign of it
follows from the single given far-field column. No positive assertion
about the missing comparison is made, and its possible truth is not
called refuted. The all-zero periodic-coefficient branch is included.

A further local coefficient alone would not resolve this gap. The
specific remaining obligation is a full two-wall comparison of (T2)
with the explicit cross blocks in (8.2)--(8.3), or an independent source
estimate for the difference. This calculation leaves a precise weight
Q_nm and complete true-fluid loads for such a comparison; it does not
license deleting them.
