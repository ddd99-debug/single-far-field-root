# New complete proof for C077
The complete carrying C033 and circular algebra texts follow as appendices. The particular parts used are local boundary regularity and finite boundary order, actual common true-side jets, interior analyticity/unique continuation, the outgoing expansion, and the circular first-resonance calculation. The new finite-group and global arguments are proved here. No old verdict, F040, unproved attack, or sparse restriction for a dense frequency set is a premise.

## 1. Why the old sparse space is not being retained

For f_i depending on θ, averaging over ALL rotations does not preserve the actual zero wall. Multiplication by a cosθ geometric coefficient can shift m to m±1. The preceding phase's fifth-order diagnostic therefore blocks an unchanged sparse-space argument. Restriction of functions supported on 3Z to a short arc is not bounded below: a nonzero smooth 2π/3-periodic function can be supported away from that arc and its two translates. Thus phase070's sparse propagation cannot be applied to the space used here.

Instead the EXACT finite group, not a truncation of its Fourier matrix, preserves each full local physical side and sheet. This gives a different identity and makes its global domain an explicit issue.

## 2. Full local projectors and true-side finite order

Shrink the uniform collar if needed so it and the actual sheet germs are invariant under Q. Because all three points are actual fluid points on each local side, the finite sums P_l U_j are well-defined there, smooth up to the whole local wall, and solve the same Cartesian Helmholtz equation. Q is an actual Euclidean rotation, which commutes with that operator. Each summand has zero trace on its corresponding identical local sheet after rotation. No rotated source inside a solid is discarded.

The whole common sector is in E and is preserved by Q. Thus the two projected fields agree on that open sector. Their derivatives and all true-side boundary jets at the circle agree by taking limits from that sector, exactly as in C033. Also
 (P_l U_j)(Qx)=ω^l(P_l U_j)(x).                         (2.1)
There is no assumption that these projections are physical fields with the original incidence; they are finite local combinations of the actual fields and satisfy the local hypotheses just checked.

Suppose a projection for l=1 or2 is nonzero on its connected local side. One of its real components is nonzero; interior analyticity makes it nonzero on every interior open subset. C033's LOCAL finite-boundary-order lemma applies at any point of the smooth wall, including the contact circle. If every transverse Taylor coefficient along the circle were identically zero, all its tangential derivatives would be zero too, contradicting that finite-order lemma. There is therefore a least transverse degree n with a coefficient not identically zero along the circle. Lower-degree coefficients vanish identically, so their θ-derivatives also vanish. The common jet and the true PDE show the degree-n term is transverse harmonic and zero on both tangent rays. It has the form A(s)H_n(X,Y), H_n=Im(X+iY)^n, s=Rθ. Since sin(nα)=0, n is positive and divisible by3. A is smooth, periodic, not identically zero, and obeys A(s+2πR/3)=ω^l A(s).

This argument does not suppose the pointwise vanishing order is constant or divide by A at its zeros. Multiplication by (1-κX)^(1/2), real and positive locally, preserves the first degree and its coefficient. Denote the conjugated projection by V.

## 3. Resonance survives the coupling at its exact leading scope

The exact circular operator is
 (Δ+k²)u=(1-κX)^(-1/2){Δ_perp V+k²V+(1-κX)^(-2)(V_ss+κ²V/4)}.       (3.1)
It follows by the product rule in orthonormal circular coordinates, as in the carried algebra. It is valid even when V and the boundary graphs have arbitrary θ-dependence.

Because both graph coefficients2,3 vanish, the degrees n+1,n+2 have zero ray traces. The complete intermediate equations from the carried calculation are
 V_(n+1)=0,
 V_(n+2)=-[(k²+L)A]/[4(n+1)] (X²+Y²)H_n,
 L=∂_s²+κ²/4.
No nonzero harmonic freedom exists at these degrees: n+1,n+2 are not multiples of3. At degree n+3 the graph values are -n f_1,4 A and -n cos(nα) f_2,4 A. The same polynomial solution of
 Δ_perp V_(n+3)=-2κ(LA)XH_n
then gives
 LA=c_n [f_2,4-cos(3α)f_1,4]A,
 c_n=8(n+1)(n+2)/(κ sinα).                            (3.2)
