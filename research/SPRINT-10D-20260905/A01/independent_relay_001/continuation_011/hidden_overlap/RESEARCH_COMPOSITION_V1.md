# Hidden-component isolation and a two-exterior gluing countertest

Author-side bounded mathematical investigation. No verifier is called here. The original fixed-plane inverse problem is unchanged. In particular, the auxiliary counterexample below does not satisfy the sound-soft boundary condition and is not a physical equal-data pair.

## 1. The precise proposed bridge

Fix k>0, d in S^2 and p(x)=exp(ik d·x), with coefficient one. For the physical part let D_i be bounded open C-infinity one-sided obstacles, with connected exteriors G_i=R^3\closure(D_i). Their total fields U_i=p+u_i^s satisfy (Delta+k^2)U_i=0 on G_i, U_i=0 on all of boundary(D_i), and u_i^s is outgoing. Assume equal full complex far fields. Set

    G=G_1 intersection G_2,
    G_infinity=the unbounded component of G,
    H_all=G\G_infinity,
    O=G_1 union G_2=R^3\(closure(D_1) intersection closure(D_2)).

Rellich and interior unique continuation give U_1=U_2 on G_infinity. The additional proposed bridge is equality on every component of H_all, equivalently the existence of a single Helmholtz field on O whose restrictions are U_i.

The equivalence in the preceding sentence is elementary: equal functions on the entire overlap glue on an open cover; conversely any such glued function gives overlap equality. It is not an implication from equality on just one overlap component. Analytic unique continuation requires a connected domain on which the difference is already defined. Here U_1-U_2 is defined on G, whose connectedness is precisely what is unavailable.

This paper establishes a physical geometric consequence of the retained visible-contact theorem, an explicit counterexample to the bridge with exactly the full Dirichlet requirement removed, and exact formulas identifying the remaining boundary/source condition. It does not prove or refute the bridge with all original physical hypotheses retained.

## 2. A uniform collar separating all hidden components

Here is an elementary geometric lemma, isolated from the PDE dependency.

**Lemma 2.1.** Let D_1,D_2 have the smooth one-sided bounded geometry above. Suppose that no point of boundary(G_infinity) at which both obstacle boundaries are tangent has opposite outward normals. Then there is eta_0>0 such that

    dist(H_all,G_infinity) >= eta_0

when H_all is nonempty. Thus the conclusion concerns all hidden components at once, even if there are infinitely many. No finite-cell or boundary-analyticity premise is used.

**Proof.** First prove the following local fact at every a in boundary(G_infinity): there is an open neighborhood V_a of a such that

    G intersection V_a is a subset of G_infinity.             (2.1)

The point a cannot be in the interior of either obstacle, since it is in the closure of G. Also it lies on at least one obstacle boundary, since G_infinity is a component of the open set G and a cannot lie in G.

If just one boundary passes through a, the other exterior contains a neighborhood. Boundary flattening makes the common exterior in a small coordinate box a connected half-box. It meets G_infinity because a is visible, so it belongs wholly to that component.

If both boundaries pass through a transversely, two local defining functions have independent gradients. Complete these two functions to a smooth coordinate system. A sufficiently small coordinate box makes the common exterior the positive quadrant in its first two coordinates, times an interval. This is connected and meets G_infinity. Its inverse image proves (2.1).

If both boundaries are tangent, their outward normals agree by hypothesis. In a small graph cylinder the exteriors are t>f_1(y) and t>f_2(y). Shrink the base and choose the height so that both graphs lie strictly below a common horizontal level in the cylinder. Their intersection t>max(f_1,f_2) is connected: move vertically to that level and then horizontally. It meets G_infinity and hence proves (2.1). Exact local coincidence is not needed for this last elementary argument.

The boundary of G_infinity is compact: outside one containing ball all of space belongs to G_infinity. Cover that boundary by finitely many neighborhoods satisfying (2.1). Their union V contains a uniform metric neighborhood of the compact boundary. In particular there is eta_0>0 such that

    {x:dist(x,boundary(G_infinity))<eta_0} subset V.

No point of H_all lies in V, so its distance to boundary(G_infinity) is at least eta_0. For a point outside G_infinity its distance to that open set equals its distance to its boundary; this follows, for example, by taking a segment to a point in G_infinity and its first entry point, and then taking infima. The claimed separation follows. This proves the lemma.

