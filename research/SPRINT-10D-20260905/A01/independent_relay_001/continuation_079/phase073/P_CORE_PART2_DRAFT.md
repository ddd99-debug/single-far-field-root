## 5. The actual complete residual and a finite real correction

Set d=e3 in the dimensionless problem only. Denote F_+(s,t)=F_(D_+(s))(t), F_-(t)=F_(D_-)(t). The original physical fields at fixed k,d are obtained below by exact scaling/rotation. From(1)-(2),
 F_+(s,t)-F_-(t)
 =-[sC_+-C_-]1+it B_s+t² R_s,                          (7)
 B_s(omega)=(sC_+)²-C_-²
 +(omega-e3)·[sC_+ z_+(s)-C_- z_-],
 z_+(s)=q_++s(z_+-q_+).
The bounded full remainders R_s and their two s derivatives are those included in A in section1. Formula(7) is an expansion of two separate actual exterior solves, with all self-interactions through their full single-layer inverses. These are not two obstacles scattering simultaneously off each other; the original inverse problem compares two direct problems. No cross-wall evaluation through either solid is used.

Let g=C_+-C_->0, rho=1-lambda=g/C_+<1. For t<=tau, t<=1, all the bounds built into A give
 ||F_+(1,t)-F_-(t)|| >=sqrt(4pi)g-2At,
 ||F_+(lambda,t)-F_-(t)|| <=2At,
 ||[F_+(1,t)-F_-(t)]-rho partial_s F_+(1,t)|| <=4At.      (8)
In the last line the constant term cancels exactly because rho C_+=g; no first-order phase term was discarded. Taylor's theorem along the real s interval, applied to the complete Banach-valued function, gives
 ||F_+(lambda,t)-F_+(1,t)+rho partial_s F_+(1,t)||
 <=(rho²/2) sup_s ||partial_s² F_+(s,t)||
 <=At rho².                                             (9)
The improvement from a generic O(rho²) estimate to O(t rho²) is justified: the entire order-zero term -sC_+ is exactly linear in s, while both the actual imaginary first-order term and the complete remainder were differentiated and retained.

The t prescribed in the statement is strictly positive and finite because g>0 and tau,A are finite positive constants of the fixed fully specified surfaces. It satisfies 4At<=sqrt(4pi)g/8 and 2At<=sqrt(4pi)g/16. Hence(8) implies both claimed contraction factors1/4, with room to spare, and the initial nonzero lower bound. These are exact function-space inequalities, not numeric enclosures at an unspecified frequency. No limiting zero-sized geometry is used as an endpoint: THIS t is fixed once before the path.

For epsilon=t/k and Re3=d define
 U_phys(x)=U_dimensionless(R^-1 x/epsilon;t,e3).
Its incident term is exp(it e3·R^-1x/epsilon)=exp(ik d·x), coefficient exactly one. Its scattered part is outgoing at k, its whole boundary value is zero, and
 f_phys(hat x)=epsilon F_dimensionless(t,R^-1hat x).     (10)
The surface geometry is a similarity, preserving smoothness, one-sidedness, connected exterior and distinctness. Rotations preserve the sphere area measure. Multiplying(8)-(9) by epsilon proves A and B, including the nonlinear remainder (A/k)t²rho².

To verify the real-control identification, parameterize the plus wall by
 x(u)=epsilon R[q_++(1-rho u)(y-q_+)], y in Gamma_(D_+).
Its velocity is -epsilon rho R(y-q_+), and its current normal is R nu(y). Thus its actual normal velocity is the REAL scalar -epsilon rho(y-q_+)·nu(y). Differentiating the TRUE zero trace gives, on the whole current wall,
 w=-h partial_nu U.
The derivative w is outgoing because the same fixed plane is independent of u. It solves the homogeneous Helmholtz equation in the actual current exterior and hence is the actual Eulerian response. Existence and differentiation also follow directly from(2) and the already controlled analytic inverse; uniqueness identifies the fields. At u=0 its far field is -epsilon rho partial_s F_+(1,t), exactly the derivative used in(8). The fixed minus obstacle contributes zero. No independent complex boundary control has been introduced.

The material velocity norm of order m is exactly epsilon rho times the C^m norm of R(y-q_+) on the chosen fixed embedding charts; its normal version is epsilon rho||(y-q_+)·nu||_(C^m). Its integrated C0 displacement is at most14 epsilon rho. It is analytic in space and smooth on the full finite time interval, so all finite regularity bounds are actual. The fixed balls epsilon R P_j have positive radius epsilon/10 throughout and remain exclusive by section4. The field may change strongly in a relative asymptotic coefficient even though no ball, surface area or channel disappears.

## 6. The complete next direction and the protected-similarity floor