For clarity about variable quartic coefficients: the harmonic cosine coefficient at this degree is itself the smooth function -n f_1,4 A; substituting its value on the second ray cancels it with factor cos((n+3)α)=cos(nα)cos(3α). No tangential derivative of that newly chosen coefficient occurs at this normal degree in (3.1). Its derivatives do enter later equations, which remain in the exact finite-symmetry block. Terms of fifth or higher wall order first enter later traces. Thus (3.2) uses only the checked finite jets, without assuming that the rest of the wall is rotational or that any Taylor series converges.

Insert H and put a(θ)=A(Rθ). Equation (3.2) becomes
 a''+[1/4+(7/16)(n+1)(n+2)]a=0.                      (3.3)
A nonzero 2π-periodic solution of this constant-coefficient ODE has an integer frequency m, with
 16m²=4+7(n+1)(n+2)=7n²+21n+18.                    (3.4)
Indeed the two exponentials with frequencies ±sqrt(the bracket) must be periodic; if their monodromy factors are not1, their independent coefficients both vanish. The bracket is positive. Since 3 divides n, reduction of (3.4) modulo3 gives m²=0 modulo3, hence 3 divides m. Both exponentials in any solution of (3.3) are therefore invariant under θ→θ+2π/3. This contradicts the nontrivial character (2.1). The supposition of a nonzero projection was false, proving A on both local sides.

This is not an assertion that the actual field has sparse support S_(7/16). Only its leading nonzero coefficient was inserted into the resonance equation. Its higher coefficients may mix ANY frequencies in 3Z. To check the ALL-order issue without a formal truncation, define the local solution space as smooth true-side Helmholtz fields with zero trace on the ACTUAL full sheet. The finite projectors map this space to itself exactly, commute with the differential operator, and preserve the two-field matching on the actual common sector. The preceding contradiction removes the ENTIRE two nontrivial projected solutions. Thus no later resonance, flat smooth term, or uncomputed high-frequency tail can restore a nontrivial character. Finite boundary order was essential to remove even a putative field flat along the whole circle. The equations inside the invariant block are not solved or declared finite dimensional. Since Σ_l P_l=I, A gives U_j=P_0 U_j and hence exact local invariance.

## 4. Propagation on the correct domain and the full sphere datum

Let H1=∩Q^(-h)G_D1. Each U1(Q^h x) is a genuine analytic Helmholtz field on H1. The local identities P_1 U1=P_2 U1=0 extend to the component containing the open collar piece by unique continuation. Under B's access assumption this is H1,∞ and includes every sufficiently remote point. Hence U1(Qx)=U1(x) outside a large sphere. Differentiating the actual identity gives the same invariance for its radial derivative on that sphere. Nothing was continued through a solid or across a disconnected component.

Write x=o+rΩ and use the standard orthonormal complex spherical harmonics with polar axis a and angular coordinate θ, so Y_lm(QΩ)=ω^mY_lm(Ω). The outgoing expansion of the SCATTERED field gives the exact Dirichlet-to-Neumann operator
 Λ_out Y_lm=k h_l^(1)'(kL)/h_l^(1)(kL) Y_lm
on a sphere r=L containing the obstacles. Here L in this section is any sufficiently large sphere radius; it need not be the aperture parameter later. The outgoing radial Hankel function has no positive real zero since its real and imaginary parts j_l,y_l have nonzero Wronskian. Every l,m is retained. Subtracting the incident field yields
 (∂r-Λ_out)U1=(∂r-Λ_out)p.                          (4.1)
This operator commutes with Q, since its multiplier is constant on each full degree-l space. Local invariance propagated to this sphere therefore makes the nontrivial character coefficients of the left side zero.

The actual plane coefficients, in this normalization, are
 p_lm(r)=4π i^l exp(ik o·d) j_l(kr) conjugate(Y_lm(d)).
They follow from the full plane-wave expansion (or spherical harmonic projection of exp(ikrΩ·d)). For l=1 one can check them directly by differentiating ∫_(S²)exp(ikrΩ·d)dΩ=4πj_0(kr). The Wronskian j_l y_l'-j_l' y_l=1/t² gives
 k[j_l'(kL)-h_l'(kL)j_l(kL)/h_l(kL)]=-i/[kL² h_l(kL)].
