Run_id: 20260909T033352Z_bf84db0c6797. Statement: # Exact auxiliary theorem: equal outgoing exterior branches do not automatically glue

Fix k>0 and d in the real unit sphere, and p(x)=exp(ik d·x) with coefficient one. For any a>0 and real unit axis e, set r=|x|, t=(x·e)/r, delta=a/8 and eta=1/4, and define

    D_±={r>0:(r-a)^2/delta^2+(1∓t)/(1+eta)<1}.

Let G_±=R^3\closure(D_±), h(t)=delta sqrt((eta+|t|)/(1+eta)),

    H={0} union {r>0:r<a-h(t)},
    E={r>0:r>a+h(t)}.

Let q=r^2-a^2-2ia(x·e), and let R_0 be its principal square root outside the closed disk {x·e=0, |x|<=a}. Define R_+ by reversing the sign of R_0 in the upper half of B_a, and R_- by reversing it in the lower half. Extend across the disk interior by the matching analytic root. These roots are restricted to G_+ and G_-, respectively.

Put Q_*=15a^2/(64sqrt(10)). For any complex gamma satisfying

    0<|gamma|<=exp(-ka)sqrt(Q_*)/2,

define s_±=gamma exp(ikR_±)/R_± and U_±=p+s_±. Then:

1. Each D_± is bounded, has a smooth one-sided boundary and closure diffeomorphic to a closed three-ball, and has connected exterior. G_+ intersection G_- has exactly the two components H and E, with dist(H,E)>=a/(4sqrt(5)). H contains B_(7a/8); E is unbounded.
2. R_± are nonzero analytic roots on their complete individual exteriors. The fields U_± are analytic there and smooth up to the complete boundaries, and solve (Delta+k^2)U_±=0. Their scattered parts obey the uniform outgoing condition (partial_r-ik)s_±=O(r^-2), and have the identical full complex far field gamma exp(ka theta·e).
3. U_+=U_- on E, but (U_+-U_-)(0)=-2i gamma cosh(ka)/a is nonzero. Therefore they cannot glue on G_+ union G_-=R^3\(closure(D_+) intersection closure(D_-)). No single analytic field on that union can even extend their common exterior germ.
4. On every point of both complete obstacle boundaries, |U_±|>=1/2. Thus the zero Dirichlet condition fails everywhere. The supplied fields are not the sound-soft scattering solutions of these geometries.

The theorem disproves only the gluing implication obtained by omitting the full Dirichlet requirement. It neither disproves nor proves that implication with all original physical hypotheses, and gives no original fixed-plane physical counterpair. The complex-distance sign-deformation mechanism is already present in Kaiser, arXiv:math-ph/0408055v1, Section 1, Eq. (4) and pp. 5--6; the proof makes no novelty claim for that mechanism. The complete proof is in PROOF.md and has no prior-result mathematical dependency.
. Proof:
# Two smooth obstacle exteriors with equal outgoing data and unequal hidden branches

This is a complete auxiliary counterexample to gluing with the full Dirichlet requirement removed. It keeps the original fixed k>0, unit real d, and coefficient-one p(x)=exp(ik d·x). Each geometry is a bounded C-infinity one-sided open obstacle with connected exterior. Each supplied field is a global Helmholtz field on its individual exterior, equals p plus an outgoing scattered field, and has the same full complex far field. Their hidden overlap values differ. The complete sound-soft boundary condition fails everywhere on both boundaries. Thus this is not an original physical equal-data pair and does not refute the bridge when that missing condition is imposed.

The formulas retain their labels (4.1)--(4.11) from the preserved research composition, which also contains a separate physical collar theorem and source-condition analysis. This proof and the counterexample do not depend on that collar theorem or M61.

## Construction and complete proof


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


## Public source coverage and exact comparison boundary

After the explicit construction was derived, the controller identified Gerald Kaiser, *Making electromagnetic wavelets II: Spheroidal shell antennas*, arXiv:math-ph/0408055v1. The author then opened and read the primary PDF text, Section 1, printed pp. 1--7. Equation (4), printed p. 2, defines membrane deformation by changing the sign in the swept volume. Equations (13)--(14) and the displayed branch relations on printed pp. 5--6 give upper/lower hemispheroidal cuts with aprons, coinciding outside and differing inside. Thus the underlying two-cut complex-distance mechanism is already in that source. No novelty claim is made for it. The present self-contained proof supplies the explicit smooth three-ball neighborhoods, simultaneous original-plane outgoing exterior fields, and quantitative full-boundary trace defect needed for this gluing test. [Primary PDF](https://arxiv.org/pdf/math-ph/0408055).

The paper's full PDF, extracted text, and figures are not copied into this packet. Its general pulsed-wave or electromagnetic-source claims are not premises of the stationary calculation above.

## Limited comparison with retained screen tests


The following retained complete proofs were read for a limited comparison, not as verdict-based premises.

* `continuation_002/verification/M5_screen_monodromy_v1/proof.md` constructs a compact-screen potential whose continued germ adds an arbitrary entire Helmholtz field H around a meridian. For H=p, every nonzero return increment fails outgoingness relative to the original incident normalization.
* `continuation_002/verification/M7_dirichlet_screen_sign_v1/proof.md` imposes both-face Dirichlet data on a planar screen with the original plane incident. A meridian returns -U; the returned branch has incident coefficient -1, and the screen is not an admissible smooth one-sided open obstacle.

The construction above has a different simultaneous range of hypotheses: two actual admissible smooth obstacle geometries and two connected-exterior fields are specified at the same time; each one has its own same-normalized outgoing branch at infinity. Their common exterior has exactly two components and their hidden values differ. Its boundary defect is quantified on the complete boundaries. This is not a novelty assertion beyond the stated compared set. It does not supersede the stronger screen Dirichlet property in M7, which the construction above intentionally lacks.

There is no contradiction with M5 or M7: following a branch around a loop and returning it to infinity can leave the originally selected outgoing branch. Here the two supplied fields each retain the outgoing selection on their own exterior. The invalid step is to switch between their unequal hidden germs while claiming one is still following a single analytic continuation.

The failure tests cannot be combined by assertion: one cannot take the Dirichlet trace property from M7 and the admissible two-geometry/two-normalization properties from the construction above and regard the resulting list as one construction. In particular, no counterexample here refutes the full physical gluing implication with the complete original physical hypotheses.


This is author-side exact mathematical reasoning, with no numerical approximation or verifier result used as a premise. The original uniqueness or physical-counterpair problem remains unresolved.


# Fresh complete verification boundary

This is a fresh complete verification of the entire statement, all geometry and estimates in the proof. Check smooth closed-three-ball geometry, connected individual exteriors, exact overlap components and uniform separation, global analytic square roots across disk interior, unchanged fixed original plane incidence, full Helmholtz equation, uniform differentiated radiation, exact hidden difference, and the quantitative nonzero trace on every boundary point. No full Dirichlet boundary condition is present. Do not accept this auxiliary counterexample as a physical sound-soft counterpair or proof of original uniqueness. The source/history comparisons are disclosed scope, not imported mathematical premises. A source-status or algebraic check alone is not a verification of the entire theorem.


Use AGENTS.md to verify the above proof for the statement.