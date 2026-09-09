# Current bounded route, saved before completion

Original objective unchanged. Initial judgment was saved before old proof and literature exposure.

Target: every Dirichlet eigenfunction on any real ellipsoid extends to a globally regular real-space Helmholtz solution; then exclude whole ellipsoidal zero boundaries compactly contained in a physical exterior.

A direct commuting-operator/hyperbolic-continuation route has appeared. It does not assume completeness of separated ellipsoidal functions.

Let A=diag(a_1,a_2,a_3)>0 contain squared semiaxes and E={x^T A^-1 x<1}. Put L=Delta+k^2 and

    K=sum a_i partial_i^2+sum_(i<j)(x_i partial_j-x_j partial_i)^2.

Then [L,K]=0 and K=div[(A+|x|^2 I-xx^T)grad].
On boundary E let h=|A^-1 x| and nu=A^-1 x/h. The tensor C=A+|x|^2 I-xx^T has C nu=|x|^2 nu there, while div C=-2x.

For a smooth Helmholtz u with zero trace, Hess u tangent equals q II and u_nunu=-H q. With II(v,v)=v^T A^-1 v/h, the boundary value of Ku reduces to

    q [tr((A-xx^T) A^-1)/h-2x dot nu]
      =q [2/h-2/h]=0.

Therefore K preserves the finite-dimensional Dirichlet eigenspace at k^2 and is symmetric there by integration by parts. It has a finite orthogonal eigenbasis Ku=lambda u.

Define P=K-|x|^2 L. Its principal matrix A-xx^T becomes I-yy^T under x=A^(1/2)y. Outside |y|>1 the radial direction is hyperbolic and the angular directions are elliptic. In polar y=(s,theta),

    (P-lambda)u
      =(1-s^2)u_ss+(2/s-2s)u_s+s^-2 Delta_S2 u
             -k^2 s^2(theta^T A theta)u-lambda u.

Thus s>1 can act as a time variable; all finite strips away from 1 have a standard strictly hyperbolic equation on compact S^2.

If initial u is continued analytically across the ellipsoid to a small collar, solve this hyperbolic equation from a sphere s=s0>1 to every finite s. To retain Helmholtz note

    [L,P]=-(4x dot grad+6)L.

Hence v=Lu satisfies (P-lambda-4x dot grad-6)v=0; its Cauchy data vanish in the initial collar, so hyperbolic uniqueness should force v=0 globally.

Open checks at this save point:

1. Exact analytic-boundary regularity plus local exterior collar extension for every smooth eigenfunction, with applicable primary statement.
2. Fully written smooth global hyperbolic existence/uniqueness on compact angular slices, including the lower-order commutator equation.
3. The finite eigenspace K-invariance and symmetry calculation with exact boundary signs.
4. Patching, arbitrary equal axes, and precise physical implication.

Preliminary searches did not find an old matching proof in c007/c009/c010; a targeted keyword search across remaining published relay files is pending. No claim of literature novelty is made. No native verifier, B, Git, installation or additional worker has been used.