**Physical corollary 2.2.** Under the complete original physical assumptions in Section 1, Lemma 2.1 applies.

The precise additional dependency is the opposite-normal exclusion in Lemma 5 of the complete retained `continuation_010/visible_contact/PROOF.md`, also present in `research/native/second_pass/physical_mechanism_v2.md`. Its actual statement is that a contact in boundary(D_1) intersection boundary(D_2) intersection boundary(G_infinity) cannot have opposite outward normals when the boundaries are tangent. Its proof uses equal one-sided jets obtained from G_infinity, finite-order boundary unique continuation, flat-graph division, and only the G_infinity-accessible gap. The complete proof was read; no verifier opinion is a premise. A fresh submission of the physical corollary must carry that entire retained proof and its precisely instantiated boundary-frequency input. The purely geometric Lemma 2.1 is self-contained here.

This collar does not classify hidden contacts. It does not bound the number of hidden components, uniformly control their geometry, or make their branches agree. In particular it does not move the visibility premise of the retained theorem from boundary(G_infinity) to a hidden component. Section 4 gives a countertest with an explicit positive separating collar and unequal branches.

## 3. Why the full Dirichlet equations do not already give a Dirichlet difference problem

Let H be any bounded component of G in the physical setup. Each of the following two types of open smooth boundary patches exists:

    Gamma_1 subset boundary(H) intersection boundary(D_1) intersection G_2,
    Gamma_2 subset boundary(H) intersection boundary(D_2) intersection G_1.       (3.1)

To see the second assertion first, H is a nonempty proper open subset of connected G_1. If boundary(H) avoided G_1, it would be both open and closed relative to G_1 and hence equal G_1, which is unbounded. Thus choose a in boundary(H) intersection G_1. Since H is a component of G, its boundary lies outside G; at this point a must belong to boundary(D_2). In a small ball contained in G_1, the local exterior of D_2 is a connected half-neighborhood and meets H. It lies wholly in H, giving an open patch Gamma_2. Interchange the indices to obtain Gamma_1.

Put Z=U_1-U_2 on H. On these patches its actual traces are

    Z|Gamma_1 = -U_2|Gamma_1,
    Z|Gamma_2 =  U_1|Gamma_2.                                  (3.2)

Only the field belonging to the boundary owner is prescribed to vanish. The other field is analytic across that patch, but that is not a zero-value assertion. At a contact belonging to both boundaries, the two zero traces do give a zero trace for Z from H; they do not supply (3.2)=0 on the exclusive patches.

Consequently the line “both fields satisfy Dirichlet conditions, so their difference is a Dirichlet eigenfunction on H” is unjustified. Even if an additional argument supplied Z in H^1_0(H), the equation (Delta+k^2)Z=0 would give Z=0 only with an appropriate nonresonance assertion or further information. Nonresonance of every hidden region is not an original hypothesis. Neither this latter observation nor (3.2) asserts that some physical pair actually realizes nonzero traces; they identify exactly what still has to be proved.

There is also a useful global distribution identity which keeps the full boundary condition visible. Extend U_i by zero into D_i, and denote this continuous extension by W_i. Let nu_i point from D_i into G_i and let

    mu_i=(partial_nu_i U_i) dS|boundary(D_i).

Then, in distributions on R^3,

    (Delta+k^2)W_i=mu_i,
    W_i=p-Phi_k*mu_i,
    W_1-W_2=-Phi_k*(mu_1-mu_2),                               (3.3)

where Phi_k=e^(ik|x|)/(4pi|x|) and (Delta+k^2)Phi_k=-delta_0.

For the first identity, test against compactly supported smooth phi and integrate by parts in G_i. Its boundary normal is -nu_i. The zero value of U_i leaves exactly integral phi partial_nu_i U_i. The boundary densities are smooth on compact smooth surfaces. The second identity follows because W_i-p+Phi_k*mu_i is a global distributional Helmholtz solution and is outgoing outside a containing ball. Elliptic regularity makes it a global classical solution. The imaginary part of Green's identity in a ball gives zero outward flux; the outgoing far-field flux is k times its squared far-field norm. Thus its far field is zero, Rellich makes it zero outside a ball, and unique continuation makes it zero everywhere. The third identity follows by subtraction.

Equal far fields say that the surface measure mu_1-mu_2 is nonradiating. They do not say its outgoing potential vanishes on every component away from its supporting surfaces. Equation (3.3), together with the vanishing of the individual W_i throughout D_i, is an exact formulation of the physical extra constraint. It cannot be replaced by arbitrary compact-source cancellation.

