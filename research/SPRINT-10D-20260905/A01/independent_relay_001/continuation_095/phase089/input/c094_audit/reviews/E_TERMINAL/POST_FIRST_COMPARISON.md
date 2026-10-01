# E_TERMINAL post-freeze comparison

Assessment of the bounded comparison: VERIFIED_IN_REVIEW.

The first report and its binding remain byte-for-byte unchanged. This supplement records new, expressly authorized exposure to two frozen reports and expands an estimate already present in the submitted proof. It does not replace the candidate or retrospectively change the first review.

## Exact new exposure and scope reconciliation

After my first report was frozen, I read exactly these two additional review reports, and checked their hashes before using them:

| Report | SHA-256 |
|---|---|
| B_SECTION/FIRST_REPORT.md | 81e3612a2cc88445a27749231c5e61752c533bfee1644037451a0709ed0cf5f0 |
| A_MATRIX/FIRST_REPORT.md | 81661003d882b49d4c9e7193f37731fa8aa6f789604a585f2bdf2ab5a008d491 |

No C_TORUS or D_DEGREE draft, first report, or other finding was opened. I did not need to open A's or B's supporting code/calibration files for this bounded reconciliation. Their execution descriptions below are therefore attributed to their frozen reports; my own initial executions remain independently documented in my first packet.

B_SECTION gives VERIFIED_IN_REVIEW only to its reconstructed N/R/J/K to Module II chain, in the stated local analytic axisymmetric spaces. It read the torus and return modules but explicitly assigns them NOT_REVIEWED at its independent reconstruction depth. Its positive local result is not a second terminal review. B independently identifies the same line 1364 defect as EXPOSITION_ONLY, using a round scaling perturbation. Its Fraction calibrations test translation, scaling, a quadratic map, a pure modulus variation and norm-controlled high Laurent modes. Those tests support its local formula reconstruction; they do not test the physical torus return. B preserved the failed first diagnostic script and the correction of a float-producing negative integer power. That correction concerns B's diagnostic code, not a repair of the submitted proof.

A_MATRIX gives VERIFIED_IN_REVIEW to the base matrix, its all-mode completion, the two real controls and the Hilbert-space interface. It assigns actual deformed propagation, the nonlinear iteration, SECTION, and the terminal modules NOT_REVIEWED. A separately wrote a polynomial recurrence for multiplication by P_3 and assembled the operator by direct complex trace composition. Its independently coded directed calculation and the later author-code replay agree on both compatibility columns and the determinant signs. Their different reported contraction bounds, below .351069 and .288140 respectively, are compatible: each is a sufficient upper bound below one, not an asserted invariant of the inverse.

A's exposure qualification is material and retained. Author formulas and the mc/A/rhs code were visible before A's independent assembly was frozen. Consequently its implementation is separately written and independently executed, but is not assembly-first blind evidence. My and B's exact-source replays are source replays; they must not be counted as additional independent implementations of A's matrix. None of these qualifications negates the directed inequalities, and none authorizes an extension of A's scope to the nonlinear or global construction.

The common conclusion about line 1364 is supported by the explicit estimate below, not by agreement between reviewers.

## The existing Leibniz estimate, with every space displayed

All notation here refers to the frozen proof, especially lines 1355–1376. Let p=1/4. Fix tau in a compact positive interval [tau_-,tau_+]. The geometry is in the same sufficiently small twelve-derivative neighborhood on the meridian annulus; sigma has the same fixed positive lower bound. Set

    A(z) = Lambda_(X_z) - Lambda_b,
    f_z = f composed with R_z,
    g = (Lambda_X - Lambda_b) f.

For a zonal polynomial f, the submitted covariance identity gives, coefficientwise and by holomorphic continuation,

    g_z = A(z) f_z.                                           (P1)

The bounded Sobolev operator is A(z) and each of its operator derivatives, not the entire differentiated product on an undifferentiated H^(1/2) datum. The already proved variational inverse and its differentiated coefficient formulas yield, for 0<=q<=r,

    ||partial_z^q A(z)||_[H^(1/2) -> H^(-1/2)] <= C_r epsilon. (P2)

Here the required C^2 norms of the first q rotated-embedding derivatives are controlled by the finite map derivatives discussed at lines 1359–1361. Every positive derivative of the spherical reference embedding vanishes in the covariant embedding parameterization. Differentiating the inverse therefore gives finite products of uniformly bounded inverses with at least one O(epsilon) coefficient or embedding derivative. For q=0, (P2) is N's existing small-perturbation estimate. These are exactly the operator-derivative bounds invoked before J1. They use direct differentiation, not a Cauchy estimate dividing by a new angular margin.

