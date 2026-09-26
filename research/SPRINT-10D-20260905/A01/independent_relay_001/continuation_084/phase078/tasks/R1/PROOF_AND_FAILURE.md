# C084 R1: whole-component attempt and exact boundary-motion test

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Configured Astra/ultra; effective backend UNVERIFIED. Author support only. No independent verifier was called. The original problem remains UNRESOLVED.

## 1. Exact objects and scope

The original fixed k>0, d and coefficient-one incident plane p(x)=exp(ik x dot d) are unchanged. Assume hypothetically that original admissible obstacles D1,D2 have identical full complex far fields. Their physical total fields Uj are defined only in Gj=R3 minus closure(Dj), with their true one-sided boundary traces. Agreement is known in the unbounded common exterior E. Other common-fluid components may disagree.

An additional admissible A is separately specified and satisfies C083 COVER and MATCH. These assumptions supply the unique smooth homogeneous selected field F_A on G_A, equal to the available original branch on each forced component. They do not supply WALL. Write R=F_A|Sigma for Sigma=boundary(A), q=partial_nu F_A, and fix a complete connected component Sigma0 of Sigma. The material-to-fluid normal is nu. Other components of Sigma are retained throughout.

Dependencies actually used: C083 selection proof I, including Lemmas 1--5, for the true-domain selected field and smooth boundary trace; the original constant-coefficient Helmholtz equation and elementary real implicit-function theorem. C083's already established own-wall/foreign-wall distinction is reused as a diagnostic, not reproved. C033 and B4 were inspected only at the precise dependency entry points recorded in SEARCH_AND_EXPOSURE.md. No external paper result is a premise.

## 2. First attempted whole-component implication and its failure

The attempted implication was:

> Closed Sigma0 plus a homogeneous exterior selected field allows one to treat the bounded solid behind Sigma0 as a complete homogeneous Helmholtz region, and thereby derive a spectral or signed flux obstruction to R=0.

This is unsupported at its first extension step. F_A is only supplied in G_A. COVER covers that exterior by the true Gj, not the material enclosed by Sigma0. In particular an enclosed common solid can carry neither original physical field. If Sigma0 is followed from a selected Uj face in a disagreement H, its continuation can enter the foreign solid D_(3-j), where Uj is available, or an agreement component Q, where both fields agree. A later encounter with Dj can require U_(3-j). Analytic continuation of Uj through Dj is not supplied by equality in a different common-fluid component. All these possibilities concern the full component; none is excluded by its compactness or closure.

Artificially filling this gap by an interior extension would introduce its own Cauchy compatibility problem. Cutting the component into true-fluid regions also creates complete cap and old-wall terms. There is no justified cancellation unless the fields actually agree in both value and same-oriented normal derivative on a true fluid interface. Hidden U1-U2 values and normal derivatives remain unknown. This argument never assumes finitely many intersections of smooth compact walls.

The correct pre-WALL distributional formula is

    <(Delta+k^2)(1_G_A F_A), phi>
      = integral_Sigma [q phi - R partial_nu phi].             (2.1)

For an original zero extension Wj it is qj delta_Gammaj. Therefore the difference retains the complete source (2.1) and subtracts the complete original-wall source. The value term in (2.1) is not removable before R=0. A compact difference obtained by cutting an actual field has zero pairing with every entire Helmholtz test automatically; this is not injectivity of either the full source or its individual face terms. The known physical sphere cut is only a short historical control for this failure and is not reproduced as a new result.

No claim that the attempted implication is refuted within the unknown distinct original same-data class is made. The finding is a missing implication, not an admissible counterpair.

## 3. Exact boundary-only repair normal form

This is a local diagnostic requested after the whole-component attempt failed. It is not a proposed replacement of the original target.

### Statement