Consequently the right side of (4.1) has coefficient
 q_lm=4π i^l exp(ik o·d) conjugate(Y_lm(d))(-i)/[kL² h_l(kL)].       (4.2)
For l=1,m=±1 this is nonzero when d is nonaxial: Y_1,±1(d) is a nonzero constant multiple of d·e_x±i d·e_y. These are nontrivial characters. This contradicts (4.1) and proves B. The nonzero mean is not removed; the contradiction uses a different prescribed incoming component after allowing the mean to return.

This necessary coefficient test follows from a complete functional identity and rules it out. It is not a replacement of full physical matching by moments. All other original walls and interactions remain in U1, and no freely chosen outgoing coefficient is introduced. If D1 is Q-invariant, H1=G_D1 is connected, which verifies the sufficient case stated in B.

## 5. The finite aperture: topology and the actual equality domain

Now use the separate aperture parameters L=10w and coordinates r=|x-o|, n=(x-o)/r. Put b_j(n)=(3/4-(Q^j n)·e_x)/2 and F_j=(r-L)²/w²-b_j(n). C0={F_0<0}.

We reproduce the relevant geometric proof, rather than citing an old shield verdict. The range of b_0 is [-1/8,7/8], so C0 is contained in L-w<r<L+w and is separated from both K_j. At F_0=0, if r≠L its radial derivative is nonzero; if r=L then n·e_x=3/4 and its tangential gradient is nonzero. Thus the entire compact boundary is smooth, analytic and one-sided, including the rim where the two radial faces join. The angular base b_0>0 is connected and the radial fibers are intervals, so C0 is connected. Its exterior is connected: each fluid point with b_0>0 can move radially to the inner or outer free region without crossing its fiber, and the inner and outer regions join through the open aperture n·e_x>3/4. Points at an aperture already have a radial free path.

After adjoining any K_j with connected exterior in r<r0<L-w, the exterior stays connected. An inner fluid point has a path in G_Kj to a free sphere of radius r1 with r0<r1<L-w: take a path to infinity in connected G_Kj and stop at its first crossing. The part before that crossing lies below r1 and avoids C0. The free sphere connects to the aperture; the same radial paths handle every other fluid point. The components are separated, so all old boundaries remain smooth zero walls.

Since Σ_j (Q^j n)·e_x=0, Σ_j b_j(n)=9/8>0. At each n at least one b_j is positive. Thus ∪Q^(-j)C0 contains the ENTIRE sphere r=L in its open interior. The corresponding inner H1 component cannot reach infinity. This is an actual finite positive-geometry countertest to inferring B's access from original admissibility.

Nevertheless, K1 is Q-invariant. On the inner region below L-w the actual H1 equals G_K1. By the stopped-path argument, any collar point can connect there to the full free annulus r0<r<L-w without crossing C0 or its rotated copies. The collar identities from A therefore hold throughout the H1 component containing that annulus. In particular U1(x)=U1(Qx) there. This is equality of finite transforms of ONE actual updated U1 for D1=K1∪C0, not a separately prescribed cavity solution.

## 6. The tied inner faces yield a contradiction inside that actual component

Choose directions
 n(t)=(t,-sqrt(3)t,sqrt(1-4t²)),  -1/2<t<0.
With Q the positive 120-degree rotation, (Qn)·e_x=t and (Q²n)·e_x=-2t. Therefore
 b_0=b_1=b=(3/4-t)/2>b_2.
The two inner faces F_0=F_1=0 meet along
 x(t)=o+[L-w sqrt(b)]n(t).                            (6.1)
Here the third face is strictly farther out. Every point just inward radially belongs to H1 and connects to the free inner annulus. Near (6.1), the connected common inner sector of the first two smooth faces is in that same component. Hence U1(x) and U1(Qx) agree on this actual open sector, have zero traces on their respective whole true-side faces, and have identical boundary jets at x(t).

