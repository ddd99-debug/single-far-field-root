from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
s='''# Actual-residual attack after the exponential-gap construction

This is the lead's post-req1 derivation. It is NOT included in req1 or covered by its eventual verdict. It tests the actual family (E), not freely prescribed angular loads. The original problem remains UNRESOLVED.

## 1. The exact residual being corrected

Fix a finite integer L>=1. Let q_t be the ACTUAL local regular source of the selected shell field phi_t in (E), and let q_t^[L] be its regular harmonic projection to degrees <=L about the origin. This finite regular series is a globally entire Helmholtz incidence. Let s_t^[L] solve the actual outgoing sound-soft exterior problem for the inner radial obstacle D_a(t) with incident q_t^[L]. Put U_t^[L]=q_t^[L]+s_t^[L] and

 R_t^[L](theta)=U_t^[L](rho_b(t,theta)theta).

The inner trace is zero exactly. This is a physical exterior solution and its actual outer trace, not a truncation offered as a same-far-field pair. At t=0, q_0^[L]=u_0,s_0^[L]=0,R_0^[L]=0. Standard local parameter differentiability here can be checked without a spectral assumption: on a fixed outer sphere enclose all inner obstacles, use the exact outgoing DtN there and the pulled-back elliptic Dirichlet problem in the bounded region. The base inverse exists by outgoing Dirichlet uniqueness (imaginary flux, spherical expansion, continuation); a small operator perturbation gives the inverse and its parameter derivative. Smooth data give the required boundary derivatives. Thus the following differentiation is of the actual outgoing problem.

Let T_L=(I-Pi_{<=L})p be the FULL missing plane tail. It is entire and not zero. The prescribed first field gives q'_0=p-u_0, hence (q^[L])'_0=Pi_{<=L}p-u_0. The difference between W and the Eulerian derivative of U_t^[L] has zero inner trace and incidence T_L. On the base inner sphere its exact separated solution is

 V_L(r,mu)=sum_(l>L) (2l+1)i^l [j_l(r)-j_l(a)h_l(r)/h_l(a)]P_l(mu).

All tail terms are retained; the regular plane and outgoing correction converge on their actual domains. Therefore differentiation of the moving outer trace gives

 (R^[L])'_0=-sum_(l>L)(2l+1)i^l d_l P_l,
 d_l=j_l(b)-h_l(b)j_l(a)/h_l(a).                    (R1)

For every l>=2, d_l!=0. Indeed otherwise the real determinant j_l(b)y_l(a)-y_l(b)j_l(a) vanishes, giving a nonzero radial Dirichlet eigenfunction at 1 in degree l on (a,b). If z=r f, compare -z''+l(l+1)z/r^2=z with the positive ground state -rj_1 of the l=1 equation. The identity integral(|z'|^2+(2/r^2-1)|z|^2)=integral(-rj_1)^2|(z/(-rj_1))'|^2>=0, followed by adding the strictly positive potential [l(l+1)-2]/r^2, excludes it. h_l(a)!=0 by the real Wronskian. Thus the l=L+1 coefficient in (R1) is nonzero. For each fixed finite L, the ACTUAL residual R_t^[L] is nonzero for all sufficiently small nonzero t. No uniform-in-L parameter interval is claimed.

## 2. A trace right inverse is not the actual Helmholtz correction

In (E), g_t=rho_b-rho_a=d0 exp(H_t) has no complex zeros. This removes the old paired-trace divisibility obstruction wherever the trace functions themselves are holomorphic. On a neighborhood of the real shell the explicit correction

 V_t(r,theta)=(r-rho_a(theta)) h_t(theta),
 h_t=-R_t^[L]/g_t                                  (R2)

has zero inner trace and outer trace -R_t^[L]. It therefore makes BOTH complete boundary traces zero. It is a well-defined real-spatial analytic correction near the shell. If the residual extended entire angular, (R2) would provide global angular holomorphic interpolation; such extension of the actual residual is not assumed.

Its exact Helmholtz defect in physical radial coordinates is

 (Delta+1)V_t=r h_t-rho_a h_t+(Delta_S h_t+2h_t)/r
                         -Delta_S(rho_a h_t)/r^2.  (R3)

This follows by applying partial_r^2+2r^-1 partial_r+r^-2 Delta_S+1 to r h_t-rho_a h_t. It keeps every angular derivative and the zeroth-order term. If the defect vanished on the whole shell, multiply by r^2 and fix theta: a polynomial in r vanishes on an interval, so its r^3 coefficient h_t is zero. That would give R_t^[L]=0, contradicting (R1) for small t!=0. Thus the explicit unit-gap trace interpolation fails the PDE on this ACTUAL nonzero residual.

This calculation does not prove that another full PDE correction is impossible. It identifies the first failed line in using the nonzero geometric gap alone as a radiation inverse.

## 3. Exactly what the bounded-shell repair returns

The entire set of Helmholtz corrections Z with inner trace zero and outer trace -R_t^[L] is

 Z=psi-U_t^[L],  psi in E_t complexified,           (R4)

where E_t is the actual three-dimensional shell eigenspace. One inclusion is immediate because psi has both zero traces. Conversely U_t^[L]+Z is a Dirichlet shell eigenfield, hence belongs to that FULL eigenspace. In particular Z=phi_t-U_t^[L] already solves the bounded-shell correction. Taking Z-V_t gives a zero-Dirichlet solution of the forced equation -(Delta+1)V_t. Thus this particular actual forcing has its bounded-shell Fredholm compatibility automatically; no arbitrary-load obstruction is being substituted for it.

By the exact inner/outer source reconstruction, the regular incidence of the completed field psi=sum c_j psi_j is precisely sum c_j q_j. Consequently (R4) yields a nonzero globally entire-incidence physical correction if and only if a nonzero coefficient vector belongs to A_t+i A_t. Its outgoing part is then the actual inner source. The trivial choice psi=0 removes the trial field and is not the required continuation. This explains exactly why solving the PDE defect with a bounded-shell inverse does not solve the entire-incidence problem: it returns the same finite-dimensional family of actual source moments whose global tail is still unclassified.

## 4. Further domain repair considered

For the affine family the new source-domain bound would need to improve from a logarithmic contracting enclosure to an enclosure of order |t| to reach the certified latitude crossings. No such estimate has been derived. The exponential-gap family removes those crossings without pretending that this improvement was proved. It gives a different actual nonlinear real geometry and its complete source domains, but it supplies no bound uniform in all radii for fixed t.

The tempting global interpolation argument has another domain requirement: although 1/g_t is entire angular, a physical outgoing source composed with an individual radius may have complex singularities; the new individual radii may vanish in Q. Thus a global holomorphic interpolation formula cannot silently assume the actual residual belongs to O(Q). Formulae (R2)--(R4) need only its actual analytic neighborhood of the real walls, and their PDE failure already occurs there.

No new abstract countermodel is needed. The actual finite incident approximation, its true outgoing response, the nonzero trace derivative (R1), the full defect (R3), and the complete solution set (R4) give the executable counterattack. They do not classify the actual all-mode tail of either family. The first open arrow is nonzero-parameter globally entire incidence with the full prescribed first field, or a justified coupled repair with its actual residual in the global radiation domain. All coefficient-one plane endpoint equalities remain downstream.

Reproduction: (R1)--(R4) follow from the displayed complete harmonic series and exact radial differentiation. No numerical residual is used. All source/family dependencies and their carrying proofs are in the phase007 S/P packet. This attack remains author-side until submitted as part of a subsequent carrying candidate.
'''
(p/'ATTACK.md').write_bytes(s.encode('utf-8'))
(p/'RESUME2.md').write_bytes(('Active checkpoint before independent verdict.\n\nComplete req1 is pending. The new inward source domain, actual affine crossing certificate and exponential-gap coupled repair are in S/P. ATTACK.md carries the subsequent actual finite-incidence residual test: unit-gap interpolation fixes both traces but fails Helmholtz; the full bounded-shell corrections are exactly psi-U^[L], hence global repair returns to A_t+iA_t. Original remains UNRESOLVED. No outgoing singularity at the complex crossings is inferred.\n').encode('utf-8'))
print('saved actual residual attack and resume')
