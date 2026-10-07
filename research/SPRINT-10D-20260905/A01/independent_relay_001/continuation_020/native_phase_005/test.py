from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('ACTUAL_TEST.md',r'''# Further attack on the actual analytic spectral family

This work continues while req1 is being independently checked. S.md, P.md and req1 remain unchanged.

## 1. What the actual density estimate gives

For the analytic z=0 family, let psi_j(t) be the real Schur basis and sigma_j its actual outer normal densities. The density integrals give real matrices, in a real orthonormal harmonic basis,

 R_l,mj(t)=-integral y_l(|y|) Y_lm(yhat) sigma_j(y) dS,
 I_l,mj(t)= integral j_l(|y|) Y_lm(yhat) sigma_j(y) dS,
 Q_l(t)=R_l(t)+i I_l(t).

All low and high terms are retained. If r_min=min_Gammab |y| and r_max=max_Gammab |y|, bounded smooth densities give, up to harmless polynomial factors,

 ||R_l(t)||/(2l+1)!! <= C(t) r_min^(-l)/(2l+1),
 ||I_l(t)|| <= C(t) r_max^l/(2l+1)!!.

The first estimate gives a finite local radius, not the zero limsup required for entire incidence. The second is sufficient for an entire field: Im of the outgoing kernel is sin(|x-y|)/(4pi|x-y|), entire in x dot x and globally regular. This is an actual-source estimate; it is not a chosen bad boundary residual.

## 2. Complex eigenfield mixing cannot hide a real tail failure

For real coefficient vectors a,b and c=a+i b, write q_j=r_j+i h_j, where r_j=Re q_j on real x and h_j is globally entire by the preceding kernel identity. Then

 Re sum c_j q_j = sum a_j r_j - sum b_j h_j,
 Im sum c_j q_j = sum b_j r_j + sum a_j h_j.

Hence the complex combination has an entire incident extension iff BOTH real combinations sum a_j r_j and sum b_j r_j extend. The admissible complex subspace is the complexification of the real subspace

 A_t={a in R^3: limsup_l (||R_l(t)a||/(2l+1)!!)^1/l=0}.

Equivalently, for every R>0, the nondecreasing quadratic sums

 sum_(l<=N) (R^l/(2l+1)!!)^2 ||R_l(t)a||^2

stay bounded as N tends to infinity. These matrices retain the complete signed products between eigenbasis columns before the norm is formed. Testing finitely many N cannot certify membership. A physical fixed-plane pair requires dim_R A_t>=2, since real and imaginary parts of a plane plus an outgoing field are independent on the shell (otherwise a phase rotation would be real throughout the connected exterior, contradicting its plane asymptotics).

The present estimates do not prove dim A_t>=1 or dim A_t=0 for the analytic family. Neither the finite-dimensional spectral inverse nor analyticity in the parameter supplies the missing uniform-in-l estimate. I have not fitted a cutoff and called it a range certificate.

## 3. A stronger counterattack on the ACTUAL flat-bump family

The nonanalytic perturbation in P.md in fact excludes EVERY nonzero physical common field, not only the selected eigenfield with nonzero normal derivative. Here is the direct local argument.

At fixed t!=0, let rho_ref(theta)=b+t v_b(theta)+theta^T C_*(t,z(t))theta, analytic near theta=e_x. In local coordinates s=theta_z,u along the equator, z=r-rho_ref(theta), the outer wall is z=eta exp(-1/s^2) for s>0 and z=0 for s<=0, eta=z(t)>0. The coordinate map is a real analytic diffeomorphism near the point. If an analytic function V vanishes on this wall, write its convergent expansion in z. Vanishing on the open s<0 part first gives V(s,u,0)=0 identically. If V is not identically zero, let m>=1 be its lowest nonzero power of z, so V=z^m A with analytic A and A(s,u,0) not identically zero. On s>0, A(s,u,eta exp(-1/s^2))=0. Thus A(s,u,0)=-eta exp(-1/s^2) B(s,u,eta exp(-1/s^2)) for an analytic, locally bounded divided difference B. The right side and every s derivative tend to zero at s=0, for every u in an interval. The analytic A(s,u,0) therefore has every Taylor coefficient in s equal to zero, hence is identically zero near that interval. Contradiction. Thus V is the zero germ.

Any entire incident plus outgoing field for the INNER obstacle is analytic in a neighborhood of this outer point. The outer zero wall forces it to be the zero germ and then zero throughout the connected exterior, regardless of its normal derivative or eigenfield choice. A nonzero entire incidence cannot have its negative outgoing everywhere: the only globally entire outgoing Helmholtz solution is zero. Therefore this particular exact spectral bump family has A_t={0}; it admits NO nonzero entire-incidence common physical field. This conclusion concerns the actual coupled shell, source densities and any eigenfield, and needs no global radial complex extension. It does not transfer to the unmodified analytic family.

## 4. The actual analytic-family pure-plane endpoint test

At t=0 the regular q_j associated to the real basis e_j=j_1(r)theta_j are exactly e_j. Thus their complete degree-one coefficient matrix is invertible. It stays invertible for small t by smooth density dependence. If ANY eigenfield in the three-dimensional actual eigenspace had local incidence p, its three degree-one coefficients would determine its coefficient vector c(t) uniquely, continuously and boundedly. The monopole coefficient vector of the q_j is zero at t=0 and tends to zero. Its product with bounded c(t) therefore tends to zero, whereas the plane's monopole coefficient is the fixed nonzero sqrt(4pi) in the normalized basis. Hence the exact coefficient-one plane is absent on this entire small spectral family. This uses exact coefficients and continuity, not a numerical threshold. It is consistent with, and does not prohibit, an auxiliary curved-incidence path that must travel a nonlocal distance to reach p.

## 5. Route decision and first remaining implication

The actual real-shell nonlinear eigenproblem is solved. The explicit flat nonanalytic repair fails for all nonzero physical fields. The analytic spectral family is retained as the strongest unexcluded construction. Its actual real moment subspace A_t remains unclassified at nonzero t; no unrestricted complex mixing, parameter Taylor matching, or local analytic estimate closes that step. A successful proof must estimate the complete R_l(t) for the exact C_*(t,0) and exact Schur eigenbasis, or alter the coupled construction and prove its physical incidence range. This is the next substantive arrow, not an inverse on arbitrary residuals.
''')
put('RESUME2.md',r'''# Live phase005 checkpoint, not terminal

req1 is active at the native independent verifier. Its exact S/P strings and request are unchanged. The selected candidate gives an exact six-control nonlinear shell family, source moment iff, and a selected-eigenfield bump obstruction. ACTUAL_TEST.md develops a stronger all-eigenfield flat-bump obstruction, the real entire-extension subspace, and an actual finite-head exclusion of the pure plane near the dipole base. These further assertions have not yet been independently verified. The analytic family's infinite moment tail is still unresolved.
''')
print('saved actual-field counterattack and live resume')