The frozen product formula now gives the literal valid inequality at z=i tau:

    ||partial_z^r g_z||_H^(-1/2)
       <= sum_(j=0)^r binom(r,j)
          ||partial_z^(r-j) A(z)||_[H^(1/2) -> H^(-1/2)]
          ||partial_z^j f_z||_H^(1/2)
       <= C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2). (P3)

The zeroth-order bound is also available:

    ||g_z||_H^(-1/2) <= C epsilon ||f_z||_H^(1/2).            (P4)

To convert these inequalities without changing angular width, diagonalize the y-axis rotation generator in each degree-l harmonic space. If a_lm are the coordinates of the normalized zonal harmonic in that basis, define

    M_(l,j)(tau) = sum_(m=-l)^l m^(2j) |a_lm|^2 exp(-2tau m).

For j=0, this is P_l(cosh(2tau)). For j>0 it is the squared L2 norm of the j-th differentiated rotated zonal harmonic. Different harmonic degrees remain orthogonal. The frozen estimates at lines 1366–1368 give, uniformly for the stipulated positive tau interval,

    M_(l,0) <= C exp(2tau l) (l+1)^(-1/2),
    M_(l,j) <= l^(2j) M_(l,0),
    M_(l,0)+M_(l,r)
       >= c_r exp(2tau l) (l+1)^(2r-1/2).                  (P5)

For clarity, the last lower bound is precisely the submitted Laplace-integral argument. In the 2r-th tau derivative of A(t,tau)^l, where A=cosh(2tau)+sinh(2tau)cos t, all terms are nonnegative: odd derivatives contribute an even total number of A' factors, and even derivatives are positive multiples of A. For sufficiently large l, retain (l)_(2r) A^(l-2r)(A')^(2r) and restrict t to a fixed multiple of (l+1)^(-1/2). On this interval A'/A has a uniform positive lower bound and A^l has its Gaussian lower bound. Integration produces l^(2r) exp(2tau l)/(l+1)^(1/2). The finitely many smaller l are handled by M_(l,0) after decreasing the constant. No unrecorded high-degree lower bound is needed.

Using the equivalent spherical Sobolev weights (l+1)^(2s), the input side of (P3) is bounded as follows:

    ||partial_z^j f_z||_H^(1/2)^2
       = sum_l (l+1) |f_l|^2 M_(l,j)(tau)
       <= C_j sum_l exp(2tau l)(l+1)^(2j+1/2)|f_l|^2
       = C_j ||f||_A_tau^(j+1/4)^2
       <= C_j ||f||_A_tau^(r+1/4)^2,   j<=r.               (P6)

On the output side, combining the zeroth and r-th derivatives gives

    ||g_z||_H^(-1/2)^2 + ||partial_z^r g_z||_H^(-1/2)^2
       = sum_l (l+1)^(-1)|g_l|^2 [M_(l,0)+M_(l,r)]
       >= c_r sum_l exp(2tau l)(l+1)^(2r-3/2)|g_l|^2
       = c_r ||g||_A_tau^(r-3/4)^2.                      (P7)

Equations (P3), (P4), (P6), and (P7) imply

    ||(Lambda_X-Lambda_b)f||_A_tau^(p+r-1)
       <= C_r epsilon ||f||_A_tau^(p+r),   p=1/4.          (P8)

Completing the polynomials by density gives exactly J2. Endpoint-width norms can be obtained by the smaller-width limit and Fatou argument already stated at line 1376.

Only r=0 and r=4 are used downstream at line 1372. The required embedding derivatives and regular gauge/potential derivatives fit the existing twelve-derivative neighborhood, with the same fixed pole disks and positive sigma_*. This derivation does not request an unrestricted-r estimate from only twelve derivatives. It adds no assumption of analytic continuation beyond the controlled boundary with a uniform spare width, no altered incident class, no new physical boundary condition, and no replacement exterior inverse. The same differentiated-product argument treats the analytic multipliers as stated at line 1370. The input derivatives in (P6) are exactly what the following paragraph of the frozen proof supplies.

Thus the classification remains EXPOSITION_ONLY: line 1364 is literally inaccurate if attached to the whole differentiated product, while J1 and the immediately following moment comparison already prove the needed J2 with the correct domain. The round-scaling countertest applies to the inaccurate sentence, not to (P8). A new theorem or a later repair is not being substituted for an absent carrying argument.

## Common-ball and slab check for the actual finite family

VERIFIED_IN_REVIEW — the following is a geometric/spectral hypothesis check. It is independent of whether the common outgoing field has already been constructed.

Work in the normalized coordinates used in the frozen proof. The central outer sphere has b>6.9 and the central inner sphere has a<.71. The existing sufficiently-small neighborhood quantifiers permit the real central walls to be kept within 1/10 of these respective spheres, uniformly throughout the section and feedback construction. Explicitly, on the outer real circle the displacement is bounded by sup|Phi-bw|; on the inner circle it is bounded by sup|Phi-bw|+b|Q-qbar|. These bounds tend to zero in the frozen construction. Choosing a smaller permitted neighborhood is not a change of target or a new structural hypothesis.

