# Complete second variation in real normal coordinates

AUTHOR_RESEARCH / preparation. This derives the actual physical Hessian terms
that any proposed attained fold must use. It does not construct a positive-t
fold, a new zero-control state or an extension beyond C095 SECTION.

Use k=1,d=e3, with original coordinates x=Oy/k restored at the end. Fix an
ACTUAL full-zero state (A,B,t,theta), closure(A) contained in B, c1=c2=0,
U=g+P_A[-g|A], g=(1-t)H(theta)+tp. Both normals point out of their materials.
Let a=partial_nuA U and b=partial_nuB U, without phase normalization here.
In base normal coordinates write X_i(s,y)=y+s h_i(y)nu_i(y)
+s^2 k_i(y)nu_i(y)/2+o(s^2). All speeds/accelerations are real. The following
identities are necessary for an actual C2 curve; the forward shape derivative
at a fixed legal chart also defines the indicated directional derivatives.
No existence of that curve or a C2 selected reduction is inferred.

Write W=partial_s U_s and Z=partial_s^2 U_s for Eulerian derivatives and
f=g_s, j=g_ss. Actual outgoing uniqueness gives

    W=f+P_A[-f|A-a h_A].

Let H_A,H_B denote sums of principal curvatures with these material normals.
On a complete zero wall, tangential derivatives of U's value vanish and the
Helmholtz equation gives partial_nunu U=-H_i partial_nu U. Differentiating
the entire inner zero value twice therefore gives

    Z|A=-a k_A-2h_A partial_nuA W+H_A a h_A^2.

Consequently the complete outer second-zero equation is

    -E(a k_A)+b k_B+M j+Theta(h,W)=0,                 (V1)
    Theta=E[-2h_A partial_nuA W+H_A a h_A^2]
          +2h_B partial_nuB W-H_B b h_B^2.           (V2)

Every derivative of W in (V2) is from that same complete outgoing first
response, including its incident f. There is no freely assigned outer
Cauchy datum. All angular degrees are retained. At a general conformal
coordinate curve, tangential transport and acceleration must be transformed
to these physical base normal coordinates, or explicitly added in that chart.
The area/projector/modulus derivatives enter a reduced Hessian through that
coordinate transformation and differentiation of its complete high-row solve;
(V1) is not a fixed finite-core Hessian with those terms discarded.

For theta=(u,v,chi,z), retaining v only when lawfully allowed, let D=partial_3-i.
H=e^{i(chi-z)}[-iH0(a_seed)J0(y+ze3)-i(u+iv)H3(a_seed)J3(y+ze3)].
Set K=H_u. Then H_v=iK, H_chi=iH, H_z=DH. The complete second source is

    j=(p-H)t_ss-2t_s sum H_j theta_j,s
       +(1-t)[sum H_j theta_j,ss
                  +sum H_jl theta_j,s theta_l,s].   (V3)

Here H_uu=H_uv=H_vv=0, H_chichi=-H, H_chiu=iK,
H_chiv=-K, H_chiz=iDH, H_zu=DK, H_zv=iDK, H_zz=D^2H.
These are derivatives of the true source, not diagnostic imaginary controls.
At t_s=0 the quadratic source terms in the final sum still remain.

The actual center has a second-order obligation. At center(A)=0 and with
its first derivative zero, differentiating N(A)=integral_A y3 gives

    ell_A(k_A)=-|A|^{-1} integral_boundaryA
                  [nu_A,3+H_A y3] h_A^2 dS,         (V4)
    ell_A(h)=|A|^{-1} integral_boundaryA y3 h dS.

Proof: normal coordinates have volume Jacobian 1+H_A r+O(r^2);
integrate (y3+r nu_A,3)(1+H_A r+O(r^2)) up to
r=s h_A+s^2 k_A/2. The denominator |A_s| contributes no second term when
N(A)=N_s(A)=0. Thus imposing ell_A(k_A)=0 without the quadratic right side
would change the physical centering constraint. The recovered z_ss is a
true source-coordinate acceleration, not another independent incident load.

An exact attained-state calibration is available at t=0: keep the two seed
spheres fixed and vary u,v,chi with z=0. Every such admitted seed source is a
combination of the exact degree0 and degree3 shell fields. Hence h=k=0,
M f=M j=0, and (V1)-(V4) hold identically, with all the displayed source
derivatives retained. Those parameter directions do not exhibit a nonzero
fold Hessian for t. A plane-activation tangent requires the actual seed
compatibility C(u)(cos chi,sin chi)=0 and its complete infinite wall speeds.
It cannot be replaced by this fixed-sphere auxiliary family.

First open use: identify an ACTUAL positive-t zero-control candidate and a
proved C2 local reduction, evaluate (V1)-(V4) after the complete high-row solve,
and bound the resulting source-specific fold numerator and its sign. The old
continuous SECTION and the supplied minors alone do not supply that point,
regularity or sign. This is missing evidence, not impossibility of passage.
