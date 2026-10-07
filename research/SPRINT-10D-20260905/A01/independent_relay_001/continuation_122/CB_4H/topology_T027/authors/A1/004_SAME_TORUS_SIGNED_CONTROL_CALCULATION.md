# C122 A1 — signed nonrigid controls on the SAME torus, v001

This continues 001; it does not replace the object with a sphere, ellipsoid, artificial source or independently loaded field. Author calculation only. No peer output read.

## Exact four-parameter material and complete normal geometry

Fix L=4/k. Write q=(a,b,z0,tau) near q0=(L/4,L/3,0,0), and

    X_q(chi,phi)=(L+a cos chi)e_r(phi)
                +[z0+b cos(3(phi-tau))+a sin chi] e3.

The material fills the circular meridian disks of radius a. Parameters are REAL with both signs of change permitted. Take a>0, a<L, b>0, and restrict tau to a small interval to remove the known 2pi/3 coordinate redundancy. Each whole material, whole boundary and own exterior remains connected by the explicit vertical-shear diffeomorphism of 001. A fixed Sigma=partial B_(10/k) contains a sufficiently small neighborhood of these shapes and their compactly supported transport maps. No two distinct analytic surfaces in this parameter neighborhood share an open wall: local analytic agreement would continue to whole-boundary agreement, and the meridian disk centers/radii then determine these local parameters.

At tau=z0=0 put rho=L+a cos chi and

    N=sqrt(1+(3b sin chi sin(3phi)/rho)^2).

The material-outward unit normal and area are exactly

    nu=[cos chi e_r + (3b/rho) sin chi sin(3phi)e_phi + sin chi e3]/N,
    dS=a rho N dchi dphi.

The FOUR actual normal speeds for parameter increments A,B,H,T are

    v_n=[A+B sin chi cos(3phi)+H sin chi+3bT sin chi sin(3phi)]/N.  (3)

Both tangential transport and area are thereby accounted for in the geometry. Formula (3) is NOT four freely chosen complex boundary loads.

## First actual response cancellation test

Let U_q be the actual original-p total field and zeta=partial_nu U_q0 on its whole wall. Let V be the outgoing Eulerian field derivative for an increment (A,B,H,T). Its boundary value is exactly -zeta v_n. This follows by differentiating the entire identity U_q(X_q)=0; the tangential derivative of the zero boundary trace is zero. The original coefficient-one p is held fixed.

For the rigid entries there is an additional exact field formula:

    V_H=(ik-partial_z)U_q0=(ik-partial_z)s_q0,
    V_T=-partial_phi U_q0=-partial_phi s_q0.

They are outgoing, since these operators annihilate the original incident wave. The nonrigid entries V_A,V_B solve the actual outgoing exterior problem with the boundary traces supplied by (3), not auxiliary illuminations.

The physical zeta cannot vanish on an open wall patch: zero value and normal derivative allow extension by zero as a weak Helmholtz solution across that patch; interior analyticity and connectedness would give U=0 on its exterior, contradicting p+O(1/r). Therefore {zeta!=0} is dense on the wall. Pointwise zero sets of zeta are fully retained; division by zeta is never used.

Suppose the COMPLETE trace Tr_Sigma V is zero. Outgoing uniqueness outside Sigma and continuation through the original whole exterior imply V=0, hence zeta v_n=0 on the whole wall. Density gives v_n=0 everywhere. Set chi=0 in (3): A=0. Set chi=pi/2: B cos(3phi)+H+3bT sin(3phi)=0 for all phi, whence B=H=T=0. Thus the four actual full-response columns are real-linearly independent in H^(1/2)(Sigma;C), for this explicit nonaxisymmetric handled torus at every k>0.

This is the first failure of radius/corrugation compensation of the screw mismatch: the latter's normal profile is outside the real span of the two nonrigid profiles. It does not assume a nonvanishing lower bound for zeta, a simple shell spectrum, an inverse of a real infinite-dimensional shape map, or a small-size condition.

## Exact correlated compensation quantity

Let H=H^(1/2)(Sigma;C), used as a real Hilbert space. Set C_A=Tr V_A, C_B=Tr V_B, C_H=Tr V_H and C_T=Tr V_T. For any prescribed nonzero rigid vector (H0,T0), put W=H0 C_H+T0 C_T. The actual best first-order radius/corrugation compensation is governed by the full Gram matrix

    G_ij=Re<C_i,C_j>_H, i,j in {A,B},
    c_i=Re<C_i,W>_H,
    min_(A,B in R) ||W+A C_A+B C_B||_H^2
       = ||W||_H^2-c^T G^{-1}c > 0.                      (4)

Positive definiteness and strict inequality follow from the proved FOUR-column independence, not a sampled matrix or numerical residual. Every l,m contributes to these exact H inner products. Their values have NOT been numerically computed. Equation (4) shows why the apparent extra signed knobs do not erase the actual correlated screw response to first order. It is an obstruction, not a constructed beneficial step.

## Scope

The derivative theorem is author-derived and will receive a finite nonlinear justification in the next numbered record. Alone it supplies neither global uniqueness nor a useful correction toward a non-diagonal pair. No inherited C095 degree or C121 source cost is used. Global finite changes of a,b remain the unresolved construction route on this SAME object.
