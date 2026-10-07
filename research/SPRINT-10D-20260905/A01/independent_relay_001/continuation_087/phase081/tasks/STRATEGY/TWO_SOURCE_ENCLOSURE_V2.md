# V2: no complete enclosure for arbitrary two nonzero coefficients

Terminal verdict: CHECKPOINT

Original problem remains UNRESOLVED. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured gpt-6-astra/ultra, effective backend UNVERIFIED. This is AUTHOR_RESEARCH, not a fresh verifier result. No verifier, model session or child was launched by this role.

The earlier equal-magnitude proof is preserved verbatim in FOLLOWTHROUGH_DECISION.md, SHA256 04bbec567fcb3a6d78b88bd33411f9eea8cc7a631de2e5c02983ffd606026b5a. The lead supplied the stronger similarity invariant below; this version checks and incorporates it in a complete standalone proof. It is a collaborative mathematical strengthening, not a claim of independent discovery. Independent review is requested through the lead and is not presumed.

## Exact selected statement

Fix the ORIGINAL k>0 and d in S2, with coefficient-one incident p_d(x_phys)=exp(ik d dot x_phys). Choose any real unit e1 perpendicular to d and put e2=d cross e1. In the dimensionless orthogonal coordinates

    X=(x,y,z)=k(e1 dot x_phys,e2 dot x_phys,d dot x_phys),

the incident field is exactly p=exp(iz). Define the complete closed disks

    K_plus={(x,y,0):(x-2)^2+y^2<=1},
    K_minus={(x,y,0):(x+2)^2+y^2<=1},
    Omega=R3 minus (K_plus union K_minus),

and choose the principal analytic branches

    R_plus=sqrt((x-2)^2+y^2+(z-i)^2),
    R_minus=sqrt((x+2)^2+y^2+(z-i)^2),

with positive real part on Omega. For arbitrary TWO NONZERO complex constants A and B, set

    q=A exp(iR_plus)/R_plus+B exp(iR_minus)/R_minus,
    U=exp(iz)+q.                                          (S)

Then there is no bounded nonempty open set D satisfying BOTH:

1. K_plus union K_minus is compactly contained in D;
2. U vanishes on the ENTIRE boundary of D.

No connectedness, smoothness, convexity or topology assumption on D is needed for this exclusion; it therefore applies in particular to every admissible smooth enclosure in the original problem. The two source coefficients may have arbitrary unequal magnitudes and arbitrary relative phase. All full branch disks and their rims are retained.

This excludes a complete physical zero wall for this explicit outgoing construction family under the stated source-enclosure hypothesis. It is not a statement that every obstacle having this far field must enclose the disks. It does not prove original uniqueness or construct an original counterpair.

## Lemma 1: a similarity invariant of the radial outgoing spiral

For r>0 let f(r)=exp(ir)/r, regarded as a real plane curve with orientation of increasing r. Its first two derivatives are

    f'(r)=exp(ir)(ir-1)/r^2,
    f''(r)=exp(ir)(-r^2-2ir+2)/r^3.

Thus f is regular and real analytic, and its speed is

    sigma(r)=|f'(r)|=sqrt(1+r^2)/r^2.

