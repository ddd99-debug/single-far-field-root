# D1: exact hybrid-quadrature conversion and physical hostile test

Status: AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT. No independent verifier or formalization was called. The original problem is UNRESOLVED.

## 1. Exact target and selected mechanism

The fixed incident field throughout is p(x)=exp(ik d.x), coefficient exactly one, with the original k>0 and d in S2. The proposed construction mechanism is to use two different Helmholtz hybrid quadrature domains with the same compact source measure. Such domains have exactly the same exterior potential. The missing conversion is whether the common potential supplies the WHOLE complex Dirichlet trace for both domains.

The calculations below retain every compact source, surface source, and incident contribution. They do not claim that an arbitrary original same-data pair admits a common compact source in the intersection of its solids.

## 2. What the external construction actually produces

Use L=Delta+1 in normalized coordinates X. Let Phi(X)=exp(i|X|)/(4pi|X|), so L Phi=-delta_0. For a smooth bounded D, set S_D g=Phi*(g dS_boundaryD). A hybrid quadrature identity with volume density h, surface density g, and compact interior measure mu is

    Phi*mu = Phi*(h 1_D) + S_D g outside D.                 (2.1)

Consequently the compact potential

    w=Phi*mu-Phi*(h 1_D)-S_D g

satisfies the COMPLETE source equation

    Lw=h 1_D+g dS_boundaryD-mu.                            (2.2)

The boundary condition w=0 is a condition on this DIFFERENCE of potentials. It is not a condition on p-Phi*mu.

The source paper's penetrable construction instead puts v=u0+w near the wall, with a real incident u0 positive there, and chooses a volume contrast rho to cancel the volume residual. Its resulting equation is

    (Delta+k0^2+rho 1_D)v=g dS_boundaryD,
    v=u0 outside D.                                       (2.3)

Thus v|boundaryD=u0|boundaryD, which is strictly positive in that theorem. The surface source and volume contrast are part of its conclusion. Replacing this with a homogeneous sound-soft exterior changes both its object and its boundary condition.

## 3. An exact two-domain quadrature construction

Fix C=256. For every 0<R<pi define

    D_R={|X|<R},   mu=4pi C delta_0,
    g_R=C/(R sin R)>0,   h_R=0.

The same positive point measure mu is used for every R. Direct integration gives, with r=|X|,

    S_(D_R) g_R = C exp(ir)/r,                     r>=R,
    S_(D_R) g_R = C exp(iR) sin r/(r sin R),        0<=r<=R. (3.1)

Proof: after rotating X to the polar axis, integration over the sphere gives

    S_(D_R)g_R(r)=(g_R R/(2r))
                    integral_(|r-R|)^(r+R) exp(is) ds.

Evaluating the integral yields (3.1), with the removable value at r=0. Therefore Phi*mu=S_(D_R)g_R everywhere outside D_R. The compact potential is exactly

    w_R(r)=C sin(R-r)/(r sin R),   0<r<R,
    w_R(r)=0,                    r>=R.                    (3.2)

It is real and strictly positive in the punctured ball, zero on its whole smooth wall, and its inside material-to-exterior derivative is

    partial_r w_R(R-)=-C/(R sin R)=-g_R.

Writing r w_R as a sine proves Lw_R=0 away from the center and wall. The 1/r coefficient at the center gives -4pi C delta_0. The jump of the normal derivative from -g_R inside to 0 outside gives +g_R dS. Hence exactly

    Lw_R=g_R dS_boundaryD_R-mu.                            (3.3)

In particular R=1 and R=2 are two distinct balls with all of: real-analytic complete walls, connected exteriors, the same positive compact interior measure, positive surface densities, positive quadrature potentials, and identical complete outgoing exterior potentials. No finite-mode approximation appears.

Equation (3.3) also proves the identity for any other fundamental solution: convolving a compact w_R with a fundamental solution gives w_R=-Phi*Lw_R. Equivalently the spherical mean identity for any entire homogeneous difference of two fundamental solutions gives the same equality.

