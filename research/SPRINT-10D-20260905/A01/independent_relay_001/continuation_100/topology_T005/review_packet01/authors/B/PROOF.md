# Complete author derivations for B1--B3

Read STATEMENT.md for the hypotheses. These are supporting author arguments with no verifier submission or independent acceptance. They do not assert an original-plane equal-data pair or full-class uniqueness.

## 1. Exact seed separator calculation

The only C095 seed facts used here are explicit formulas, not its section, inverse or determinant certificate. From j0(r)=sin(r)/r and y0(r)=-cos(r)/r,

    phi0(r)=j0(r)y0(a)-y0(r)j0(a)=-sin(r-a)/(ar).

The prescribed T*=(-15+sqrt(160pi^2-375))/4 is positive: pi>3 gives 160pi^2-375>1065>225. Thus a=-pi+sqrt(pi^2+T*)>0, b=a+2pi>a, and r*=a+5pi/2>0. At r*, phi0=-1/(ar*).

For real x,y,u,v, with v nonzero,

    |x+(u+iv)y|^2
      =(u^2+v^2)[y+ux/(u^2+v^2)]^2
        +v^2 x^2/(u^2+v^2).

Here x=phi0(r*) is real, y=phi3(r*)P3(theta3) is real on the entire real sphere, and v=1/10. Because u<=9/100,

    v/sqrt(u^2+v^2) >= 10/sqrt(181).

Multiplication by e^(i chi) preserves the modulus. This proves |U0|>=eta at every point of the sphere, without discarding any angle. No value or lower bound for phi3 is needed; its possible zeros cause no division. The complete U0 is the supplied two-mode exact auxiliary reference, not the original plane.

## 2. Actual boundary crossing and true-side trace

Because D is open and connected in Euclidean space, it is path connected (the path components are open, and a union of other components would disconnect it). A material path connecting radii below and above r* meets S_r*. Thus S_r* contains an interior material point. By hypothesis it also contains a point of G. Let F=G intersect S_r*, a nonempty proper relatively open subset of the connected sphere. Its relative boundary is nonempty. For x0 in that relative boundary, x0 lies in closure(G); it cannot be in G because F is relatively open, and cannot lie in D because D is open and disjoint from closure(G). Thus x0 is in partial D intersect S_r* intersect closure(F).

The actual exterior solution is continuous up to a smooth sound-soft wall and has zero trace. Approach x0 by points of F. The error |U-U0| tends to |U0(x0)|>=eta. This proves B1. Smoothness is used only to supply the actual continuous zero trace, not to extend a PDE through the material. The Helmholtz equation and outgoing condition specify U but play no additional role in this trace lower bound.

Returning to x=k^(-1)Oy replaces the separator by its physical radius r*/k and U0 by U0(k O^T x). The coefficient-one physical incidence remains exp(ik d·x). The error bound has the same amplitude eta. The physical frequency is not adjusted.

## 3. A concrete no-shared-wall connected geometry

Start with a straight embedded tree having a central vertex at the origin and finitely many remote vertices beyond S_r*. Use disjoint vertex balls and sufficiently narrow nonintersecting positive-radius tubular neighborhoods of the edges. Round the finitely many joints in local balls. Choose the tree to avoid, for example, a fixed ray opposite its main branch so that this ray's point on S_r* remains fluid. The central vertex ball radius is below r*. Every remote ball is outside r*. This is a bounded smooth actual material.

Its topology can be checked by successively removing leaves. Joining two disjoint 3-balls by one tube attached on boundary disks gives a 3-ball: in disk-times-interval coordinates at the attachment, it is a stretched ball, and the rounding is an isotopy supported at the two disks. Induction over the finite tree gives a ball. It has one spherical boundary and connected full exterior; equivalently the same local attachment isotopies realize it as an ambiently deformed ordinary ball. Connecting tori instead would retain their handles and is not an SC construction.