Using the signed-curvature convention

    kappa=Im(conjugate(f') f'')/|f'|^3,

direct multiplication gives

    Im(conjugate(f') f'')=1/r^2,
    kappa(r)=r^4/(1+r^2)^(3/2)>0,
    kappa'(r)=r^3(r^2+4)/(1+r^2)^(5/2).

Let ell be oriented arclength for increasing r. Since d ell/dr=sigma,

    d kappa/d ell=r^5(r^2+4)/(1+r^2)^3,
    I(r):=(d kappa/d ell)/kappa(r)^2
          =(r^2+4)/r^3=1/r+4/r^3,                       (1)
    I'(r)=-1/r^2-12/r^4<0.

For a nonzero complex coefficient C, multiplication by C is a rotation and a positive scaling by |C|. Translation does not affect speed or curvature. On C f(r)+c0, the speed is |C|sigma, the curvature is kappa/|C|, and its arclength curvature derivative is (d kappa/d ell)/|C|^2. Hence the quotient I is unchanged. Under an increasing regular reparameterization it is also unchanged. These formulas follow directly from the displayed derivative definition and require no global simplicity of a curve.

Under a decreasing regular reparameterization, signed curvature changes sign. This will first exclude decreasing parameter correspondence before (1) is compared.

## Lemma 2: isolated intersections for arbitrary nonzero coefficients

For any nonzero complex A,B and any nonzero complex c0, every solution in (0,infinity)^2 of

    A f(r)+B f(s)=c0                                     (2)

is isolated.

Proof. Fix one solution (r0,s0). Because B f'(s0) is nonzero, choose a fixed real linear projection of the complex plane which is nonzero on that derivative. The projected real equation in (2) has nonzero partial derivative in s. The real-analytic implicit function theorem solves it near (r0,s0) as a unique real-analytic s=eta(r). The remaining real component is a scalar real-analytic equation in r.

If distinct solutions of (2) accumulated at (r0,s0), their r values would be distinct, since s is already unique for each r. The scalar analytic identity theorem would force the remaining equation to hold identically on an interval. Thus

    A f(r)=c0-B f(eta(r))                                (3)

would hold on an interval. Differentiating shows eta' is nowhere zero on a smaller interval: A f'(r)=-B f'(eta(r))eta'(r), and all other factors are nonzero.

The two expressions in (3) describe the SAME oriented regular plane curve, using r as parameter. On the left its signed curvature is kappa(r)/|A|>0. On the right it is sign(eta') kappa(eta(r))/|B|, since multiplication by -B is still orientation-preserving in the real plane. Therefore eta'>0. The corresponding oriented arclength curvature derivative is now unambiguous on both expressions. By the similarity invariance in Lemma 1,

    I(r)=I(eta(r)).

Strict decrease in (1) forces eta(r)=r throughout the interval. Equality of the curvatures also gives |A|=|B|, but this extra conclusion is not needed for the final contradiction. Equation (3) now says

    (A+B)f(r)=c0.

Differentiation and f'!=0 force A+B=0, which gives c0=0, contrary to the stated hypothesis. Thus no such accumulation occurs, proving isolation. QED.

In particular the argument handles A+B=0 without an exception: the constant in the physical equatorial equation is -1, not zero. It does not begin by assuming that a non-discrete analytic set is an arc; the local implicit function and one-variable identity theorem explicitly supply the arc.

## Lemma 3: local discreteness of the complete equatorial zero set

Let Pi={z=0}. For every point of Pi outside K_plus union K_minus, the two principal radii are positive real numbers

    r=sqrt((x-2)^2+y^2-1),
    s=sqrt((x+2)^2+y^2-1).

Since the ORIGINAL plane equals one on Pi, the equation U=0 is

    A f(r)+B f(s)=-1.                                   (4)

It has isolated positive-radius solutions by Lemma 2. Moreover each prescribed positive pair (r,s) has at most two real planar preimages:

    x=(s^2-r^2)/8,
    y^2=r^2+1-(x-2)^2.                                 (5)

If distinct planar zeros accumulated at a point outside the disks, their radii would converge to the corresponding positive-radius solution of (4). Isolation would force all sufficiently near radii to be exactly that same pair. Formula (5) permits at most two points with those radii, contradicting accumulation of distinct points. Therefore the equatorial zero set is locally discrete in Pi minus the full disks.

Its intersection with any compact subset of that domain is finite. Indeed an infinite sequence in such a compact subset would have a limit point there, and continuity of U would make the limit another zero, contradicting local discreteness. No statement of uniform global finiteness at infinity or at the source disks is needed.

## Proof of the complete enclosure theorem

Suppose a bounded open D satisfied the two conditions of the selected statement. Its planar section O=D intersect Pi is a nonempty bounded open subset of the real plane. Its relative planar boundary is compact and obeys

    boundary_Pi O subset (boundary D) intersect Pi.

Because the FULL disks are compactly contained in D, this boundary is disjoint from them by positive distance. The complete zero trace hypothesis places it in the equatorial zero set of Lemma 3. Thus boundary_Pi O is finite.

This is impossible for a nonempty bounded open planar set. Choose a point x0 in O. For each unit planar direction v, let rho(v) be the endpoint of the connected interval of positive t for which the ray x0+t v initially remains in O. Openness gives rho(v)>0 and boundedness gives rho(v)<infinity. The point x0+rho(v)v belongs to boundary_Pi O: points of O approach it along the ray, and if it were interior the interval could extend farther. Distinct v produce distinct boundary points. Hence boundary_Pi O is infinite, contradiction. QED.

This uses no connectedness of D, no connectedness of its boundary, and no assumption that an enclosing component crosses the vertical symmetry plane. It retains all boundary sheets and applies to a union of separate material enclosures just as it does to a connected enclosure.

## Helmholtz, radiation and physical-return scope

For completeness, each R satisfies grad R=(X-c-i e3)/R, grad R dot grad R=1 and Delta R=2/R off its full branch disk. Substitution therefore gives (Delta_X+1)(exp(iR)/R)=0 there. On the connected branch domain, the chosen analytic root has the uniform large-distance expansion

    R(r theta)=r-theta dot(c+i e3)+O(r^-1),

with differentiated remainders. Thus each summand in q is outgoing and has far field exp(theta_z)exp(-i theta dot c), multiplied by its coefficient, in the exp(ir)/r convention. No angular modes or tail terms are discarded. In physical coordinates the Helmholtz equation is (Delta_x+k^2)q=0 and the field remains outgoing.

If an admissible D compactly enclosed both full disks and satisfied U=0 on every physical wall, q would be a homogeneous outgoing candidate on its whole true exterior with the required complete Dirichlet trace. Exterior uniqueness would identify it as the actual scattered response to the ORIGINAL coefficient-one plane. The theorem blocks that wall condition for every A,B!=0. It does not presume any freedom to impose source coefficients as physical wall loads.

The inverse coordinate map returns disk centers +/-2e1/k, disk radii 1/k, and p_d=exp(ik d dot x_phys). Neither k, d, amplitude nor the smooth-obstacle class is changed. No field is evaluated through another solid: the explicit auxiliary field is used only where its branch formula is defined, and compact containment places all candidate exterior points there.

## Zero-coefficient cases are deliberately separate

The standalone theorem assumes A and B are BOTH nonzero. If one is zero, the equatorial equation can have a circle of zeros: one radius is fixed while the other varies. Therefore Lemmas 2–3 do NOT cover that case, and claiming equatorial discreteness for one source would be false. The existing one-center no-wall proof is a separate argument and is not needed for this V2 theorem. If both coefficients vanish, the incident plane itself is nowhere zero.

## Dependencies, first open arrow and reproducibility

The carrying proof uses only the two explicit derivatives of f, the elementary signed-curvature formula and its behavior under similarities, the real-analytic implicit function and identity theorems, the finite planar radius map (5), and the elementary boundary property of bounded planar open sets. All nontrivial calculations are displayed. No numerical residual, finite-mode equality, source deletion, or assumed complete wall is used. No external paper theorem is imported as a research black box.

The strict similarity invariant was proposed by the lead and independently checked in this role. The geometry reviewer separately reported the same invariant before seeing this version; that report is not substituted for an independent review of these complete bytes.

The first open ORIGINAL arrow remains: obtain or exclude a second complete admissible zero wall of an ACTUAL outgoing response to the fixed coefficient-one plane, outside the source families excluded here. This V2 rejects the selected two-source construction family under its explicit source-enclosure condition; it is not a solution of the original whole problem.

To reproduce, check formulas (1)–(5) and follow the local graph and planar-section arguments in order. No executable or package is required for these exact derivations. The initial equal-magnitude version remains preserved at the hash recorded above. Independent verification is still required before any scoped claim promotion.