We justify precisely the angle consequence in this local situation. It does not require equal original incidences or equal far fields for the two rotated functions. Their equality on the open sector has already been derived. A nonzero real component of U1 has finite boundary order at x(t), by the carried LOCAL lemma; such a component is nonzero on its connected actual exterior because of the prescribed unit plane at infinity. Taking the common first nonzero jet gives a homogeneous harmonic polynomial zero on both tangent planes. In orthonormal coordinates with their intersection line as the third axis, write the polynomial as Σ z^a p_a(x,y), and take the highest nonzero a. Then p_a is a nonzero homogeneous transverse harmonic polynomial zero on the two lines. It is a multiple of ρ^n sin(nφ) after rotating the first line, so the angle between the planes is a rational multiple of π. This is the exact local algebra of C033; it neither assumes a full analytic neighborhood through a wall nor extends the actual field into C0. The continuous angle along the connected interval in (6.1) must therefore be constant, since a connected subset of πQ is a point.

It is not constant. For v_0=e_x, v_1=Q^(-1)e_x, one has v_0·v_1=-1/2 and v_j·n=t at (6.1). The Cartesian gradients are
 ∇F_j=-(2sqrt(b)/w)n+(v_j-t n)/(2r), r=L-w sqrt(b).
The radial and tangential terms are orthogonal. Thus both squared norms equal 4b/w²+(1-t²)/(4r²), whereas their dot product is 4b/w²+(-1/2-t²)/(4r²). The two gradients are nonparallel: their equal nonzero radial parts preclude negative proportionality, and equality would require v_0=v_1. Their angle β satisfies
 cosβ=1-(3/2)/D(t),
 D(t)=16(10-sqrt(b))²b+1-t².                        (6.2)
Since b'=-1/2,
 D'(t)=-8(10-sqrt(b))(10-2sqrt(b))-2t<0.            (6.3)
Indeed 3/8<b<5/8<1, both factors exceed9 and8 respectively, while -2t<1. Hence D'<-575. The denominator is positive and (6.2) varies strictly. This contradicts the rational constant-angle consequence and proves C.

The contradiction is independent of whether d is axial. Rotation of a field in this argument is an auxiliary evaluation of the SAME original physical response at actual fluid points; it is not a second measurement or independently tunable incident field. No normal surface layer, complement field, or induced common-wall feedback has been removed. The proof addresses the exact finite aperture even though it defeats the unbounded access argument. It does not address arbitrary modifications of b_j or arbitrary K1 without the checked inner propagation.

## 7. Explicit finite nonrotational geometries satisfying the new collar hypotheses

This section establishes geometric nonemptiness only, not an actual same-data pair or a local solution. Take α=π/3 and any R>0. Let D4 be as in H, choose δ>0 sufficiently small that δ<R/100 and |D4|δ³<1/100, put c=δ/4 and a_*=-2cD4>0. Define two plane ovals in their respective orthonormal (t,z) coordinates:
 K_1^flat={(z+c)²+c²(t/δ)^6<c²},
 K_2^flat={(z-c)²-c²-a_*t^4+b_*t^6<0},
 b_*=(c²+a_*δ^4)/δ^6.
Their closures have |t|≤δ. In the second case this follows because c²+a_*t^4-b_*t^6 is positive for |t|<δ and negative for |t|>δ: as a function of y=t² the cubic c²+a_*y²-b_*y³ has exactly one positive root, δ² (its derivative has only one positive critical point, a maximum). The first oval is equally explicit. Their boundaries are smooth: away from z=±c the z derivative is nonzero; at the end points t=±δ the t derivative is nonzero. For the second oval the latter derivative has magnitude 2a_*δ³+6c²/δ>0. Their vertical fibers are intervals and their closures are disks bounded by simple smooth curves.

Near (0,0), the upper boundary of K_1^flat is f_1(t)=-c+sqrt(c²-c²(t/δ)^6), so its coefficients through4 vanish. The lower boundary of K_2^flat is
 f_2^0(t)=c-sqrt(c²+a_*t^4-b_*t^6),
with zero coefficients2,3 and quartic -a_*/(2c)=D4. Its solid side is above this graph. The solid side of K_1^flat is below its graph. Rotate the second normal plane coordinates by α and embed each disk around γ(θ). Since both cross-sections have normal size less than3δ<R/2, this yields smooth embedded solid tori with no axis degeneracy.

