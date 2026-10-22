# R005 C009: actual-log damping and the exact multiplier integrability criterion

Status: AUTHOR_RESEARCH. Independent author challenge of main M_GLOBAL_ACTION_REGULARIZATION_SCREEN_005, not a review acceptance. All original fields, full kernels, actual turns and the particular disk cover are unchanged. No nonauthor C report was read.

## 1. What the main obstruction does prove

The main screen correctly rejects the inference from a constant COMBINED action to absolute integrability of its separate source summands. It also correctly proves that a nonzero bounded holomorphic function on a complete exterior w-domain cannot decay faster than every inverse power uniformly in all directions: inversion at infinity gives a removable singularity and a first nonzero Taylor coefficient. The factor xi^m alone gives only power decay in the other mixed coordinate and does not control actual N.

The last limitation can be repaired on the actual S without any unknown integrability. The remaining exponential-coordinate issue cannot be repaired merely by invoking a general bounded holomorphic multiplier. A precise necessary-and-sufficient boundary condition for such a multiplier is proved below.

## 2. A legal actual-S factor removes every fixed polynomial deck loss

Use the same canonical

    A=R-2log rho, Q=1+A, Re Q>=1+delta>1,
    xi=e^{-A}=rho^2/P.

For integers m,J>=0,

    B_(m,J)=xi^m Q^{-J}                                (1)

is a single-valued bounded holomorphic function on S itself, not only its universal cover. It has the original actual angular limits and exact full angular mean B_(m,J)(s0).

Since R=Q+(2log rho-1), there is a fixed C such that 1+|R|<=C|Q|. Also

    |N|<= (|Im R|+pi)/(2pi)<=C(1+|R|).

Consequently

    (1+|N|)^J |Q|^{-J}<=C_J.                         (2)

On either mixed face, with the unbounded coordinate of modulus r, |P| is comparable to 1+r because the source coordinate lies on compact Gamma and both coordinate distances from a0 are bounded below. Hence |xi|^m<=C_m(1+r)^{-m}. For each specified polynomial majorant in r and N, taking m,J sufficiently large removes those polynomial factors globally. No E|N| assumption is involved, and the actual R has not been dropped.

This is a scoped improvement of the attempted regularizer, not a refutation of the main screen. It leaves exp(C sqrt r+|Re eta c|) on the z-source face and its reflected companion on the other face.

## 3. The logarithm of the actual deck already is integrable

There is a direct bound stronger than the mere finiteness of N almost everywhere. Let C0=log Q be the principal logarithm, defined because Re Q>1. Its imaginary part has absolute value less than pi/2, and its real part is log|Q|>=0.

If C0=sum a_n zeta^n on the actual disk cover, Parseval applied to the real and imaginary parts on circles gives equal squared oscillations about their means:

    integral |Re C0-Re C0(0)|^2
      =integral |Im C0-Im C0(0)|^2 <= pi^2.

Thus C0 belongs to H2. In particular its boundary real part is in L2 and

    log(1+|R_b|)<=C+log|Q_b|,
    log(1+|N|) in L2(mu).                             (3)

This proof is the paid C005 calculation restated here for the new application. It controls logarithmic deck losses; it does not imply a first moment of N or an exponential moment of the coordinate logarithm x.

## 4. A precise full-source absolute weight

For a regular mixed arrival choose a measurable finite characteristic path from its physical source basepoint to its endpoint, realizing its actual integer. Define W>=1 to be one plus the absolute values of its plane term and the absolute source integrals of the separate X, Y and Z terms from R004 B/MIXED_ACTION_FULL_SOURCE_001. Thus, for example, the quadratic contribution is

    integral_Gamma integral_Gamma |q(a)conj(q(h)) Z_(a,h,e)| ds_a ds_h.

This W is finite at each such finite arrival by the compact-path endpoint estimates. An even stronger weight puts absolute values inside the characteristic path integrals; the same argument applies to either choice when specified. The weight depends on the fixed actual q and selected actual paths, not on a density optimization.