## 4. Return exactly to the original plane wave

Choose the physical center

    c=(pi/(2k)) d,
    X=k(x-c),   r=|X|,   z=d.X.

Define the global candidate on x!=c by

    U(x)=exp(ik d.x)-C exp(ik|x-c|)/(k|x-c|)
        =i exp(iz)-C exp(ir)/r.                            (4.1)

Only a translation of coordinates has been used. The incoming coefficient in physical x is still exactly ONE, not i. The scattered candidate q is homogeneous in R3 minus {c} and outgoing; its physical far field in the usual exp(ik|x|)/|x| normalization is

    q_infinity(theta)=-(C/k) exp(-ik theta.c).

The point source is inside both physical balls c+k^(-1)D_1 and c+k^(-1)D_2. Thus no field is evaluated through a foreign solid. These are candidate source representations; they are NOT the actual sound-soft responses of those balls.

Indeed on r=R, the reverse triangle inequality gives

    |U| >= C/R-1.

For R=1 and R=2 this is at least 255 and 127, respectively. The entire complex Dirichlet traces fail, despite the exact exterior quadrature match. This is the first false line in the proposed conversion: replacing w_R|boundaryD_R=0 by U|boundaryD_R=0.

## 5. Repair attempt: use a genuine whole zero wall of one phase

The same candidate (4.1) has a complete real-analytic zero wall for its imaginary part, lying well outside both quadrature balls. This tests whether selecting a real nodal wall can repair Section 4.

Write muhat=z/r in [-1,1] and define

    f(r,muhat)=Im U=cos(r muhat)-C sin r/r.

Put a=3pi/4 and b=5pi/4. At a, sin a=sqrt(2)/2 and a<3, so sin a/a>1/6. Thus f(a,muhat)<1-C/6<0. At b, sin b=-sqrt(2)/2 and b<5, so -sin b/b>1/10 and f(b,muhat)>-1+C/10>0.

For a<=r<=b, cos r<=-1/2, sin r>=-1, 9/4<r<5, using only 3<pi<4. Therefore

    -(sin r/r)'=(sin r-r cos r)/r^2
                  >=(r/2-1)/r^2 >1/200.

Consequently

    partial_r f=-muhat sin(r muhat)-C(sin r/r)'
                  >-1+C/200=7/25>0.                       (5.1)

For every muhat there is exactly one root r=rho(muhat) in (a,b). The real-analytic implicit function theorem, including neighborhoods of the endpoints muhat=+-1, gives a real-analytic rho on a neighborhood of [-1,1]. The radial graph

    Sigma={X=rho(d.omega) omega : omega in S2}

is a complete embedded real-analytic sphere, bounding a smooth star-shaped domain with connected exterior. Its imaginary trace vanishes exactly. It is not a finite mesh or an assumed local patch.

Nevertheless r<5 on Sigma, so

    |U| >= C/r-1 > C/5-1 =251/5.                           (5.2)

The other phase fails everywhere by a strict exact bound. Thus even an exact smooth whole one-phase zero wall, obtained for the original plane plus an exact outgoing field, does not complete the quadrature-to-sound-soft conversion.

## 6. Stronger hostile check: this candidate has no complex zero wall anywhere

If U(x)=0, taking absolute values in (4.1) gives r=C. The phase equation on this sphere is

    i exp(iz)=exp(iC),
    z=C-pi/2+2pi n,  n an integer.                         (6.1)

Only finitely many n satisfy |z|<=C. Therefore the entire complex zero set is a finite union of latitude circles and possibly poles on the sphere r=C. It contains no embedded two-dimensional C1 surface patch, hence no complete admissible zero wall. This is an exact classification of THIS candidate, not an exclusion of general physical responses.

## 7. Two-phase repair and the exact coupled condition