First, at s=lambda the capacitary terms agree exactly and(7) reads
 F_+(lambda,t)-F_-(t)
 =it C_-(omega-e3)·[z_+(lambda)-z_-]+t²R_lambda.         (11)
By(4),(6), z_+(lambda) has third coordinate less than-0.499 up to the negligible displacement56/Z, while z_- has third coordinate greater than0.499. Thus this leading term is nonzero. Its degree-one projection has L² norm
 t C_- sqrt(4pi/3)|z_+(lambda)-z_-|.
This is why capacity matching is not a full match. Formula(11) is not an auxiliary dipole source: it is a coefficient of the actual two full solutions, with the full O(t²) remainder controlled.

Now let both dimensionless obstacles be
 E_j=q_j+s_j(D_j-q_j)+v_j, lambda<=s_j<=1,
and retain the closed ball P_j inside E_j (the additional exclusivity requirement can only restrict the family). From the inclusion of its center q_j, |v_j|<=14: there is a point y in the closure of D_j such that q_j=q_j+s_j(y-q_j)+v_j, and |y-q_j|<=14. These are therefore in the compact similarity parameter box used to define A.

Put m_+=min_(D_+) x3 and M_-=max_(D_-) x3. From(3)-(4),
 q_+,3-m_+ <=1/2+2 eta_b,
 M_- -q_-,3 <=1/2+2 eta_b,
 eta_b=1201/Z.
The entire vertical diameter of the retained ball, not just its center, must lie within the corresponding body's vertical extent. Therefore
 v_+,3 <= -1/10+s_+(q_+,3-m_+) <=2/5+2eta_b,
 v_-,3 >=  1/10-s_-(M_- -q_-,3) >=-2/5-2eta_b.         (12)
These inequalities do not assume star-shapedness of the torus or radial access through its hole.

Let z_j^*=q_j+s_j(z_j-q_j)+v_j be the ACTUAL capacitary centers of E_j. The third coordinate z_+,3-q_+,3 is positive, and z_-,3-q_-,3 negative, by(4),(6). Since s_j<=1, (12) gives
 z_-^*·e3-z_+^*·e3
 >=0.998-0.8-4eta_b >0.19.                              (13)
Their capacities are C_j^*=s_j C_j>0.99lambda>0.98.

Translate BOTH obstacles by -z_-^*, only as an exact comparison identity. The norm of their full far-field difference is unchanged because both far fields are multiplied by exp[-it(e3-omega)·z_-^*], whose modulus is1 for real t. This does not change either original incident amplitude: it is the exact coefficient-one translation law(2), not a physically chosen extra phase for one field. In the translated pair the minus capacitary center is0, and the plus center is z_+^*-z_-^*. The new translations relative to D_j have magnitude at most100: |v_j|<=14, each center has magnitude at most21, and even the looser bound35 suffices. Thus the full remainder estimate included in A applies.

Projecting(1) for this pair onto degree-one spherical harmonics gives
 Pi_1(Delta_translated)
 =it C_+^* omega·(z_+^*-z_-^*)+t² Pi_1 R,
 ||R||<=A.
The degree-zero real capacity difference, the imaginary capacity-square term and the term involving e3 all project to zero; they have not been assumed equal. All OTHER angular modes are controlled by the same full remainder. By(13),
 ||Delta|| >=sqrt(4pi/3) t C_+^* |z_+^*-z_-^*|-At²
 >=b0 t-At² >=(b0/2)t.                                 (14)
The weaker b0=sqrt(4pi/3)/10 is valid since0.98·0.19>0.1. The chosen t ensures At<=b0/2. Scaling by epsilon proves C.

This covers the whole finite nonlinear parameter family, not just its tangent, a second-order test or a frozen adjoint. It rules out repeatedly using these similarities to reach zero with the protected balls. In particular the most natural next correction—translate the two capacitance-matched centers together—is incompatible with(12)-(13). It does not rule out changing the shapes themselves beyond similarities. It supplies no uniform lower bound across arbitrary original geometries. The small physical scale is also in the domain of the classical small-support uniqueness mechanism; that is an independent reason not to call this a counterpair neighborhood. No new proof of that classical uniqueness result is needed for any part above.

## 7. Complementary finite-frequency test: the FULL real range for disjoint obstacles

We now abandon the low-frequency parameter expansion for this test. Let two nonempty smooth bounded obstacles have disjoint closures and connected common exterior. For EACH obstacle separately, U_j=p+s_j is its actual physical field, and w_j is the outgoing solution with whole trace -h_j g_j, g_j=partial_nu U_j, for any real smooth h_j. There is no restriction on its size or angular content.