In fact, if a smooth total field U does not vanish on its obstacle boundary, its zero extension satisfies instead

    <(Delta+k^2)(1_G U),phi>
      = integral_boundaryD [phi partial_nu U-U partial_nu phi] dS.              (3.4)

There is then an additional normal-derivative distribution. This is precisely a condition violated by the counterexample below; one must not transfer it into the order-zero source class in (3.3).

## 4. An explicit smooth two-exterior counterexample without the Dirichlet condition

This construction keeps k,d,p exactly as prescribed. Choose any a>0 and any real unit axis e; use z=x·e, r=|x| and t=z/r. Put

    delta=a/8,  eta=1/4,
    F_+(x)=(r-a)^2/delta^2+(1-t)/(1+eta),
    F_-(x)=(r-a)^2/delta^2+(1+t)/(1+eta),
    D_+={r>0:F_+(x)<1},  D_-={r>0:F_-(x)<1}.                (4.1)

Both sets lie in 7a/8<r<9a/8. Thus the coordinate singularity r=0 is irrelevant to their closures.

### 4.1 Complete smooth geometry and the two overlap components

Both boundaries are smooth regular level surfaces. If r is not a at a level point, its radial derivative 2(r-a)/delta^2 is nonzero. If r=a, the plus level has t=-eta and the minus level has t=eta; the corresponding tangential gradient of t is nonzero because |eta|<1. Thus grad F_± never vanishes on level 1, proving smooth one-sidedness.

For completeness each closure is a smooth embedded closed three-ball, not merely a picture of a cup. For D_+ use stereographic coordinates u in R^2 from the south pole:

    t=(1-|u|^2)/(1+|u|^2),
    theta_perp=2u/(1+|u|^2),
    w=(r-a)/delta,  v=w sqrt(1+|u|^2).

Inequality F_+<1 becomes exactly

    v^2+[(1-eta)/(1+eta)]|u|^2<1.                            (4.2)

The inverse map is r=a+delta v/sqrt(1+|u|^2), with the displayed stereographic theta. It is smooth and invertible on a neighborhood of the closed ellipsoid (4.2), since r stays positive and |u| is bounded. Therefore it gives the claimed ball diffeomorphism. Reflection z to -z treats D_-.

Individual exterior connectivity can be checked without a topological theorem. Along a ray with t>-eta the closed plus obstacle is the radial interval

    a-delta sqrt((t+eta)/(1+eta)) <= r
       <= a+delta sqrt((t+eta)/(1+eta)).

For t=-eta the interval is the single boundary point r=a; for t<-eta there is no obstacle on the ray. Any exterior point on the inner side connects radially to the origin and then along the negative e-axis to infinity. Any point on the outer side connects radially outward to infinity. Rays outside the cap offer the same paths directly. These paths remain in the open exterior (including the origin, which has positive distance from the obstacle). Thus G_+ is path connected. The reflected argument proves the same for G_-.

The union of the two closed obstacles, on every ray, is exactly the single interval with endpoints a-h(t),a+h(t), where

    h(t)=delta sqrt((eta+|t|)/(1+eta)).                       (4.3)

Indeed whenever both cap intervals exist they have the same midpoint a and hence are nested; the larger has the stated half-width. At least one exists for every t. Therefore their common exterior has exactly two components:

    H={0} union {r>0:r<a-h(t)},
    E={r>0:r>a+h(t)}.                                       (4.4)

H is star shaped about 0; E connects radially to the exterior of a containing ball. Also h>=delta/sqrt(5). Hence H is bounded, contains B_(7a/8), and is separated from E by a positive radial barrier. In particular dist(H,E)>=2delta/sqrt(5)=a/(4sqrt(5)). The sphere r=a belongs to D_+ union D_-; its northern and southern closed hemispheres belong, respectively, to D_+ and D_-. The equatorial circle belongs strictly to both.

### 4.2 Two analytic square roots with the same branch at infinity

Set

    q(x)=x_perp·x_perp+(z-ia)^2=r^2-a^2-2iaz,
    C={z=0, |x_perp|=a},
    Delta={z=0, |x_perp|<=a}.