Let F=u+iv be a C-infinity complex field on a true open neighborhood of x0, with F(x0)=0. For the application F is a fixed selected original Helmholtz branch on that neighborhood. Let Psi(y,t) be smooth real normal coordinates for a reference surface, y in R2, with Psi(0,0)=x0. Suppose partial_t(F composed with Psi)(0,0) is nonzero.

Choose a constant phase alpha so that for

    f=Re(exp(-i alpha)F composed with Psi),
    g=Im(exp(-i alpha)F composed with Psi)

one has f_t(0,0)>0 and g_t(0,0)=0. There exist a neighborhood B of 0 and a unique smooth real a:B->R with a(0)=0 and

    f(y,t)=0 iff t=a(y).

Define the exact remaining scalar trace

    h(y)=g(y,a(y)).                                          (3.1)

A real normal graph in this neighborhood makes the complete complex trace zero on an open surface patch if and only if its displacement is a(y) and h vanishes identically on that patch. At a zero point on this graph,

    rank D(f,g) = 1 + rank Dh.                              (3.2)

Consequently rank two gives a one-dimensional zero set locally and forbids a zero hypersurface through that point. Rank one at a point does not suffice for any open zero hypersurface.

### Proof

The real implicit-function theorem applied to f, with f_t nonzero, gives a and uniqueness. It is an exact equation, not a first-order cancellation. Substituting into g proves (3.1) and the asserted if and only if. Differentiation gives

    D_y a = -D_y f/f_t,
    D h = D_y g - (g_t/f_t)D_y f,

where derivatives on the right are evaluated at (y,a(y)). In the Jacobian of (f,g), subtract (g_t/f_t) times its first row from its second. The new second row is (Dh,0), while the first row has its last entry f_t nonzero. This proves (3.2). If Dh is nonzero, its zero set in the two-dimensional y-plane is a smooth curve by the real implicit-function theorem. Its graph in physical space is one-dimensional, so it cannot contain an open two-dimensional wall patch. This also proves the ordinary rank-two zero-set assertion directly. QED.

### Shared-factor version

On the neighborhood where f_t is nonzero, put rho(y,t)=t-a(y). If h is identically zero, the integral remainder formula gives

    F(Psi(y,t))=rho(y,t) B(y,t),
    B(y,t)=integral_0^1 partial_t F(Psi(y,a(y)+s rho(y,t))) ds.

B is complex, smooth, and nonzero after shrinking the neighborhood, because its value on the graph has nonzero rotated real part. Conversely this factorization with B nonzero makes rho=0 exactly the zero hypersurface. With an affine reference chart and F real analytic, the implicit functions and factors are real analytic. With arbitrary smooth normal coordinates only smooth regularity is claimed.

This factorization does not make F have constant complex phase. B may have a phase varying along the wall. Thus the plane-wave prohibition of constant phase on a physical open region does not rule out this factorization.

### Meaning for boundary motion

The result applies only where the chosen branch remains fixed and physically defined throughout the displacement neighborhood. It does not permit evaluating Uj inside Dj. It does not assert that an arbitrary global deformation of A preserves COVER, MATCH, the forced-component graph, or the same selected branch in a hidden component. Even a local rank-two obstruction can be evaded by a proposed global wall avoiding that neighborhood; it is not a global nonexistence proof.

## 4. Exact hostile test: first-order degeneracy is not a wall

The following is an auxiliary entire Helmholtz model, not a coefficient-one-plane scattering field:

    F(x,y,z)=sin(kz)+i[cos(kx)-cos(ky)].                      (4.1)

Both displayed real functions solve (Delta+k^2)w=0 by direct differentiation. At the origin F=0, the Jacobian rows are (0,0,k) and (0,0,0), and q=partial_z F=k nonzero. Thus the real rank is one.

For sufficiently small |kz|, the exact first trace equation sin(kz)=0 forces z=0. The remaining scalar residual is

    h(x,y)=cos(kx)-cos(ky)
          =-2 sin(k(x+y)/2) sin(k(x-y)/2).