Choose a smooth cutoff χ(t,z), equal1 on a small neighborhood of (0,0), supported within |t|,|z|<3δ, and |χ|≤1. On the second torus's normal coordinates apply
 (θ,t,z) -> (θ,t,z+ε χ(t,z)t^5 cos(3θ)),              (7.1)
where ε is real, nonzero, and sufficiently small that
 |ε| sup|t^5∂_zχ|<1/2,   |ε|δ^4<1/100,
and its displacement keeps the whole support within the injective normal tube. For each θ,t the z map is strictly increasing and the identity outside a compact interval, so it is a global fiber diffeomorphism; all parameters and inverse maps are smooth. Thus it preserves disk fibers, embeddedness, smoothness and one-sidedness. Near the contact the exact second graph becomes f_2^0(t)+ε cos(3θ)t^5. It is genuinely θ-dependent, exactly C3, and has H's unchanged quartic defect. The tori are distinct because their tangent sheets differ.

Each individual exterior is connected. At fixed θ its normal cross-section is the complement of one embedded closed disk in the half-plane X<R, and can connect to a fixed point near the axis without crossing that disk; the disk stays a positive distance from X=R. The actual axis and the region beyond the compact torus are free and connected. This is also the elementary complement topology of a standard unknotted solid torus, preserved by (7.1).

Check exposure and full-orbit access explicitly. Put β=α/2=π/6 and take the ray (X,Y)=s(cosβ,sinβ), s>0 while ρ=R-X>0. It lies above K_1^flat because Y>0. In the second coordinates it has t=s cosβ,z=-s sinβ. The second lower graph obeys
 f_2^0(t)≥-a_*t^4/(2c)=-|D4|t^4,
by sqrt(c²+x)≤c+x/(2c) where x≥-c² (or the exact rationalized expression when x<0). More directly, for x<0 the lower graph is positive, which gives the same lower bound; for x≥0 the displayed concavity inequality applies. After (7.1) its lowest z at this t is at least -|D4|t^4-|ε||t|^5. For 0<t≤δ, our choices make
 |D4|t³+|ε|t⁴<1/50<tanβ.
Hence the ray lies strictly below the second solid. For t>δ the second solid is absent because (7.1) preserves t. This holds at EVERY θ.

Continue the ray to ρ=R/2 and then vertically to infinity. The tori lie in ρ>R-3δ>R/2, so the vertical segment is free. This provides a whole orbit corridor and verifies B's access. The small common sector collar is connected to this ray in each normal cross-section by the local transverse graph chart, hence belongs to the unbounded common exterior. All estimates are geometric inequalities for finite smooth obstacles, not numerical samples. For any original d one may choose the axis a nonparallel to it; this changes the designed geometry, not the prescribed p,k,d. The theorem therefore excludes these explicit finite nonrotational geometries as pairs. Their possible additional contacts elsewhere are not analyzed or claimed novel exclusions; their role here is to verify that the stated collar/access hypotheses are geometrically realizable.

## 8. Mean regeneration and the remaining physical boundary

At n=3, (3.3) admits the leading angular coefficients exp(±3iθ). For a hypothetical local field with leading exp(3iθ)H3 and the α=π/3 second wall, a real fifth-order variation ε cos(3θ)t^5 has required first boundary variation
 -ε cos(3θ)t^5 ∂_(w2)[exp(3iθ)H3](t v2)
 =3ε exp(3iθ)cos(3θ)t^7
 =(3ε/2)(1+exp(6iθ))t^7.
At that single normal degree a harmonic correction sqrt(3)ε(1+exp(6iθ))H7 matches the two ray values. Lower free resonant coefficients and all subsequent forced equations must still be checked for an actual linearized solution; no such solution is inferred. This diagnostic simply shows that the exact residue space retained in A allows the lost mean and is not the old missing-mean space. In particular the proof of B uses the l1 incoming character, not the old l0 contradiction.

For full-period cosθ wall perturbations with no surviving C3 symmetry, the character projectors no longer preserve the full wall. Neither A nor its global consequences apply. A formal resonant inversion would have to solve every later forced equation, control convergence and the full actual prescribed-plane response; no such inverse or physical root has been obtained here. Conversely C shows that one concrete finite orbit-blocking repair cannot bypass the new relation. This is a meaningful completed global follow-through, not a declaration that all nonrotational contacts or all original geometries are excluded.