The real zero set of q is exactly C. On R^3\Delta let R_0 be the principal square root of q, with positive real part. This is analytic: q avoids the nonpositive real axis on that domain. Let Sigma_+ and Sigma_- be the closed northern and southern hemispheres of r=a, respectively.

Construct R_+ on R^3\Sigma_+ as follows. It equals R_0 outside the sphere, and in the lower half of its interior. It equals -R_0 in the upper half of the sphere's interior. Extend across the interior of Delta by continuity. The extension is analytic and nonzero. To verify this last point explicitly, at z=0, |x_perp|<a, the upper and lower limits of R_0 are

    -i sqrt(a^2-|x_perp|^2),  +i sqrt(a^2-|x_perp|^2).

The sign choice for R_+ makes both limits the latter value. Because q is nonzero there, the analytic implicit-function theorem for R^2=q supplies the unique local analytic root with that value. It agrees with the defined roots on both half-neighborhoods. This also covers the origin. Across the southern hemisphere the defining expressions already agree. The northern hemisphere is precisely the omitted cut; its equator is the true zero ring.

Similarly let R_- equal R_0 outside the sphere and in the upper interior half, and -R_0 in the lower interior half. The matching disk limit is now -i sqrt(a^2-|x_perp|^2); it extends analytically across the disk. Its omitted cut is Sigma_-.

Consequently R_± are nonzero analytic roots on G_±, smooth on a neighborhood of their closures, since their omitted compact cuts lie strictly inside D_±. They agree with R_0 on E and satisfy

    R_+(0)=ia,  R_-(0)=-ia,
    R_-=-R_+ throughout H.                                 (4.5)

This construction does not assume that a square root chosen locally automatically globalizes, or invoke simply connectedness of an unspecified complement.

### 4.3 Helmholtz fields, unchanged incidence, radiation and unequal hidden values

For a nonzero complex constant gamma define on the respective exteriors

    s_±(x)=gamma exp(ik R_±(x))/R_±(x),
    U_±(x)=p(x)+s_±(x).                                    (4.6)

These are analytic Helmholtz fields on their entire individual exteriors. Indeed differentiation of R^2=q gives, with bilinear rather than Hermitian products,

    grad R=(x-ia e)/R,  grad R·grad R=1,  Delta R=2/R.

For f(R)=exp(ikR)/R, direct differentiation gives f''+2f'/R+k^2 f=0. The chain rule proves (Delta+k^2)s_±=0; the plane wave has the same equation.

At infinity both roots have the same uniform expansion

    R_0(r theta)=r-ia(theta·e)+O(r^-1).

Differentiation in r preserves the usual symbol estimates, directly from the analytic square-root expansion for sufficiently large r. Thus

    s_±(r theta)=exp(ikr)/r [gamma exp(ka theta·e)]+O(r^-2),
    (partial_r-ik)s_±=O(r^-2),                              (4.7)

uniformly in theta. Both scattered fields are outgoing, with exactly the same full complex far field gamma exp(ka theta·e). In fact they agree on the whole E, not only near infinity. The incident part is exactly the same original p for arbitrary prescribed d; e need not equal d.

In the hidden component H, (4.5) instead gives

    U_+-U_-=2gamma cos(k R_+)/R_+,
    (U_+-U_-)(0)=-2i gamma cosh(ka)/a !=0.                  (4.8)

There is consequently no single analytic, or even single continuous, field on G_+ union G_- which has these two restrictions. There is also no alternative analytic glued field that agrees with just their common exterior germ: if such a field existed on the union, unique continuation on each connected G_± would identify it with U_± there, contradicting (4.8).

One may interpret this as two paths of continuation to the center. The positive e-axis is unobstructed in G_- and gives the root -ia at the center. The negative e-axis is unobstructed in G_+ and gives +ia. Their continuations originate in the same exterior germ. Changing from one prescribed exterior field to the other inside H would replace a germ by a different germ; it is not analytic continuation. Outgoing selection at infinity does not authorize that replacement.

### 4.4 Quantitative failure of the only missing original condition

The complete Dirichlet condition is absent, and it fails on every point of both boundaries for a concrete nonempty range of gamma. Here is a uniform bound which does not require evaluating the roots numerically.

At a plus boundary point write w=(r-a)/delta, so |w|<=1 and

    t=(1+eta)w^2-eta.

If |w|>=sqrt(eta/[2(1+eta)]), then

    |q|>=|r^2-a^2|>=delta(2a-delta)sqrt(eta/[2(1+eta)]).