In a sufficiently small neighborhood its zero set is exactly x=y or x=-y. Hence the complete complex zero set consists of two crossing lines in z=0, and contains no wall patch. The residual begins with (k^2/2)(y^2-x^2), so first-order rank degeneracy misses the obstruction.

The attempted SymPy execution failed because SymPy is not installed. Its source and observed failure are preserved. No installation or runtime substitution occurred. The repaired standard-library test verifies exact rational Taylor jets through stated degrees and the origin Jacobian. The full analytic conclusion above is proved by the exact trigonometric identity, not by finite-jet agreement. Neither execution claims a physical counterexample.

## 5. Actual physical walls evade the rank-two condition

Let U be any actual original sound-soft field, and let x be a smooth boundary point. Since U vanishes on the whole original wall, every tangential derivative is zero. The true exterior gradient obeys

    grad U = q nu,
    grad Re U = Re(q) nu,
    grad Im U = Im(q) nu.                                  (5.1)

Thus rank two is impossible on the original wall, and rank is one wherever q is nonzero. The set where q is nonzero is relatively open and dense on each original boundary component. For if q vanished on an open wall patch, U and its normal derivative would both be zero there. Extending U by zero across that patch has no value or normal distributional source. It is a weak homogeneous Helmholtz solution on a full small ball, hence smooth and analytic there, and zero on an open half-neighborhood. Interior continuation makes U zero on its connected physical exterior. This contradicts the original coefficient-one incident plane and outgoing O(1/r) scattered asymptotics. Therefore q cannot vanish on any open wall patch, proving density.

If a full new component with R=0 lies inside a true analytic branch domain, the same tangential calculation forces its gradients to have rank at most one everywhere; at regular points it has the shared factor of Section 3. No hypothesis of the original problem excludes such shared factors away from original walls. Excluding them globally is a substantive missing physical step, not a consequence of generic transversality. At points q=0 the first-order normal form does not apply; their analysis cannot silently be omitted from a whole-component proof.

The exact outer condition remains (partial_r-Lambda_out)F_A=(partial_r-Lambda_out)p on an enclosing sphere. The nonhomogeneous p has never been dropped. Neither a constant-phase auxiliary field nor the model (4.1) is substituted for it.

## 6. Full-component accounting and terminal effect

The argument retains every complete candidate boundary component, all original material sources, both Cauchy data on any hidden fluid interface, and the original incidence. It requires no finite subdivision of Sigma0 by original walls. Its failure is precisely that these retained global constraints supply no proved exclusion of the shared zero factor along a closed admissible component. Pure local rank and normal displacement cannot create the missing physical data.

New arrow established in this support packet: the exact boundary-only correction separates into one solved real displacement and the scalar residual (3.1), with the rank-two obstruction and the rank-one hostile example. This is an elementary local diagnostic, not new whole-component evidence or a new pair-level reduction. No nonendpoint A was constructed, no global R(A)=0 obstruction proved, and no original hypothesis was removed.

Exactly one first open arrow remains for this lane:

    Actual original same-data pair plus COVER+MATCH
      -> exclusion or exact realization of a closed admissible nonendpoint
         zero-boundary completion of the selected field.

Recommendation to the lead: do not spend another stage strengthening the rank/normal-form criterion. It has reached the same missing actual whole-wall input and should remain a diagnostic while the main effort pivots to a route with a direct original-pair constraint or actual fixed-plane realization.

## 7. Reproducibility

Read COMMON_INPUT, the complete USER_ATTACHMENT, and the original problem. The C083 selection proof provides the complete boundary/domain conventions. Check Sections 2--5 by direct Green integration, the real implicit-function theorem and elementary differentiation. Run normal_form_jet_test.py with the already installed interpreter named in the task boundary; its log records its exact limited scope. normal_form_test.py and normal_form_test_FAILED.log preserve the unavailable-SymPy attempt. No independent verification, numerical certificate, formal proof, or terminal original result is claimed.
