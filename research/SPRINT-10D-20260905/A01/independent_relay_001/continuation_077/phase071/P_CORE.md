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
