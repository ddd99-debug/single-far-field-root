# R008 A001: positive local two-phase source data and its unavoidable annular forcing

RH_MODE = RETHLAS_ONLY. Independent author work, not a final audit.
Keep the original preselected k,d, coefficient-one p, both actual phases, both complete walls, the full resonant kernel, and all source remainders.

## 1. Exact setting and dependencies

Assume conditionally the same legal strictly nested equal-data pair. Let

    Aphys=D_+\cl(D_-), L=Delta_x+k^2,
    U=U_-|Aphys, Uc=overline(U),
    q_-=partial_(nu_-) U_-, q_+=partial_(nu_+) U_+.

The common exterior identity gives U_- = U_+ outside D_+. Since Gamma_+ lies inside the genuine fluid G_-, U_- and its normal derivative extend there and agree with the exterior traces of U_+. Thus U has zero value on BOTH annular walls and annular outward normal derivatives -q_- on the inner wall and q_+ on the outer wall. The conjugate phase has their complex conjugates. It is not a second illumination and is not assumed outgoing.

These facts and the full annular-kernel interface are reconstructed in the fully read R002 I/INTERFACE_CHECK.md. The complete characteristic source jumps were read in R002 N2b. The only new use of the original disk is the lower comparison proved in A001_ORIGINAL_DISK_COMPARISON.md.

No statement here identifies the zero interior branch of the OUTER layer representation with U in Aphys. That branch is zero inside D_+; the actual INNER field on Aphys is a nonzero resonant field. They are different objects.

## 2. Lemma: every open actual source arc sees two independent phase traces

### Statement

For any nonempty open arc I of the original inner wall and any c=(c1,c2) in C^2,

    c1 q_- + c2 bar(q_-)=0 on I  ==> c1=c2=0.             (2.1)

Consequently if psi>=0 is a smooth wall weight positive on some open subarc, then

    G_psi=int psi [[|q_-|^2, bar(q_-)^2],
                   [q_-^2, |q_-|^2]] ds

is positive definite. More explicitly, writing I0=int psi |q_-|^2 ds and J0=int psi q_-^2 ds,

    lambda_min(G_psi)=I0-|J0|>0.                          (2.2)

### Proof using only the original fixed plane

Set W=c1 U_-+c2 overline(U_-), a linear combination of the two phases of this ONE experiment. It solves the real-coefficient Helmholtz equation, has zero Dirichlet trace on the original wall, and under the premise has zero normal trace on I.

Extend W by zero across a small smooth portion of I. The zero value makes the extension H1 locally, and zero conormal derivative removes the distributional wall term; hence it solves L W=0 across the patch. Constant-coefficient Helmholtz solutions are analytic: multiplying the solution by exp(kt) in one extra mathematical variable gives a distributionally harmonic function, whose mollified mean-value formula and local Poisson estimates give harmonic analyticity. This is a regularity proof, not a restoration of the three-dimensional scattering problem. Since the extended function is zero on an open side, its analytic continuation is zero near I and then throughout connected G_-.

At infinity the actual scattered field and its conjugate are O(|x|^{-1/2}). For any fixed real s, take x=s d+t d_perp with t->infinity. The exact original plane has p(x)=exp(iks). Therefore W=0 implies

    c1 exp(iks)+c2 exp(-iks)=0 for every real s.

At s=0 and s=pi/(2k) the two equations force c1=c2=0. No incident direction or wavenumber has been varied. The transverse observation sequence uses only the original field's given far-field decay.

For any c,

    c*G_psi c=int psi |c1 q_-+c2 bar(q_-)|^2 ds.

If this vanishes, smoothness and positivity of psi give the premise on a nonempty open arc, so c=0. The displayed eigenvalues I0+/-|J0| prove (2.2). There is no uniform lower gap over all legal obstacles, even with k,d fixed.

## 3. Corollary on an actual Delta_det !=0 original-mu collar

Take the collar and chart chi from the first note. The exact lower measure comparison is

    d nu_C(t)>=c_a k_h(t)dt.

Choose a nonnegative smooth beta supported in a compact subinterval of (-1,1), positive on an open interval, and <=1. On the original wall define the smooth compactly supported weight

    psi(b)=(c_a/2) k_h(chi(b)) |chi'(b)| beta(chi(b)).      (3.1)

The absolute derivative converts arc length to dt. This gives psi ds<=nu_C after pulling back the chart. Thus

    int_(E_C) |c1 q_-(z_b)+c2 bar(q_-(z_b))|^2 dmu
       >= c*G_psi c >= lambda_min(G_psi)|c|^2.             (3.2)