If |w| is smaller, then |t|>=eta/2 and

    |q|>=2ar|t|>=a(a-delta)eta.

The same estimates hold on the minus boundary after reflection. With the fixed values delta=a/8 and eta=1/4, both cases imply

    |q|>=Q_*:=15a^2/(64sqrt(10))>0.                        (4.9)

For every real x and either root, |Im R|<=a: indeed

    |q|^2=(r^2-a^2)^2+4a^2z^2 <=(r^2+a^2)^2,
    (Im R)^2=(|q|-(r^2-a^2))/2 <=a^2.

It follows that on both full boundaries

    |exp(ikR_±)/R_±|<=exp(ka)/sqrt(Q_*).

Choose any gamma satisfying

    0<|gamma|<=exp(-ka)sqrt(Q_*)/2.                         (4.10)

Since |p|=1 on real space, (4.6) now yields

    |U_±|>=1/2 on all of boundary(D_±).                     (4.11)

Thus the two smooth bounded one-sided geometries, connected individual exteriors, fixed coefficient-one incidence, global individual exterior Helmholtz equations, outgoing scattered fields, and equal full complex far fields are all present. Exactly the full zero Dirichlet condition is not present. No alternative illumination is used to hide this failure. The displayed fields are not the physical sound-soft scattering solutions of these geometries.

## 5. What this countertest changes, and what it does not

The following retained complete proofs were read for a limited comparison, not as verdict-based premises.

* `continuation_002/verification/M5_screen_monodromy_v1/proof.md` constructs a compact-screen potential whose continued germ adds an arbitrary entire Helmholtz field H around a meridian. For H=p, every nonzero return increment fails outgoingness relative to the original incident normalization.
* `continuation_002/verification/M7_dirichlet_screen_sign_v1/proof.md` imposes both-face Dirichlet data on a planar screen with the original plane incident. A meridian returns -U; the returned branch has incident coefficient -1, and the screen is not an admissible smooth one-sided open obstacle.

Section 4 has a different simultaneous range of hypotheses: two actual admissible smooth obstacle geometries and two connected-exterior fields are specified at the same time; each one has its own same-normalized outgoing branch at infinity. Their common exterior has exactly two components and their hidden values differ. Its boundary defect is quantified on the complete boundaries. This is not a novelty assertion beyond the stated compared set. It does not supersede the stronger screen Dirichlet property in M7, which Section 4 intentionally lacks.

There is no contradiction with M5 or M7: following a branch around a loop and returning it to infinity can leave the originally selected outgoing branch. Here the two supplied fields each retain the outgoing selection on their own exterior. The invalid step is to switch between their unequal hidden germs while claiming one is still following a single analytic continuation.

The failure tests cannot be combined by assertion: one cannot take the Dirichlet trace property from M7 and the admissible two-geometry/two-normalization properties from Section 4 and regard the resulting list as one construction. In particular, no counterexample here refutes the full physical gluing implication in Section 1.

## 6. Exact remaining physical condition and research outcome

The new physical geometric consequence is uniform separation of H_all from G_infinity. It removes the possibility that hidden components accumulate directly onto the visible front. It does not identify the fields across their inaccessible overlap.

The exact unclosed physical condition may be stated in either of two equivalent ways:

1. Prove that the particular physical fields, with their complete individual Dirichlet conditions, satisfy U_1=U_2 on every hidden component H; or
2. Prove that the particular nonradiating single-layer measure mu_1-mu_2 in (3.3), with each W_i vanishing throughout its own obstacle, has zero potential on every such H.

The boundary equations (3.2) and source equation (3.3) preserve the information which the tested shortcuts discard. Neither outgoingness alone nor the new positive collar supplies these conditions, as demonstrated by Section 4. Conversely, the counterexample violates (3.3)'s individual zero-extension hypotheses and therefore cannot decide whether those hypotheses eliminate the obstruction.

Even a proof of that physical gluing condition would need a separate argument to turn a common field with two complete zero boundaries into equality of the obstacles; the present paper does not insert such an implication. The original fixed-plane uniqueness or exact physical counterpair remains unresolved by this bounded investigation.

No numerical result, source download, installation, branch mutation, native verifier, or B action is used. All construction and estimate steps above are exact. The only imported substantive physical geometry input is the complete retained visible-contact proof specified in Section 2; the auxiliary counterexample is independent of it.