Two regular neighborhoods may be chosen with strict inclusion of closures, separate central radii near a and b, enlarged remote balls and strictly enlarged tubes, with joint rounding inside their strict separation margins. Both remain thin compared to r* and leave the chosen ray fluid. Their boundaries are disjoint, so no common exposed open wall is retained. Their actual U1,U2 are defined by their respective full exterior unit-plane problems. Applying B1 to each separately proves that neither can preserve a uniformly eta-small approximation to the complete reference field on its exposed separator.

This does not say these ball-like remote lobes implement C095's beams. They do not inherit the torus theorem. Rather, it is a concrete SC connector model and a quantitative necessary deformation budget. To preserve the old local analytic return in a complex ball covering S_r*, the total field comparison would have to imply the excluded real trace comparison. A statement of convergence only on compact sets avoiding the connector does not do that. If a proposal removes the entire separator from fluid, it changes this model and falls outside B1.

## 4. A different geometry: a blind fluid indentation

Take a smooth ambient image of a closed ball with a north-facing blind indentation. In a meridian half-plane its boundary follows the outer surface toward the mouth, goes down one side of a neck into a rounded enlarged chamber, returns through the axis at the blind end, and closes along the other meridian by revolution. Use a simple smooth meridian arc meeting the axis orthogonally at its two ends, with cylindrical neck segments and smooth transitions. One may equivalently create it by pushing an unknotted boundary disk inward by an ambient isotopy. The resulting material is a smooth embedded ball, not a shell with a removed disconnected fluid cavity. The chamber communicates with infinity through its neck and is part of the full exterior.

Use any exact straight segment N=(0,L)xSigma strictly between the two transitions; those transitions are included in chamber C and outer region E. Artificial port corners in these subdomains are allowed in the Sobolev decomposition; the actual physical wall remains smooth. The chamber is bounded and its physical wall except the port is Dirichlet. A second separately displaced version can have all walls distinct. For instance a sufficiently small positive outer parallel offset of the entire smooth material retains the ball topology and a narrower open neck; positive reach gives a strict nested pair with disjoint walls. This last nearby pair is only a concrete legal geometry, not a claim of nonuniqueness beyond known local uniqueness ranges. The response analysis below concerns the full geometry at any fixed finite neck size and does not rely on shrinking that offset.

The new model abandons the central detached ball plus remote material decomposition. There is no claim that its chamber input belongs to C095 X_L or that the old inverse applies to it.

## 5. Full cylindrical propagation

Let {phi_n} be a real orthonormal complete eigenbasis of the transverse Dirichlet Laplacian on Sigma, with eigenvalues mu_n repeated by multiplicity. It can be constructed by solving the coercive Dirichlet Poisson problem, whose inverse on L2 is compact and self-adjoint by Rellich compactness. The spectral theorem then gives the basis and eigenvalues tending to infinity. On a circular section the index includes all radial and sine/cosine azimuthal modes; no simple-eigenvalue assumption is made.

For a source-free Helmholtz solution in N with zero lateral trace, its projected coefficient v_n(z) satisfies v_n''-(mu_n-k^2)v_n=0 weakly, hence classically in the open segment. Write kappa_n=sqrt(mu_n-k^2)>0. With endpoint coefficients a_n,b_n the exact solution is

    v_n(z)=a_n sinh(kappa_n(L-z))/sinh(kappa_n L)
            +b_n sinh(kappa_n z)/sinh(kappa_n L).

Consequently

    -v_n'(0)=kappa_n coth(kappa_n L)a_n
                       -kappa_n csch(kappa_n L)b_n,
     v_n'(L)=-kappa_n csch(kappa_n L)a_n
                       +kappa_n coth(kappa_n L)b_n.

Finite sums give these identities directly. Passing to the trace spaces by the spectral energy norm gives the full equations; tails are controlled by the same norm, not discarded. This formulation includes the edge compatibility of a trace from a function that vanishes on the lateral wall. The space P is the spectral domain of K^(1/2), equivalent to the zero-edge H^(1/2) trace space, and P* is its dual.