Both phases and the actual source are essential for the strict matrix statement. Delta_det !=0 supplies the continued analytic collar; (2.1) itself holds on every nonempty original smooth source arc. This is a local quantitative restriction on the ORIGINAL mu source data, not an averaged free loading or a changed scattering experiment.

In particular a positive collar source term cannot be set to zero by identifying the arriving phases with conjugates at an off-physical mixed point. The conjugates in (2.1)-(3.2) are the actual physical SOURCE densities at z_b, where that relation is legitimate.

## 4. A materially different attack: try to turn the positive source term into a homogeneous two-wall test

For c!=0 let

    u_c=c1 U+c2 Uc,
    q_(c,-)=c1 q_-+c2 bar(q_-),
    q_(c,+)=c1 q_++c2 bar(q_+).

Choose any smooth test T_c on cl(Aphys) with the following actual boundary values:

    T_c=psi overline(q_(c,-)) on Gamma_-,
    T_c=0 on Gamma_+.

Such a test exists without solving a resonant equation: extend the smooth trace into a small inner tubular collar and multiply by a smooth normal cutoff whose support misses the outer wall. This is an adjoint mathematical test, not a physical auxiliary incidence.

The bilinear second Green formula, with Lu_c=0 and u_c=0 on both walls, gives exactly

    int_Aphys u_c L T_c dx
       =int_Gamma- T_c q_(c,-)ds-int_Gamma+ T_c q_(c,+)ds
       =int_Gamma- psi |q_(c,-)|^2 ds
       =c*G_psi c>0.                                    (4.1)

The signs use n_A=-nu_- on the inner wall and n_A=nu_+ on the outer wall. No conjugation is hidden in the bilinear identity; it has already been placed in the prescribed T_c trace.

The actual field u_c is nonzero in Aphys by the same unique-continuation argument. Cauchy-Schwarz therefore yields the explicit residual bound

    ||L T_c||_(L2(Aphys))
       >= [c*G_psi c]/||u_c||_(L2(Aphys))>0.              (4.2)

For example ||u_c||_2<=sqrt(2)||U||_2 |c| gives the coarser lower bound

    ||L T_c||_2>=lambda_min(G_psi)|c|/(sqrt(2)||U||_2).

Thus the attempted line

    choose L T_c=0 with these inner/outer boundary traces  (FAIL-3)

is false under the conditional pair hypotheses. It contradicts the exact positive identity (4.1). This is an actual-source Fredholm obstruction, rather than a failure to find a convenient test. It quantifies the body remainder which any test carrying that positive local source datum MUST retain.

The same original u_c remain in the full Dirichlet eigenspace at k^2. In particular U and its conjugate are independent there; equivalently the real and imaginary parts furnish two independent real eigenfunctions. We do not assume the kernel is absent or simple. This conditional multiplicity observation is not presented as a new exclusion of the allowed general resonant case.

## 5. Keep ph forcing and the complete outer-wall contribution

In characteristic coordinates p=exp(lambda z+eta w), lambda eta=-k^2/4. For a holomorphic multiplier h(z),

    L(ph)=4 eta p h'.                                   (5.1)

Whenever such a test is defined and smooth on the annulus, the same full Green formula reads

    4 eta int_Aphys u_c p h' dx
       =int_Gamma- p h q_(c,-) ds
        -int_Gamma+ p h q_(c,+) ds.                      (5.2)

The body term and the outer-wall term both remain. We make no claim that a global holomorphic h can realize the localized boundary data in section 4. If a proposed homogeneous substitution removes either term while keeping the positive inner datum, (4.1) identifies the exact unpaid/false step. A vanishing pullback along a complex zero graph does not make the area integral in (5.2) vanish.

This is why the second attack does not close M: (3.2) gives positive original source data, but the complete physical annular system has the nonzero response (4.1) available to balance it. The calculation has not produced a sign contradiction with that response.

## 6. Scope, failed line, and reproduction

This note establishes source trace independence, a strictly positive local original-mu Gram bound, and the nonzero residual required for a precisely specified class of two-wall tests. It does not forbid an arbitrary homogeneous test with DIFFERENT outer boundary data; its outer source term then remains in (4.1). It does not assert that source restrictions from other global mechanisms are impossible.

M remains open. These are conditional N2 restrictions only; no reduction of nonnested X2 or identification of hidden fluid components is supplied. The original CB2D quantifiers remain unchanged.

Exactly one selected first open arrow: turn the complete original two-wall source equations into a contradiction with the existence of a regular Delta_det !=0 original-mu collar, retaining the forced response rather than deleting it.

Reproduce the two original plane frequencies along x=s d+t d_perp; the zero-extension Cauchy argument; the eigenvalues I0+/-|J0|; the local measure minorant; and both normal signs in (4.1). No numerical computation, new physical incidence, spectral truncation, independent verifier, or formal proof is claimed.
