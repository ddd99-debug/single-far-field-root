# A2 independent reconstruction of the SAME physical object

CLAIM_ID=A2-RECONSTRUCTION-001, version 001. This is author derivation and setup, not a carrying CB conclusion. Original k>0 and d are restored by a fixed rotation taking d to e3; all formulas retain k. L=4/k and p=exp(ikz), coefficient exactly one.

## Geometry, real controls and actual field

Let c_q(phi)=z0+b cos(3(phi-tau)) and

    D_q={(rho,phi,z):(rho-L)^2+(z-c_q(phi))^2<a^2}, 0<a<L.

At fixed phi the material is the full meridian disk. Its map from a standard solid torus is a vertical shear with a radial cutoff vanishing near the axis. This gives a smooth global diffeomorphism, hence connected whole material, whole boundary and own exterior. This is a handled CB family. It does not represent arbitrary CB.

Put X=(L+a cos chi)e_r+(c+a sin chi)e_z, rho=L+a cos chi and

    N^2=1+(c'(phi) sin chi/rho)^2.
    nu=(cos chi e_r-c' sin chi/rho e_phi+sin chi e_z)/N,
    dS=a rho N dchi dphi.

For a REAL increment (A,B,H,T), differentiating X and taking its normal component gives

    v_n=[A+sin chi{B cos(3(phi-tau))+H+3bT sin(3(phi-tau))}]/N.

These are real motions, not boundary loads. The actual field is U_q=p+s_q on its own G_q, with all walls zero and only s_q outgoing. For fixed Sigma containing the selected parameter set, retain the full H^(1/2)(Sigma;C) response and the nonzero outer load (dr-Lambda_out)p.

The actual Eulerian derivative V is outgoing and has full-wall trace -v_n partial_nu U. The latter normal derivative has no open zero patch: weak zero extension across such a patch and Helmholtz continuation would kill U in connected G_q, inconsistent with its incident plane. If the full outer trace of V vanishes, all-mode exterior uniqueness gives V=0 and density of nonzero normal data gives v_n=0. At chi=0 this gives A=0; the constant, cosine and sine coefficients at chi=pi/2 give B=H=T=0 when b!=0. Thus the local four-column rank is reconstructed. It is preparation only; no finite global shape inverse follows.

## Finite covariance and complete response

For q=(a,b,z0,tau), rigid covariance at the fixed original p gives

    f_q(mu,phi)=exp(ik z0(1-mu)) f_(a,b,0,0)(mu,phi-tau).

The exact C3 symmetry forces m outside 3Z to vanish. All polar content of every retained m remains. Thus same data is exactly

    exp(ik z1(1-mu)-im tau1) f_m^(a1,b1)(mu)
      =exp(ik z2(1-mu)-im tau2) f_m^(a2,b2)(mu)

for all m in 3Z and all mu. A nonzero axial translation at fixed a,b cannot satisfy it: each nonzero phase factor has only isolated mu zeros, so continuity would kill every f_m; zero scattering contradicts |p|=1 on the wall. No estimate in H^(1/2)(Sigma) is inferred from a far-field norm.

The exact full-wall combined-layer system in A1/006 remains the actual response definition: (I/2+K-i eta S)mu=-p on the complete wall, eta>0, and the full far field is (4pi)^-1 integral[-ik hat x.nu-i eta]exp(-ik hat x.y)mu(y)dS. The density mu is determined, never a free physical complex control. The PDE argument below does not depend on choosing this layer representation or an unevaluated layer inverse.

## Independent reconstruction of the mixed shell operator

In coordinates rho=L+r cos chi, z=c(phi)+r sin chi define

    Z=sin chi partial_r+(cos chi/r)partial_chi,
    Y=cos chi partial_r-(sin chi/r)partial_chi,
    T=partial_phi-c' Z.

The physical Cartesian/cylindrical derivatives are partial_z=Z, partial_rho=Y, and the angular derivative at fixed rho,z equals T. Since Z and the coordinate partial_phi commute,

    T^2=partial_phi^2-2c' Z partial_phi-c'' Z+(c')^2 Z^2.

Hence the exact equation is

    [partial_r^2+r^-1 partial_r+r^-2 partial_chi^2+rho^-1 Y
      +rho^-2 T^2+k^2]U=0.

The Euclidean measure is r rho dr dchi dphi. Its exact energy is

    integral [|partial_r U|^2+r^-2|partial_chi U|^2
               +rho^-2|T U|^2] r rho dr dchi dphi.

The specified p is exp(ik[c(phi)+r sin chi]); Zp=ikp, Yp=0 and Tp=0, so the equation is satisfied exactly. Neither the mixed terms nor the Jacobian/mass are removable. At a constant-r zero wall the physical conormal is N partial_r U, with N^2=1+c'^2 sin^2 chi/rho^2. This recovers A1/006 without accepting its status.

## Finite different-radius/corrugation domain

For two common-z0 members, put delta(phi)=c2(phi)-c1(phi) and

    A_delta^2=b1^2+b2^2-2 b1 b2 cos(3(tau2-tau1)).

They are strictly nested precisely when a2-a1>A_delta (a1<a2). In the SAME coordinates centered on c1, the exact comparison shell is

    a1<r<R(chi,phi),
    R=delta sin chi+sqrt(a2^2-delta^2 cos^2 chi).

The inequality guarantees the positive smooth root is greater than a1. The mixed operator just derived, with c=c1, is unchanged; the outer boundary is this actual variable graph. For a common centerline delta=0, R=a2 and this reduces exactly to A1/006. At nonconstant R no constant-r normal formula is substituted for the actual normal.

## Reconstructed old contact screen and scope

The FULL C033 proof permits exposed equal-normal tangency only for locally identical walls and requires a constant rational angle on each exposed transverse circle. For equal radii, a zero of delta gives exposed equal normals at rho=L+a by radial escape. For 0<delta<2a, the outer intersection has u=sqrt(a^2-delta^2/4), rho=L+u and z=(c1+c2)/2. Its normals are u e_r +/- (delta/2)e_z with the respective azimuthal terms -delta c1'/(2rho) and +delta c2'/(2rho). At the two extrema of a nonconstant one-harmonic delta, c1'=c2'=+/-w, and the angle is 2 arctan[(delta/(2u))sqrt(1+w^2/(L+u)^2)], strictly increasing in delta. This reconstructs A1's equal-radius screen in its stated range. It says nothing blanket about all transverse contacts or hidden fluid.

## First open arrow after reconstruction

Finite different-radius matching is still unpaid. The next record attacks a source-specific constraint on the actual full nested shell eigenspace, including corrugation differences. It will not assign free shell coefficients, assume simple eigenvalues, truncate m or polar orders, or identify coefficient tails with solution-tail estimates.