Paths with uniform growth bounds can be chosen as follows. Depart each physical source point transversely through a fixed smooth exterior collar; follow that compact parallel curve to a fixed anchor; use a fixed large exterior circle and then the radial segment to a distant endpoint. For bounded endpoints use a finite family of compact path charts and a final transverse collar segment. Add the required actual integer turns on a fixed compact exterior loop at the anchor. A measurable choice uses the first chart or an argument in one fixed half-open interval; no path is required to depend globally smoothly on the endpoint.

The base paths have uniformly bounded winding; the added integer is N+O(1). Their length is at most C(1+r+|N|). Along the distant radial part, |Re eta w|<=max(C,|Re eta c|), and |w|<=C+r. Repeated turns occur in a compact set. The exact kernels remain at most polynomial in the continued logarithm, with the actual accumulated turns retained.

At the initial and final collar pieces, the absolute source integral of the only Cauchy factor is bounded by C(1+|log epsilon|), integrable in the transverse path distance epsilon. The fixed z-source logarithm has uniformly finite arclength integral. In the derivative terms its factor z-a also prevents any additional nonintegrable diagonal product. The complete J/E series and compact q then give, for some fixed finite exponents,

    W <= C(1+r)^K(1+|N|)^K
            exp[C sqrt(1+r)+|Re eta c|].              (4)

The analogous estimate holds on the w-source face. This is an absolute upper bound on the full terms, not a claim they realize that size. Cancellation between path or source contributions may make the exact W smaller.

The actual two-phase source inequality at the endpoint yields, for bounded source z,

    |Re eta c|<=C sqrt(1+r)+C log(2+r)+log(1+|R_b|).

Combining (3)-(4) shows that the ONLY unproved moment needed by this particular absolute majorant, after polynomial damping, is a square-root coordinate moment. In particular

    integral_(Mixed) sqrt(1+max(|z_b|,|w_b|)) dmu < infinity       (5)

would imply log W is integrable. Condition (5) has not been proved. The old logarithmic coordinate integrability does not imply it.

## 5. Exact disk-cover multiplier criterion

Let W>=1 be any finite measurable weight on the SAME angular circle with normalized Lebesgue measure. Then the following are equivalent:

    (i) There is a nonzero bounded holomorphic B on the disk such that
        integral W |B_b| < infinity.
    (ii) integral log W < infinity.                  (6)

This is proved here directly; no retrieved outer-factor theorem is imported.

Necessity. Normalize ||B||_infinity<=1. If B has a zero of order l at zero, write B=zeta^l C; the maximum principle on circles and passage to their limit give |C|<=1 and C(0)!=0. The subharmonic mean inequality for log|C| gives

    integral -log|C(r exp(it))|dt/(2pi)<=-log|C(0)|.

Bounded holomorphic angular limits exist by the already read angular theorem. Fatou's lemma gives integral -log|B_b|<infinity; in particular B_b is nonzero almost everywhere. Pointwise,

    log W <= log^+(W|B_b|)-log|B_b|
           <= W|B_b|-log|B_b|.

The assumed weighted integrability proves (ii).

Sufficiency. Put ell=log W in L1, ell>=0, and define

    F(zeta)=integral_(circle) (xi+zeta)/(xi-zeta) ell(xi) dtheta/(2pi),
    B(zeta)=exp[-F(zeta)].                            (7)

For each compact disk the kernel is uniformly bounded, so F is holomorphic. Its real part is the nonnegative Poisson integral of ell; hence B is zero-free, |B|<=1 and B(0)=exp(-integral ell)>0. At every Lebesgue point of ell the Poisson integral tends to ell non-tangentially. B is bounded holomorphic and has angular limits almost everywhere, so |B_b|=exp(-ell)=1/W almost everywhere. Thus integral W|B_b|=1. This proves (6).