A natural repair is to replace the positive real potential by two independent real potentials and combine them into a complex source. This can remove the scalar phase restriction, but it does not remove the physical trace condition.

Here is the precise construction criterion within the common-source class. Let A_1,A_2 be distinct admissible original geometries and let a compact complex source nu be supported strictly inside A_1 intersect A_2. Set q=-Phi_k*nu, where Phi_k=exp(ik|x|)/(4pi|x|). If

    p_d-Phi_k*nu=0 on ALL of boundary(A_1) and boundary(A_2), (7.1)

then q is homogeneous in each true exterior, outgoing, and has those complete traces. Direct exterior uniqueness identifies it with both actual scattered fields. The two obstacles would be an exact original counterpair.

For hybrid identities Phi_k*nu=S_(A_j)g_j outside A_j, (7.1) is the additional equation

    S_(A_j)g_j=p_d on the WHOLE boundary(A_j), j=1,2.        (7.2)

The quadrature identity does not imply (7.2); Sections 3-6 refute that implication even when all source and boundary objects are exact and positive. Conversely constructing g_j independently by a Cauchy collar and cutting it off produces different interior sources nu_j in general. The equality nu_1=nu_2 is then another full coupled condition, not a free choice.

No arbitrary same-data pair is asserted to belong to this common-source class. In particular pushing a smooth obstacle's physical wall source into its strict interior requires analytic continuation not supplied here. This criterion is a possible counterpair construction route, not a reduction of uniqueness.

There is also a source-density trap. If a complex layer density g satisfies S_D g=p on boundaryD, the interior field e=p-S_D g is a Dirichlet k^2 eigenfield. The actual exterior normal density a obeys

    a=g+partial_nu e|insideD.                              (7.3)

Thus g is not automatically the physical normal density at resonance. The normal jump follows from the source identity L(S_Dg)=-g dS. Any attempted positivity argument for a based solely on the quadrature g must retain the interior term in (7.3).

## 8. Terminal effect and first open arrow

The attempted free-boundary conversion failed at an explicitly false trace implication; the one-phase nodal repair also failed in the exact global test. The two-phase repair was reduced to its full, unchanged physical condition (7.1)-(7.2), with the interior normal correction (7.3) retained. There is no controlled near-root, original uniqueness proof, or actual sound-soft counterpair here.

One first open physical arrow for this route: construct one common compact outgoing source and two distinct admissible complete walls satisfying (7.1), or derive a genuine obstruction using (7.1) rather than the quadrature identity alone.

## 9. Reproducibility and scope

The radial integrals, source jumps, monotonicity, and zero-set classification are proved above with no floating computation. exact_bounds.py checks every rational inequality used in the uniform one-phase wall proof. The output is only an exact arithmetic audit, not a numerical PDE certificate. The public source definitions and full proof applicability audit are in SOURCE_SCOPE.md. This complete route test is AUTHOR_RESEARCH, not independently accepted. NOT_FORMALIZED.

## 10. Executed plane-annihilator repair: full sources and a physical no-go

The lead proposed testing a constant-coefficient annihilator of the original plane. This section records D1's independent calculation after that proposal; it is not part of the initial independent route choice.

For a fixed real vector a put

    A=partial_a-ik(a.d),   A p_d=0.

It commutes with L_k=Delta+k^2. If a COMPACT one-phase potential satisfies

    L_k w=p_d 1_D-mu,

with mu supported strictly inside D and w having zero full Cauchy data across the outer wall, then distributional differentiation gives exactly

    L_k(Aw)=-(a.nu)p_d dS_boundaryD-A mu.                  (10.1)

Here grad(1_D)=-nu dS. The interior derivative source A mu survives. No new free homogeneous wave has been constructed by removing the volume term.

There is an exact physical obstruction even if that derivative source is RETAINED and used alone. For any compact distribution mu supported in a proposed solid, let

    q=-Phi_k*(A mu).