The orientation-preserving near-sphere embeddings then give

    A contained in B_1(0),
    B_(34/5)(0) contained in B,

since .71+.1<1 and 6.9-.1=34/5. The containment of the inner ball follows from the boundary staying outside that ball and the unchanged degree around the origin; it does not assume that a general original obstacle is star shaped. In particular the actual fluid difference region

    G = B minus closure(A)

contains the entire annulus 3<|y|<34/5. The common tori are outside a containing central ball and cancel from the set difference between A union C and B union C. Their locations cannot decrease either this annulus or the size of B.

For every direction e, that annulus has projection width 68/5. Hence any affine slab containing G, or containing both full obstacles, has thickness at least 68/5. Any ball containing G or both obstacles has radius at least 34/5, regardless of its center: the distance between almost antipodal points of the outer annulus approaches 68/5. Translation and rotation cannot circumvent these lower bounds. Returning to physical coordinates divides these lengths by k.

The already inspected primary Stefanov–Uhlmann paper states the common-ball sufficient bound kR<pi in its discussion of the Colton–Sleeman result; its actual main theorem instead uses Vol(O_+ minus O_-)<omega_n k^(-n). Both are inapplicable here. The common-ball requirement fails for every possible enclosing center because kR>=34/5>pi. This uses the original source already downloaded and read in the first packet: https://www.math.purdue.edu/~stefanop/publications/obst.pdf. I have not silently replaced its volume theorem by an unconditional nesting theorem.

The standard thin-slab spectral test can also be checked directly, so no uncertain citation is needed. If a bounded smooth domain G lies in an affine slab of width h and v belongs to H_0^1(G), extend v by zero to that slab. The one-dimensional Dirichlet inequality along the normal lines, followed by integration over the other coordinates, gives

    integral_G |grad v|^2 >= (pi/h)^2 integral_G |v|^2.

Therefore a nonzero Dirichlet solution of (Delta+k^2)v=0 is impossible when h<pi/k. In the candidate difference shell, every containing slab has h>=68/(5k)>pi/k. The check is in every direction, including the fixed incidence direction. A theorem requiring both obstacles to fit in such a slab also fails because the larger central component alone has this width. The fact that the common torus tubes are individually thin does not make their union with B, or the fluid difference shell, thin.

There is a stronger direct diagnostic for an improvement based on the first two Dirichlet eigenvalues. Let L=19/5, and put chi(r)=sin(pi(r-3)/L) on 3<r<34/5, zero outside. The two real functions

    v_l(y)=chi(|y|)Y_l0(y/|y|)/|y|,   l=0,1,

belong to H_0^1(G). Their L2 and energy cross terms vanish by harmonic orthogonality. Integration by parts in r gives, for l=0,1,

    Rayleigh(v_l)
      = pi^2/L^2 + l(l+1) [integral chi(r)^2/r^2 dr]/[integral chi(r)^2 dr]
      <= 25 pi^2/361 + 2/9
      < 144278/159201 < 1,

where the strict rational comparison uses pi<22/7. The same upper bound holds on their two-dimensional span, so the variational principle gives lambda_2(G)<1. In physical coordinates it gives lambda_2(G)<k^2. Consequently a small-domain uniqueness argument requiring k^2 to lie below the first or second Dirichlet eigenvalue of this actual difference region cannot apply. Domain monotonicity gives the same failure for any ball containing it. This test uses exact test functions and inequalities; no numerical eigenvalue is asserted.

This does not purport to exclude every theorem about arbitrary geometric classes, nor a theorem whose hypotheses concern a different object. In particular, a condition on both obstacles or their entire difference region must not be replaced by a condition on just one small component. The check addresses the precise common-ball and slab mechanisms above, in addition to the original volume and axis-alignment tests.

## Retrieval and provenance limits for this supplement

Native theorem search was again used first for the common-ball/slab question and returned no applicable theorem. The subsequent web search located bibliographic references to Gintides's improvement, but the primary DOI and publisher page could not be retrieved. I have therefore not imported that paper's theorem or treated a secondary numerical cutoff as an independently checked premise. The direct geometric bound and two-dimensional Rayleigh test above do not depend on that unavailable source. Colton's survey PDF was opened for a locator search only; no unexamined theorem from it is used here. These source-provenance items are NOT_REVIEWED beyond the stated locator scope. Actual raw retrieval results are retained in the post-first binding JSON, without adding a new paper or candidate file.

No new original counterexample search, new model role, verifier call, code execution, environment change, or edit of the first packet occurred. The explicit estimate and geometric tests are audit elaborations of the frozen claim and its existing neighborhood, not a replacement proof object. The additional frozen-review exposure is recorded in the supplement binding.