The criterion is sharper than the failure of a particular polynomial damping factor. Even allowing an arbitrary bounded holomorphic function on the actual disk cover cannot provide absolute Fubini for a specified weight W unless its logarithm is integrable. Conversely an actual proof of log W integrability constructs a concrete regularizer immediately.

The construction (7) need not descend from the disk to S: automorphy and periods have not been checked. Nevertheless it is on the same actual cover and preserves its exact bounded holomorphic means, as allowed in the main weighted-moment formula. If a multiplier on S itself is required, (1) is already legitimate, while descent of (7) is an additional question. No new arrival probability is substituted.

## 6. What regularization would and would not buy

If log W were paid, (7) would justify the absolute source/angular interchanges for the specified terms. Multiplication by xi^m B would retain a bounded holomorphic full-circle mean. It would not license a conditional-face mean: an indicator of a selected mixed face is not holomorphic. One must still assemble the appropriate full action identities on both faces/corners or keep the restricted integrals without replacing them by the global mean.

Nor would it make the mixed interior phase vanish. The complete jump U^ee=U^ie-(i/2)A_t[q] remains. The R004 endpoint derivative cancellation remains automatic, and the complete off-diagonal quadratic kernel remains signed. A valid Fubini step is therefore a necessary analytic repair for this proposed mechanism, not a proof of M.

There is a useful exact integration-by-parts check of a claimed stronger cancellation. On a fixed characteristic path write L=p a and M=p^{-1} b. Both endpoint zero equations give a=b=1 at both ends. The complete action differential is

    f dg-g df=d(a-b)+a db-b da-2 eta (1-a)(1-b)dw.     (8)

To derive it, retain the plane term -2eta, the two full linear terms and the full L dM-M dL term before integrating. The integral of d(a-b) is zero because a-b=0 at both endpoints, but the other terms in (8) remain. The condition LM=1 holds only at the endpoints or on the separate actual zero curve, not along the characteristic path. A004's nontrivial source-product fiber makes clear that no continuous fixed-z path of T=LM-1 zeros can be inserted. Thus neither (8) nor endpoint products cancel the complete W without an additional estimate.

## 7. Independent judgment and concrete next step

The main global action screen has correctly located a real unsupported implication. Its polynomial-deck limitation admits the legal repair (1)-(2); that repair does not address characteristic exponential growth. A blanket assertion that an actual-cover bounded multiplier always solves the remaining problem is false without the exact condition (6).

A concrete next calculation is to estimate log W for the complete, source-integrated action along the explicit canonical path family, rather than only its absolute kernel majorant. One can either prove the sufficient actual half-power coordinate moment (5), or prove cancellations in the FULL path/source integrals lowering log W to C(1+x+log(1+|N|)), whose angular integrability is already available. This is an actual-source asymptotic task with a definite target estimate. It cannot be replaced by declaring the combined action constant, by changing the source density, or by assuming smooth traces analytically continue.

First unpaid line of this repaired action method: log W is integrable for the fixed actual source and the actual angular arrivals. Even after that line is proved, the mixed jump and sign/correlation step remains separate. The first open arrow for M remains exclusion of a positive-mu actual mixed collar.

## Search and reading provenance

The main M005 and A003/A004 bodies and the full R003/R004 action bodies were read in full; paths, hashes and ranges are in the C ledger. Native SEARCH_005 returned arXiv:2110.06379, Lemma 5.10, as a matching outer-function formula. The primary PDF web text was inspected, including the complete lemma and its context; the paper only cites its source [20, p.146] there and gives no proof of that lemma. The attempted local PDF download failed with an authentication error, saved in runtime/DOWNLOAD_2110_06379_FAILURE.txt. No bypass was attempted. That paper is not an imported theorem; section 5 supplies the needed elementary proof in full. Actual web returns WEB_007/008 and the native request/return are retained.

Reproduce (2), the log-Q Parseval estimate, the canonical finite path bounds with actual turns, both directions of (6), and the uncollapsed integrand (8). No numerical or whole-problem verification claim is made.