Its outgoing far field is

    F(theta)=-(ik/(4pi)) a.(theta-d)
                       <mu,exp(-ik theta.y)>.             (10.2)

In particular F(d)=0. Formula (10.2) follows by pairing the source with the far-field kernel and using

    <A mu,exp(-ik theta.y)>
        =ik a.(theta-d)<mu,exp(-ik theta.y)>.

If p_d+q were the actual sound-soft field of ANY nonempty admissible original obstacle, the optical identity in this normalization would give

    4pi Im F(d)=k integral_S2 |F(theta)|^2 dtheta.          (10.3)

Its left side is zero, hence F=0. Outgoing Rellich uniqueness then gives q=0 throughout the connected exterior, and the whole zero trace would force the nonvanishing p_d to vanish on the obstacle wall, a contradiction. Thus the derivative-source-only repair cannot realize even ONE nonempty original obstacle, for any geometry. This is a route-specific physical exclusion, not an original uniqueness proof.

For the explicit quadrature point source, taking a=d makes (10.2) a nonzero multiple of (theta.d-1). It vanishes forward and is nonzero at -d, so the same test rejects it without any limiting or finite-mode argument.

For clarity, (10.3) is the standard sound-soft optical theorem for a coefficient-one plane and the exp(ikr)/r far-field convention. It follows directly by integrating Im(conjugate(U) partial_n U) over the exterior truncated by a sphere: the complete physical-wall term is zero, the outgoing contribution tends to k integral|F|^2, and the plane/outgoing interference tends to -4pi Im F(d). The derivation retains that interference; the total field is not assumed outgoing. This is also the delta-incidence limit of the full Green identity in Colton 2003, Lemma 3.3, whose proof was read.

### 10.1 Applying A to the ACTUAL explicit hybrid potential

The exact w_R in Section 3 has a surface density already. Its differentiated equation is

    L(Aw_R)=A(g_R dS_boundaryD_R)-A mu.                    (10.4)

It cannot be substituted into (10.1), which has no initial surface source. In normalized coordinates and for the sphere, write a_T=a-(a.nu)nu. Distributionally,

    A(g_R dS)=div(g_R(a.nu)nu dS)
              +[div_S(g_R a_T)-i(a.d)g_R]dS.

Since g_R is constant and div_S a_T=-(2/R)(a.nu), this is

    A(g_R dS)=div(g_R(a.nu)nu dS)
              -[(2g_R/R)(a.nu)+i(a.d)g_R]dS.              (10.5)

The first term is a genuine dipole layer. From the complete inside trace in (3.2),

    (Aw_R)|inside boundaryD_R=-g_R(a.nu),
    (Aw_R)|outside boundaryD_R=0.                         (10.6)

Thus applying the annihilator to this exact positive hybrid potential destroys its continuous zero trace. Equations (10.4)-(10.6) are a second, independent failure of the proposed repair. They do not erase the derivative of the interior point source.

### 10.2 Why a retained physical background is not excluded

Suppose an actual unchanged background obstacle C has fixed-plane scattered far field F_C, and one proposes adding a free-space derivative-source correction F_A from (10.2). Its forward value is zero, but if the sum were another actual physical response, the optical theorem would require only

    2 Re integral_S2 conjugate(F_C) F_A
          +integral_S2 |F_A|^2=0.                        (10.7)

This has no forced sign because the cross term remains. In addition a free-space correction need not have zero trace on C, so (10.7) is only necessary.

To retain C exactly, use its outgoing Dirichlet Green function G_C(x,y), defined for x,y in its TRUE exterior, with L_x G_C=-delta_y and G_C=0 on the whole boundary(C). Put

    V(x)=-<A mu(y),G_C(x,y)>.

This is only used when supp(mu) is in the true exterior of C and inside the proposed new material. The exact mixed reciprocity coefficient is

    G_C^infinity(theta,y)=(1/(4pi)) U_C(y;-theta).