Outward normal fluxes from two adjacent fluid subdomains have opposite signs. At z=0, n_C=+e_z, so q_C=v'(0)=-T a+S b. At z=L the neck normal is +e_z while n_E=-e_z. For the true capped unit-plane solution Ucap and the outgoing port solution P_E b,

    U|E=Ucap+P_E b,
    partial_nE U=q_p+Lambda_E b=-v'(L)=S a-T b.

This proves both equations B2a with their signs. All old cavity/outer walls are zero in these definitions; the newly introduced neck walls are also zero. Artificial port data are the traces of this same actual U and are not independently selectable illumination controls. For two candidate obstacles this entire system is rebuilt separately on each actual domain.

Because sigma_n=csch(kappa_n L)<=sigma_1, Parseval gives the exact operator bound

    ||S b||P*^2=sum_n kappa_n csch^2(kappa_n L)|b_n|^2
                      <=sigma^2 ||b||P^2.                (5.1)

The supremum is attained on a lowest transverse eigenvector. The same formula controls every higher tail. It holds for arbitrary complex coefficients in a real basis. No truncation or symmetry of the field is used.

## 6. Complete chamber spectrum and the quantitative cost

For definiteness take H as the completion of smooth functions on the closed chamber that vanish on its physical wall, in the norm ||.||E of STATEMENT.md. This is the usual H1 mixed trace space with the port zero-edge convention. Since coth(kappa_n L)>=1,

    ||trace(v)||P <= ||v||E.                             (6.1)

The embedding H into L2(C) is compact: the E norm controls H1 and the chamber is bounded Lipschitz. Let J:H->H be defined by (Jv,w)E=(v,w)L2. It is positive, compact and self-adjoint. Its eigenvectors are the chamber Robin eigenfunctions, with eigenvalues 1/(nu_j+1); equivalently

    h_T(phi_j,w)=nu_j(phi_j,w)L2.

The eigenvectors are complete in H. To see there is no missing zero-eigenspace of J, (Jv,v)E=||v||L2^2=0 implies v=0. Applying the compact spectral theorem then gives completeness. The nu_j are real, have finite multiplicities and tend to infinity. This justifies those properties instead of assuming a fixed cokernel dimension.

Green's identity for the actual chamber field gives

    h_T(U,v)-k^2(U,v)L2=<S b,trace(v)>,  v in H.          (6.2)

Thus B U=F_b under Riesz representation on H, where B=I-(k^2+1)J. Its spectral multipliers are (nu_j-k^2)/(nu_j+1). If none vanish, delta>0 since the multipliers tend to one. Equations (5.1) and (6.1) give ||F_b||E<=sigma||b||P. Therefore

    ||U||E<=sigma/delta ||b||P.

This proves B2b. Applying (6.1) and then (5.1) once more proves the sigma^2/delta bound for the complete two-pass return b -> S a. Neither a finite spectral block nor an assigned density is involved.

If Co is a valid complete inverse bound for Lambda_E+T, equation B2a gives

    ||b||P<=Co||q_p||P*+Co sigma||a||P
            <=Co||q_p||P*+(Co sigma^2/delta)||b||P.

Absorbing the last term under the stated strict inequality proves B2c. We do not infer Co uniform in geometry from ordinary direct-problem solvability. The fixed-plane q_p must be that of the genuine capped outer geometry. It is not an arbitrary regular mode or Green load.

At resonance, projecting (6.2) on every z in ker B yields <S b,trace(z)>=0. On the E-orthogonal complement the same estimate holds with the smallest nonzero spectral multiplier and the corresponding projected forcing. The kernel component is retained. Substitution into the second B2a equation determines its allowed coupling to the exterior; declaring it free would change the physical problem.

For comparison, outgoing radiation makes the imaginary part of the exterior quadratic flux definite in the appropriate sign: with the present outward normal of E, Im integral_port (Lambda_E b)conj(b) equals minus the outgoing far-field flux. This guarantees no freely radiating homogeneous physical field after full matching. It supplies no numerical uniform inverse bound for a varying trapped geometry and is not used to discard the chamber kernel.