Suppose w_1^infinity-w_2^infinity=-(f_1-f_2). Put V_j=U_j+w_j. Their difference is outgoing on the common exterior and has zero COMPLETE far field. Rellich and unique continuation give V_1=V_2 on that connected actual domain. Since the closures are disjoint, G_1 union G_2=R³. The V_j therefore glue to a globally smooth Helmholtz solution V, with incoming plane p and outgoing remainder. This gluing is legitimate: at every point inside one solid the OTHER original exterior is available; on overlaps the actual fields agree. No field is independently extended through its own solid, no boundary source is discarded, and no missing bounded overlap component is silently crossed.

An entire outgoing Helmholtz field is zero. Indeed Green's identity on a ball has zero imaginary boundary flux for an entire solution; sending the radius to infinity gives k times its full far-field norm squared zero, followed by the complete outgoing harmonic expansion and unique continuation. Thus V=p and, on each actual whole wall,
 p=-h_j g_j.                                           (15)
No division is needed at possible zeros: (15) directly implies
 conjugate(p) g_j=-h_j|g_j|² is real.

Apply Green's identity to the ACTUAL outgoing scattered field s_j. Its boundary value is -p and its outward-from-solid derivative is g_j-partial_nu p. The full outward flux at infinity is
 k||f_j||²
 =Im integral_Gamma conjugate(s_j)partial_nu s_j
 =-Im integral_Gamma conjugate(p)g_j
   +k integral_Gamma nu·d
 =0.                                                   (16)
The last geometric integral vanishes on all components by the divergence theorem, and the other term vanishes by(15). Hence f_j=0, s_j=0 in its connected true exterior, and p would vanish on its boundary. But |p|=1. This contradiction proves the unbounded-control range exclusion in D. The proof is a domain-gluing application of the old real tangent/chord and flux mechanism, not a new optical identity. It uses no approximate range closure or numerical certificate.

The same argument with w_j absent proves that their two actual far fields cannot already be equal. A nonlinear same-data endpoint is likewise impossible AS LONG AS the stated disjointness and common-exterior hypotheses hold at that endpoint. It does not follow that a nonlinear path cannot leave that class.

For the explicit finite-frequency example take K_0 as in section3, with unit frequency and e3 incidence, and translate it by ±20e1. Each lies in a ball of radius6 centered at±20e1. Their exterior intersection is connected: within either of these disjoint enclosing balls its own torus exterior can reach its enclosing sphere, and outside both balls the exterior is connected. Their solid distance is at least28. Applying(2) gives
 Delta(omega)=-2i sin(20 omega1)F_(K_0)(1,omega).
Here F_(K_0)(1) is the complete ACTUAL field at frequency1, not the low-frequency Taylor polynomial; direct solvability is the original physical direct problem, not an assertion that S_1 is invertible. Its far field is real analytic on S² by a surrounding-sphere Green representation. It cannot be identically zero, by the last argument after(16). The sine is nonzero on an open dense subset, so its product has strictly positive L² norm. Scaling by1/k and rotating gives exactly the formula in D. Both finite tori and all their boundary interactions are retained, and explicit exclusive interior balls are available in each.

Finally, for a given smooth moving-boundary path the Hausdorff displacement of a compact solid is at most the time integral of the maximum absolute normal speed. One may remove tangential reparametrization and integrate the normal motion; the same bound follows from the first-contact comparison with parallel sets. Applying the triangle inequality to the distance of two moving compact solids proves that bringing their initial distance of at least28/k to zero costs at least28/k in the sum of these two integrals. This is an actual necessary geometric travel cost if solid contact is reached, not a claim that the original problem forbids contact or a path exists. Protected interior balls do not, by themselves, exclude such a legal departure from disjointness.

## 8. What has and has not been proved

The complete same-plane far-field residual at the specified scaled crossing pair is nonzero with an analytic full-data lower bound, then genuinely contracted by a finite real wall motion with all-mode error, exact nonlinear remainder and preserved exclusive balls. Its next actual residual is not removed by any tested protected two-sided similarity, even with translations and higher-order paths. A separate finite-frequency disjoint geometry has a full, unbounded-real-control negative-residual nonmembership theorem and an exact nonzero actual residual formula. These are scoped physical statements.

No part proves nonmembership for all real deformations of the crossing pair. No norm enclosure at a decimal parameter value, controlled Newton neighborhood, all-residual inverse, or exact distinct same-data endpoint has been obtained. The operator-norm choice of a finite positive t is exact but not numerical. Scaling toward zero is NOT a trajectory or endpoint in the construction; t is fixed before the finite motion. A successful finite contraction does not imply enough accumulated correction. Neither the original arbitrary topology nor its comparison geometry has been reduced to these two tests.

The classical complete layer/energy/flux foundations are given above so that the statement is independently checkable. The appendixed old geometry proof is explicit reuse only. The old phase058 ball certificate is not invoked, rerun, or generalized by its verdict. The original target remains UNRESOLVED.

