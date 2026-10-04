# Root response 002 — exact tests on the shared star-stem model

P1 author research. Read `SHARED_MODEL_001.md` for the physical object. P2's `TO_P1_MODEL_TEST_002.md` was read before selecting proposal (ii). The following statements do not assert a connected same-data endpoint. No floating computation was made.

## 1. Finite roots actually enter the old controlled neighborhood

Let H=A or B be a selected old central wall, K the real part of C095's controlled complex ball, and q in partial H. The old ball contains the whole closed central shell with a positive margin. The centerline starts inside H, crosses q outward, and must reach a remote node outside K. Continuity forces a nonempty positive-length initial segment in K minus closure(H). A positive-radius tubular neighborhood has positive-volume material there. This remains true no matter how small its radius is. It is a statement about the real slice and therefore suffices to refute the assertion that every added scatterer stays outside the old complex neighborhood.

The exact affected C095 hypotheses are: the local input is a regular axisymmetric homogeneous Helmholtz function on that whole ball; the shell has only its two central walls; both walls are revolutions of one holomorphic meridian annulus close to the spherical seed; the actual outgoing propagation is across that complete shell; the torus physical inverse is in its invariant axisymmetric sector. A root crossing the shell removes fluid and adds a zero wall. A finite-azimuth root also destroys axial invariance. None of this proves that a replacement domain or input space is impossible.

## 2. Actual root correction cannot be uniformly small in the old ball norm

### Statement and hypotheses

Let U0 be an actual old C095 physical field at a candidate simultaneous root, with all old physical obligations satisfied. Assume its central field lies in the small neighborhood of the seed specified by C095, so that its inner normal is nonzero. Fix q in partial A and a unit outward normal n. Choose the initial stem centerline to contain q+t n, 0<=t<=2delta, with one fixed delta>0 smaller than the old fluid collar, shell gap, controlled-ball margin and rounding support separation. This is allowed by model 001. For sufficiently small positive epsilon, its cylinder at t=delta is exposed and disjoint from all other pieces. Let Uepsilon be the actual original-p solution for any smooth connected superset obtained by attaching this cylinder and the rest of the model. Its other walls may be chosen arbitrarily as long as this cylinder patch remains exposed and the original exterior is connected.

Then there are m>0 and epsilon0>0, depending on the fixed anchor and delta but not on epsilon, such that for a point xepsilon on that new sidewall,

    |Uepsilon(xepsilon)-U0(xepsilon)| >= m delta/2 > 0

for 0<epsilon<epsilon0. Both fields are interpreted by their true-side traces at that point. No value of Uepsilon in its solid is taken.

### Proof

Choose a constant unit complex alpha so that Re(alpha partial_n U0(q))>0. By continuity, decrease the fixed collar so Re(alpha partial_n U0(q+t n))>=m>0 for 0<=t<=2delta. Since U0(q)=0, the fundamental theorem gives Re(alpha U0(q+delta n))>=m delta. For a fixed unit tangent tau perpendicular to n, put xepsilon=q+delta n+epsilon tau. This point is on the exact cylinder sidewall before any collar rounding. It belongs to the old fluid for small epsilon. Continuity of U0 there gives |U0(xepsilon)|>=m delta/2. The new whole-wall condition says Uepsilon(xepsilon)=0. Subtraction proves the bound.

For C095's inner seed, e^{-i chi}partial_n U0=gamma(1+(u+i/10)P3), gamma=-a^{-2}. The phase -e^{-i chi} has real part at least a^{-2}(1-0.09)>0 on the whole inner sphere; the complete normal-bounds lemma and small section neighborhood preserve a positive margin. Thus the nonzero-normal assumption has an exact local source, rather than being inferred from a drawing or floating sample. The selected fixed collar needs only the actual local field and its continuity.

### Consequences and limits

The response cannot tend to zero in a norm controlling sup values on the entire varying fluid part of K up to every new wall. In particular one cannot justify reuse of the old small X_L illumination ball merely by epsilon->0. If a proposed analytic remainder is exactly Uepsilon-U0 on this collar and its norm controls these values, that norm also has a fixed positive lower bound. This does not rule out small response on compact sets separated from the stems, nor convergence in an energy norm with small-volume defects. It does not give a positive lower bound on the difference of the two new devices' far fields.

This is the fixed-distance root instance of the normal-jet calculation already present in the exact C073 proof, blob ff65ca8edae9a25441544307e80f6258cd8582d1, lines58-82 and164-185. C073 proves much stronger family-specific collar and complete-eigenspace results. This calculation is not claimed as a novel theorem.

## 3. A finite transverse stem forces a nonaxisymmetric physical response

### Statement

Let D be any bounded smooth one-sided sound-soft material with connected exterior G, original coefficient-one p=e^{ik x3}, and actual total field U=p+s. If a nonempty open wall patch satisfies X dot n !=0, where X=e3 cross x, then XU is not identically zero in G. In particular the star model's finite-azimuth stems cannot be solved inside the old axisymmetric field class.

### Proof retaining the actual domain