## 7. Actual variational resonance countertest

Fix a circular Sigma with mu_1>k^2, and its finite L, so T is fixed. Choose a smooth blind stub chamber Csmall inside a continuation of the same narrow cylinder. Slice in z and apply the transverse Dirichlet Poincare inequality, extending by zero to Sigma where a slice is smaller:

    integral_Csmall |grad v|^2 >=mu_1 integral_Csmall |v|^2.

The nonnegative T boundary term can only increase this quotient, so its lowest nu_1 is at least mu_1>k^2.

Enlarge the chamber away from the fixed port collar through smooth unknotted blind shapes until it contains a ball of radius R>pi/k. Keep the mouth and an entire collar fixed, and choose a large enough outer material body to contain the enlargement. In that interior ball the radial function sin(pi r/R)/r, with its regular value at r=0, has Dirichlet eigenvalue (pi/R)^2. Extending it by zero gives an H1 trial function in the chamber with zero port trace. Its Rayleigh quotient is (pi/R)^2<k^2. Hence the final chamber has nu_1<k^2.

The enlargement can be a smooth family of diffeomorphic chambers with a fixed collar: enlarge a rounded bulb at the far end of the initial stub. Under pullback to one chamber, its H1 form and L2 mass vary continuously with uniformly elliptic smooth coefficients on each compact parameter interval; the port T form is unchanged. Comparing Rayleigh quotients in both directions yields continuity of the first eigenvalue. The intermediate value theorem gives a chamber with nu_1=k^2. This proves B3 without asserting simplicity or discarding additional coincident modes.

This chamber is a blind indentation of an unknotted ball-like material. The outer surface can also be smoothly varied everywhere if comparing different full materials, without changing the chamber argument. We do not propose two objects with a retained common exposed outer patch as an equal-data pair.

The result refutes the uniform isolated Robin inverse claim. It does not refute the complete fixed-plane scattering problem or establish a large physical response for a prescribed p: the actual outer port forcing may satisfy special compatibility or fail to excite a particular eigenspace. These issues are exactly why both full equations B2a remain obligatory.

## 8. Scalar diagnostic and remaining full tail obligation

For orientation only, restrict the algebra to one transverse scalar channel with T=t, S=s>0, chamber impedance -t+e, and exterior impedance lambda. The complete coupled equations are

    e a-s b=0,
    -s a+(lambda+t)b=-q.

At e=0 they give b=0 and a=q/s, with determinant -s^2, not a free a and not a singular full problem. Thus isolated resonance can reverse a naive attenuation argument. This is an exact algebraic diagnostic, not a realization of a chamber, an exterior DtN, or the coefficient-one plane. In the physical problem the matrices are complete operators, their off-diagonal couplings and every transverse tail remain. No finite-mode result is used to infer a target endpoint.

## 9. Dependencies, first unsupported implication and reproduction

B1 uses only the seed formulas, an elementary quadratic identity, connectedness and actual zero trace. It neither imports SECTION/N/R/J/K nor a conclusion from C033. B2 and B3 are derived here by complete modal propagation, variational compact spectral decomposition and geometric trial functions. The public resonance paper in downloads is provenance and a warning about the narrow scope of ground-state resonance results; none of its theorems is a carrying premise.

The first unsupported implication for the surviving competitor is that an actual fixed-plane solution of the complete coupled system, as both entire material walls vary, can meet the additional zero-wall conditions with a useful uniform spectral/port budget. B2 is a necessary response estimate, not that construction or an exclusion of all such constructions. CB and SC remain unresolved.

Reproduce the two elementary rational identities with evidence/exact_checks.py. Inspect the complete derivations above for the infinite sums, domains and resonance treatment; the finite check certifies none of those analytic claims. Dependency bytes are recorded in READ_HASHES.json. No floating scattering, optimization, parameter sweep, Lean or verifier was used.