## 9. Sources and exact physical accounting

The elementary finite-group projectors, congruence calculation, sphere Wronskian and geometric differentiations above are proved in full. The companion arithmetic support independently checked (3.4); its finite search is not a premise. C033 and exact circular algebra are embedded below, including their full proofs; only the exact local portions identified at the start are used. Sparse propagation from phase070 is not reapplied.

Directed primary context: Cao, Diao, Liu, Zou, arXiv:1909.10174, Theorem2.7 concerns two actual nodal PLANES of a Helmholtz eigenfunction on an interior domain. If their angle divided byπ avoids q/p for p<N, the function vanishes to at least orderN. Its proof uses full spherical harmonic coefficients and the determinants -2i sin(mαπ). The source definitions and complete Theorem2.7 proof were read locally. It does not supply smooth curved-wall or physical continuation hypotheses here; the needed tangent-plane conclusion instead follows from the carried finite-boundary-order proof and the explicit polynomial argument in section6. The contextual source is not a black-box carrying inverse theorem and no priority claim is made.

For a hypothetical zero extension of an actual total field through a sound-soft obstacle, the distributional source would be (∂νU)δ_boundary, with ν outward from the obstacle. If the trace is nonzero there is also the negative double-layer term. We perform no such extension. Every rotation is evaluated only in its stated actual domain, and every equality continuation stays in a checked component. Both original complete exterior problems remain in the same-data antecedent. The original full alternative is unresolved.


# Appendix 1 — complete C033 carrying text

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# Appendix 2 — exact circular algebra

# A new complete periodic obstruction from the same recurrence

Complete selected proof. This is one nonorthogonal application of the unified contact mechanism, not a new construction route.

Suppose an actual exposed whole contact circle has radius R, arclength s mod 2pi R, inward radial e1 and fixed axial e2. Then kappa=1/R, kappa1=kappa, kappa2=tau=0. Assume the actual common-fluid angle is alpha=p*pi/3, p=1 or2, and both normal-plane wall graphs have f_i,2=f_i,3=0. Let a4=f_1,4, b4=f_2,4 and D4=b4-(-1)^p a4. All higher jets and all geometry away from this circle are unrestricted. This does not assert rotational symmetry of whole obstacles.

Use a=1-kappa X and V=a^(1/2) U, a real positive local multiplier. An exact product-rule calculation, not a surrogate PDE, gives

 (Delta+k^2)U=a^-1/2 [Delta_perp V+k^2 V+a^-2 L V],
 L=partial_s^2+kappa^2/4.

Let n be the first nonidentically zero transverse degree of V; 3 divides n. Write V_n=A H_n. The whole-wall traces through degree n+2 are zero on the two rays because graph coefficients2,3 vanish. The complete intermediate equations give

 V_(n+1)=0,
 V_(n+2)=-[(k^2+L)A]/[4(n+1)] * (X^2+Y^2) H_n.

There is no hidden harmonic freedom at these nonresonant degrees. At degree n+1 of the PDE,

 Delta_perp V_(n+3)=-2 kappa (L A) X H_n.

Write H_j=Im(X+iY)^j and r^2=X^2+Y^2. Since X H_n=(H_(n+1)+r^2 H_(n-1))/2, a particular solution is

 W=-kappa (L A)[r^2 H_(n+1)/(4(n+2))+r^4 H_(n-1)/(8(n+1))].

Its value at ray1 is0 and at ray2 is

 W(v2)=-kappa (L A) cos(n alpha) sin(alpha) n/[8(n+1)(n+2)].

The actual degree n+3 wall values are -n a4 A and -n cos(n alpha)b4 A. Adding the two harmonic terms of degree n+3, and using sin((n+3)alpha)=0, yields EXACTLY

 L A = c_n D4 A, c_n=8(n+1)(n+2)/(kappa sin alpha)>0.       (C)

Thus (-partial_s^2+c_n D4-kappa^2/4)A=0 periodically. Every k^2 term was retained; it cancels from this first resonant condition because the preceding radial term already has zero ray traces.