Hence the correction's forward amplitude is

    V_infinity(d)=(1/(4pi))
        <mu,(partial_a+ik(a.d)) U_C(y;-d)>
      =(1/(4pi))
        <mu,(partial_a+ik(a.d)) u_C^s(y;-d)>.              (10.8)

The incident reverse plane is annihilated, but the reverse-incidence BACKGROUND scattered field survives. It is a mathematically defined direct solution, not an assertion of a second measured common input. The Green function automatically retains the induced sources on every component of C; it changes the free-space forward factor (10.2).

Mixed reciprocity here is used with exactly the standard source convention L Phi=-delta and the full sound-soft boundary of C. It follows by Green's second identity for G_C(.,y) and the reverse-plane total solution, keeping the small sphere at y, the entire physical boundary and the outer sphere. The physical boundary vanishes in that identity because both total solutions have zero trace; the source sphere gives the factor 1/(4pi). The formula is also Colton 2003 equation (3-2), with the incident point-source far field included.

No vanishing or sign of (10.8) has been established for a general background. Consequently the exact no-go in (10.2)-(10.3) does NOT exclude a retained-background construction. Its next required equation remains the complete zero trace on each new wall, including the background Green response, rather than a free-space cancellation of volume forcing.

### 10.3 Executed hostile test: the retained term is necessarily nontrivial

In fact the retained function in (10.8) is not identically zero for ANY nonempty original background C and ANY nonzero real a. This is a statement about an actual background scattering solution, not an abstract angular model.

Put E=R3 minus closure(C), s(y)=u_C^s(y;-d), and

    b_a(y)=(partial_a+ik(a.d))s(y).

Suppose b_a vanished identically on E. Choose R with closure(C) contained in the radius-R ball. On the open half-space y.a>R|a|, the ray y+t a remains in E for every t>=0. The first-order equation gives

    s(y+t a)=exp(-ik(a.d)t) s(y).

Its modulus is constant in t. But the outgoing far-field expansion gives s(y+t a)=O(1/|y+t a|), tending to zero. Hence s=0 in that half-space. A Helmholtz solution is real analytic inside its domain; analytic continuation on the connected E gives s=0 on all E. The sound-soft boundary condition would then force exp(-ik d.y)=0 on boundary C, impossible. This proves b_a is nontrivial.

Since b_a is real analytic, it cannot vanish on any nonempty open subset of E. In every such subset O there is therefore a point y0 with b_a(y0)!=0. Taking the actual point distribution mu=delta_y0 in the exact Dirichlet-Green source construction yields

    V_infinity(d)=b_a(y0)/(4pi)!=0.                        (10.9)

One can instead choose a smooth compact bump near y0: continuity and shrinking support make its pairing with b_a nonzero as well. This is an exact existence statement, independent of any numerical threshold. It does not say that the resulting V is an actual response of an added sound-soft component; the new component's complete trace has not yet been solved. It proves that the forward-zero contradiction itself disappears when the real physical background is retained, even with the auxiliary source localized in an arbitrarily prescribed exterior open set.

For an explicit retained-background counterpair construction criterion, choose smooth A_1,A_2 with compact closures in E, positive distance from C, distinct legal unions C union A_j, and a common compact source mu supported strictly inside A_1 intersect A_2. The common total candidate U_C+V already vanishes on all of boundary C. It supplies an original counterpair exactly if it also vanishes on the WHOLE boundaries of both A_j. Direct exterior uniqueness then identifies it with both physical responses. This is the same open trace-realization arrow as (7.1), now with every background-induced source retained. No such pair is constructed here.

Grounding for this additional step used a real targeted native theorem search for outgoing sound-soft Green reciprocity and unique continuation. Its three results (2110.02205 Theorem 8.2, 2001.10950 Lemma 7, 2003.10725 Theorem 2.1) concern different PDE settings and were not imported. The complete proof above uses only the outgoing expansion and interior Helmholtz analyticity, also underlying the already-read Colton Green/Rellich treatment.
