# Independent reconstruction — saved before A07 author proof exposure

PHAROS, nonauthor advice only. This is not native verification. Initial exposure: the user assignment, administrative controls, A07 STATEMENT.md, and accepted aa913544e84338bb and ca96da6a801f83a9 at the exact ranges in READ_LOG.json. I have not yet opened A07 WHOLE_PERIODIC_TRANSFER.md, NEW_TRANSFER_AND_SOURCE_CONSUMER.md, or its certificate. The following is reconstructed from those inputs; the proposed Phi and source-residue formulas have only been seen as assertions in A07 STATEMENT.

## What the accepted inputs reconstruct

Use precisely the actual smooth exposed orthogonal closed curve, nowhere-zero real tau, psi(L)=0, full D0, and P identically zero. The physical unit plane, both complete own-exterior fields, and every original wall coefficient remain fixed. Let rho_r=w^r/tau and define

    A_r f = tau(f' + 2r u f),       u=delta/tau,
    T_r g = w^(-r) integral_0^s rho_r g.

Then rho_r A_r f=(w^r f)', and A_r T_r g=g. A smooth periodic inverse exists precisely when integral_0^L rho_r g=0. Its complete family is T_r g+c w^(-r). Even for a periodic f,

    T_r A_r f = f - f(0) w^(-r),

so basepoint constants cannot be erased. For any scalar g,f,

    A_r(fg)=f A_(r-t)g+g A_t f.

These identities, rather than uniqueness of an interval primitive, are the safe means of transferring a local derivative identity to the periodic prescription.

Accepted aa913 gives the complete array recursion, including the full Q_0,...,Q_6, every lower-wall substitution, and all odd responses. If z/h_n=Z and y/h_n=Y, its two solved normalized equations are

    A_1 Z = -(n+3)/(n+2) E1(n),
    A_2 Y = -(n+5)/(n+4) E2(n;Z).

Both have periodic solutions on D0 and P=0. Each retains a scalar homogeneous constant. The complete third scalar is

    E3(n)=U_(1,8)-U_(2,8)
          +G^c_(8,-6)/(14(n+1))+G^c_(8,-2)/(10(n+3))
          +G^c_(8,2)/(6(n+5))+G^c_(8,6)/(2(n+7)),
    G8=-sum_(a=0)^6 Qhat_a V_(6-a).

The correct last transport is L_(n+6)v+(n+8)h_n E3=0, with v/h_n governed by A_3 and multiplier -(n+7)/(n+6). Thus the actual periodic column must satisfy integral rho_3 E3=0. For a positive even n, division by n is lawful.

Changing the earlier constants changes the entire third residual by a shifted second column or first column, respectively. Accepted aa913 equations (17)--(19) give zero periods for both on P identically zero. Consequently G(n)=integral rho_3 E3(n)/n can be computed with any fully propagated earlier constants. This is invariance of the completed period, not freedom to replace the pointwise old state by a homogeneous one.

## Reflection and finite-degree limits

The accepted ca96 Green proof has a direct third-row analogue with m=-n-8. Both finite columns must first satisfy all lower PDE and wall rows through relative degree seven and be periodic. The volume logarithmic coefficient pairs only the first unused residual with the opposite leading term; wall flux uses the first unused wall value and opposite leading normal derivative. Full real potentials cancel in B L A-A L B. All s-boundary terms vanish only after periodicity has been proved for the complete lower columns. The product of leading weights is h_n h_m=tau(0)rho_3. As r_n=n+8=-m and r_m=m+8=-n, the resulting equation is G(n)=G(-n-8).

This argument requires the rational extension of the whole lower prescription to m, not a physical negative origin. For positive even n, no integer divisor n+j in the displayed finite transverse inverses vanishes, including n=2. In particular the complex exponents of the homogeneous polynomial representation remain nonnegative at n=2 even when signed angular tags collide; one adds equal signed modes as polynomials and treats a zero sine as zero. At odd parameter poles one instead keeps the rational tags distinct.

Finite recursion implies rational parameter dependence with finitely many possible poles. It does NOT, by itself, prove that the only surviving poles of G are simple at -1,-3,-5,-7, nor that its polynomial part is constant. Those require the carrying denominator audit and full high-coefficient calculation. If those poles and an adequate growth bound are established, reflection in n+4 forces an even rational function of z=n+4, hence a polynomial in z^2 plus C9/(z^2-9)+C1/(z^2-1). In particular e3=[n^3]E3 having the form A_3 Phi with periodic Phi kills the quadratic coefficient of G, but it does not alone eliminate any higher polynomial terms or prove the poles are simple. These are explicit remaining checks before the proposed two-pole formula is established.

I cannot reconstruct the specific printed Phi, the full K1/K2 load coefficients, or H3 from the two accepted inputs without performing the finite third-row expansion. No claim of those identities is made in this initial reconstruction.

## Two actual origins and the exact algebraic consumer

The accepted physical entrance supplies two independent real projections of the actual common field on the exposed common-fluid sector. Their first nonzero coefficients at a given order are constant multiples of h_n. A constant unit complex rotation makes the lowest coefficient real; the other projection then has a strictly larger finite even origin. No real shear, new illumination, continuation through material, or equality in hidden fluid is needed. Both original fields and all actual own-wall sources remain.

Conditional on the proposed formula, put t_j=(j+4)^2 and D9=(t_n-9)(t_m-9), D1=(t_n-1)(t_m-1). Subtracting the two equations gives C9/D9+C1/D1=0. Hence

    C1=-(D1/D9)C9,          C0=8C9/D9.

If C9=0, all three constants vanish; this is a genuine branch. Otherwise C9 C1<0, and

    -C1/C9=product_(j=n,m)(1+8/(t_j-9)).

This product is greater than 1 and strictly decreases with either origin. For distinct positive even n<m its maximum is attained only at n=2,m=4 and equals (35/27)(63/55)=49/33. The possible ratios form the corresponding discrete two-origin set. These are necessary relations, not a contradiction and not an exclusion of P=0.

## Source identities: what remains to verify

Accepted ca96 retains the complete own-wall current integral as -k^2 Fgap, where Fgap=k/(16pi^2) integral [1-(d dot omega)^2]|F|^2. The complementary wall current therefore tends to -k^2 Fgap as the signed collar shrinks. Its sign cannot be reversed or its complement discarded.

The fifth-wall residue identity in A07 STATEMENT, its full H3 remainder, the seventh-wall primitive contribution to C9, and the K1/K2 transfer require direct comparison with the complete finite row and its certificate. A successful symbolic sample, isolated coefficient expansion, or the already accepted second-row source identity cannot establish these new source identities. In the subsequent audit I must check all signed terms and all basepoint corrections before making any whole-object recommendation.

Status at this save: independent reconstruction complete at the exact limits above; A07 author proof and certificate still unopened.
