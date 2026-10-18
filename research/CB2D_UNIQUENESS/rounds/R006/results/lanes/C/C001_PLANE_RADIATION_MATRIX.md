# R006/C 001 — Full plane-annihilator radiation matrix and the transverse phase current

RH_MODE=RETHLAS_ONLY. Role: author. History: original task and listed local R005/R003 bodies. This is a complete symbolic necessary-condition calculation, not M or N2. The original preselected k,d, coefficient-one p, actual U=p+s and q are retained. No new physical illumination is introduced.

## 1. Statement and dependencies

Let Gamma be either complete physical zero wall of the hypothetical strictly nested original pair. Its normal nu points from its material toward the common exterior side; let tau=J nu be the counterclockwise unit tangent, s arclength, and nu_s=kappa tau. Put Q=|q|^2 and J_q=Im(conjugate(q) q_s). Every object is the trace of the SAME actual U. Define a_j=(partial_j-ik d_j)U, j=1,2.

The two-by-two real symmetric matrix

 B_Gamma = integral_Gamma { (nu tensor tau+tau tensor nu) J_q/2
                   -k (nu tensor d+d tensor nu) Q/2 } ds             (1)

satisfies the exact identity

 B_Gamma = (k^2/(8pi)) integral_S1 (theta-d) tensor (theta-d)
                                      |F(theta)|^2 dtheta.          (2)

It is positive definite. In particular, writing c=d.nu and b=d_perp.nu,

 integral_Gamma c b J_q ds
       = (k^2/(8pi)) integral_S1 (d_perp.theta)^2 |F(theta)|^2 dtheta >0. (3)

For the nested pair B_Gamma-=B_Gamma+ with the same RHS. The tensor equality retains all modes and resonances. The trace of (2) is exactly the old radiation-pressure formula and is REUSE. Formula (3) isolates a transverse phase-current constraint not explicitly given in the four mandatory R005 bearing drafts; no literature originality is asserted.

Dependencies actually read: original problem; R002 I/INTERFACE_CHECK at its restored frozen path for weak/source traces and annular equivalence; R005 B/M007, M008, M010; R005 math/M_PLANE_ANNIHILATED_CURRENT_007; R005 A/PHASE_AND_CURRENT_PROBE_002. Only the PDE, smooth traces, the exact far-field normalization, outgoing Green identity and F nonzero are needed for (1)-(3). C's audited conclusion is not used in this calculation.

## 2. Boundary jets

Since U=0 on a smooth wall, grad U=nu q. Differentiating tangentially gives Hess U(tau,nu)=q_s, because nu_s.grad U=0. Also d_s^2 U=0 and tau_s=-kappa nu give Hess U(tau,tau)=kappa q. Helmholtz on the wall gives Hess U(nu,nu)=-kappa q. Consequently

 a_j=nu_j q,
 partial_nu a_j=-kappa nu_j q+tau_j q_s-ik d_j q.          (4)

The original p is used exactly here and at infinity: (partial_j-ikd_j)p=0, so a_j=(partial_j-ikd_j)s is outgoing. This would fail for a general Helmholtz incident field. The coefficient one fixes the actual q and F; the differential identity itself is homogeneous and would also hold after a common nonzero scalar rescaling. It therefore cannot replace the coefficient-one normalization in a range argument.

## 3. Hermitian flux and all constants

For two outgoing Helmholtz fields a_i,a_j define

 H_ij=1/(2i) integral_Gamma [conjugate(a_i) partial_nu a_j
                              -a_j partial_nu conjugate(a_i)] ds.

Green's identity between Gamma and a large physical circle makes this equal to the circle value. If F_j is the complete far field of a_j, the specified normalization gives

 H_ij=(1/(8pi)) integral_S1 conjugate(F_i) F_j dtheta.

Indeed the leading product on radius r is 2ik times exp(-i pi/4)exp(-ikr)conjugate(F_i)/sqrt(8pi kr) times exp(i pi/4)exp(ikr)F_j/sqrt(8pi kr); after division by 2i and multiplication by r dtheta the factor is 1/(8pi). Standard differentiated outgoing expansion follows directly by differentiating the original smooth compact source layer; no incident derivative data are used.

Here F_j=ik(theta_j-d_j)F. Substitute (4). With A=Re(conjugate(q)q_s)=Q_s/2, the integrand becomes

 -i(nu_i tau_j-nu_j tau_i)A/2
 +(nu_i tau_j+nu_j tau_i)J_q/2
 -k(d_j nu_i+d_i nu_j)Q/2.

The imaginary skew term integrates to zero: in two dimensions nu_1 tau_2-nu_2 tau_1=1 and integral Q_s ds=0. This proves (1)-(2), including off-diagonal entries. It is incorrect to replace this Hermitian flux by the entrywise imaginary part of just one unsymmetrized cross pairing; cross volume terms would remain.

F is not identically zero, since zero F gives s=0 by Rellich/connected-exterior continuation and then p=0 on the nonempty complete wall, impossible for |p|=1. Continuity gives an open observation arc with |F|>0. For every nonzero complex vector v, v dot (theta-d) cannot vanish on an open circle arc: differentiating that trigonometric polynomial, or taking its three coefficients, would force v=0. Thus conjugate(v).B_Gamma v>0. This proves positive definiteness without any spectral assumption.