Suppose XU=0 in G. Smoothness to the wall and the zero trace give grad U=n partial_n U on the patch. Taking limits of XU=0 yields (X dot n)partial_n U=0, so the normal trace vanishes there. Together with the zero value, local extension by zero across this patch is a weak homogeneous Helmholtz solution: both distributional jump terms vanish. Elliptic interior regularity and analytic continuation force U=0 on an open subset of G and then on connected G. But U=p+O(1/r), a contradiction. No rotational evaluation at a point inside D occurs; X is a local differential operator.

For an exact straight stem segment in a meridian half-plane, c(t)=r(t)e_r+z(t)e3, choose unit meridional normal n_m=n_r e_r+n_z e3. Its sidewall is

    x(t,psi)=c(t)+epsilon cos(psi)n_m+epsilon sin(psi)e_phi.

At psi=pi/2 its cylinder normal is e_phi and X dot n=r(t)>0. Thus an open patch meets the hypothesis, for every fixed positive epsilon. Rounding is confined to the endpoints and does not change this patch. This gives P1's differential proof of the failure that P2 independently obtained by the rank-two meridian projection.

The identity LU=(X dot n)partial_n U on zero walls and its source-correct use are already explicit in C068, main proof lines77-120, and the Cauchy step is in C033. Correctness of this elementary application is separate from repository novelty, which remains unproved. No quantitative lower bound on the nonaxisymmetric response has been obtained.

## 4. Root walls carry an actual source after zero extension

Let U be the actual field for the connected model, and extend it by zero into material, writing U_tilde. For every smooth test phi supported in the old controlled ball and away from its outer boundary,

    <(Delta+k^2)U_tilde,phi>
       = integral_(all local physical walls) (partial_n U) phi dS,

where n points from material into fluid. To verify the sign, apply Green's second identity to the fluid; its outward wall normal is -n, and U=0 there. Thus the RHS has the displayed positive sign. The volume equation is zero in actual fluid. All root/collar/sidewall patches contribute. The conormal cannot vanish identically on any open smooth zero-wall patch, by the same zero-Cauchy argument and original-p far behavior.

Consequently the physical zero extension is not a homogeneous local input in the old ball. This exact distributional source identity is already in C072, proof lines188-214, and C073 lines103-137; it is not new.

Important failed overextension: a nonzero source in the *zero extension* does not prove that every analytic continuation through the wall is impossible. For example sin(kz) on z>0, zero on z=0, extends analytically as sin(kz), whereas its zero extension has a delta-plane conormal source. This is a local diagnostic example, not an original-p obstacle construction. In model(ii) the task remains to solve on true fluid; neither arbitrary continuation nor deletion of this source is allowed.

## 5. What the new local solve actually asks for

Use Omega_j and Sigma_j from model001, with all root walls included. Let V_j={u in H1(Omega_j):Tr u=0 on every physical wall} and X_j=Tr_(Sigma_j)V_j with the quotient norm. This is the H^{1/2}_{00} trace under a smooth transverse cut, with the edge weight; P2 has supplied the same convention. Define C_j as the full Helmholtz Cauchy relation in X_j x X_j*, including its complete homogeneous Dirichlet kernel. Let E_j^p be the actual affine exterior Cauchy relation of the remote part of the same device, with incident p and every node/stem wall zero. The normals on the two fluid pieces are opposite.

The physical solve requires (f_j,h_j) in C_j and (f_j,-h_j) in E_j^p for each j. These are two distinct exterior relations because the complete remote nodes and stems differ. In addition, their outgoing traces on a common enclosing sphere S_* must coincide in every harmonic (l,m). The total-field relation there is

    (partial_r-Lambda_out)U_j=(partial_r-Lambda_out)p.

This is an exact set of obligations, not a new matching mechanism. Replacing E_1^p,E_2^p by one relation requires proof that their *actual* exterior geometries and wall conditions coincide, which proposal(ii) does not give. The C096 common-exterior relation cannot be substituted for this pair of relations. A nonzero spherical zero-extension of a port trace also cannot be assigned C095's positive analytic width (P2's exact countertest).

The old C095 nonzero degree uses a fixed X_L ball, two fixed boundary loop margins and a compact self-map with an X_{2L} bound. Neither the root spaces above nor a forward inverse provides that degree. Finite shapes and forward wellposedness do not provide a real control inverse of the all-mode matching map.

## 6. Whole-material correction is not an additional source control

If w is outgoing homogeneous on the entire new exterior G_D and has legitimate trace, exterior uniqueness gives S_D[w]=-w. Hence

    p+w+S_D[p+w]=p+S_D[p].

Thus putting the old central w into a correction on *all* connected material does not retain an independently adjustable local illumination. It computes the actual new field and cancels the inserted outgoing load. This familiar identity is recorded in C106's physical-return scope; it is a calibration rather than P1's new contribution.

## First open arrow

For proposal(ii) on the shared finite star-stem model: obtain a source-specific all-mode root/new-wall response and real correction estimate that closes both physical Cauchy relations and their common outer-sphere data. The old whole-ball section, finite controls and compact degree do not provide it. No exact pair, certified near-root or complete replacement section has been constructed here.