In coordinates d=(1,0), nu=(c,b), tau=(-b,c), the entries are

 B_22=integral cb J_q ds,
 B_11=-integral cb J_q ds-k integral cQ ds,
 B_12=(1/2) integral (c^2-b^2)J_q ds-(k/2) integral bQ ds.

The first entry gives (3); the trace gives
 -integral(d.nu)Q ds=(k/(4pi))integral(1-d.theta)|F|^2 dtheta,
exactly the previously read pressure identity.

## 4. Restriction to the SAME complex common-zero graph

This separate calculation has no new global-continuation claim. On any actual regular graph w=phi(z) in the original lifted common-zero S, set r=phi', A=U_w, B=U#_w and rho=B/A where A is nonzero. A prime means the derivative along that actual graph. For coordinates with d=(1,0), the real transverse derivative is v=partial_y U=i(U_z-U_w), with reflected companion v#=i(U#_z-U#_w). The full original phases are used, not their principal source blocks.

The Helmholtz equation and both zero equations give
 U_z=-rA, U#_z=-rB,
 U_zz=-(rA)', U#_zz=-(rB)',
 U_ww=A'/r, U#_ww=B'/r,
 U_zw=U#_zw=0 on S.

For alpha(f,g)=(g f_z-f g_z)dz+(f g_w-g f_w)dw, substitution yields

 alpha(v,v#)|S=(r^2-1)(AB'-BA')dz
              =(r^2-1)A^2 rho' dz.                     (5)

To verify, the dz contribution is r(r+1)(AB'-BA'); the dw contribution after dw=r dz is -(r+1)(AB'-BA'). Their sum is (5). No constant-rho hypothesis, division by the mixed defect Delta, or omission of lower-order source terms is made. The first expression remains meaningful where A vanishes. Ordinary local coordinates handle projection critical points; only the displayed graph chart assumes r nonzero.

On a positive physical outer-wall loop, the usual identity alpha(v,conjugate(v))=-2 Im(conjugate(v)partial_nu v)ds gives

 integral alpha(v,v#)=-k^2/(4pi) integral (d_perp.theta)^2 |F|^2 dtheta<0. (6)

Thus this current has a nonzero physical period on the original S. At mixed points (5) is complex-valued and has no sign. The physical identity does not identify a mixed contour with this loop or assert an angular-mean identity on a conditional subset E. In particular C's positive mixed mass does not permit deleting all remaining arrival contributions.

## 5. Exact stress test of a tempting topology closure

Potential next claim: the positive matrix (1), together with the old finite-type projective-phase condition, forces nonzero phase winding of q around a closed wall. This implication is FALSE as an abstract boundary-data statement.

On a circle of radius R take theta arclength/R, nu=(cos theta,sin theta), d=(1,0), 0<epsilon<1, a=kR epsilon, and

 Q(theta)=1-epsilon cos theta,
 q(theta)=sqrt(Q(theta)) exp[-i(a/2)cos(2theta)].           (7)

It is smooth and nowhere zero. Its phase is globally single-valued, hence has winding zero. Its phase derivative has exactly four finite-order critical points. Every fixed real projection of q has finitely many finite-order zeros (or no zeros), since its analytic nonconstant phase cannot equal a fixed value modulo pi on an interval.

Here J_q ds=Q(theta) a sin(2theta)dtheta. Odd trigonometric integrals vanish, while integral 2cos^2(theta)sin^2(theta)dtheta=pi/2. Therefore

 B_22=a pi/2,
 -k integral cQ ds=kR epsilon pi=a pi,
 B_11=a pi/2,
 B_12=0.

Thus B=(a pi/2)I is positive definite despite zero phase winding. This is solely a counterexample to the stated boundary-algebra implication. It is NOT asserted to be an actual source, to obey Sq=p, to arise from an annulus eigenfunction, or to provide a physical counterexample. It rules out only closing (2) by topological winding without a further actual-PDE input.

## 6. First unpaid arrow and next calculation

The first unpaid arrow remains the original one: full fixed-source constraints exclude positive original-mu mixed arrivals (or exclude the complete strict nested pair directly). Equations (1)-(6) add exact global restrictions, but their equality on both walls is compatible with annular Green conservation, and the mixed current has no known sign.

A concrete next test is to combine the exact meromorphic rho current (5) with the full source-collar mismatch Delta=qA(rho-bar(q)/q), retaining all source remainders, to determine whether any exact primitive or boundary transfer has a nonzero residual on the SAME S. Merely claiming rho nonconstant or repeating (6) is insufficient. The independent physical second attack will instead examine the annular phase-current equation and its vortex/boundary-degeneracy terms, so failure here does not force reuse of the old indefinite gauge-energy sign.

Reproduction: replay (4), the Hermitian pairing including its skew term, the far-field constant, (5), and the elementary integrals in (7). All evidence is symbolic. No computation, whole-problem verifier, Horizon, or independent nonauthor audit is claimed.

Terminal verdict: CHECKPOINT.

