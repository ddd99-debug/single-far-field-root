# Exact beta² exposed-contact screen: independent hostile mathematical review

Verdict: **ACCEPTED in the precise exact-pair scope stated below.**

Classification: **AUDIT_FINDING_ONLY / independent nonauthor mathematical review.** This is not a native Rethlas service verdict, mathematical canonical acceptance, or a Lean certificate. No descendant, model service, verifier, Git, Goal, or runtime service action was used.

First real mathematical error: **none found** in the frozen statement, carrying implication, geometric construction, degree bound, or exact arithmetic. The conclusion does not rely on the decimal angle display or on an old verdict.

## Scope accepted and not accepted

For the two exact rational degree-eight beta² profiles specified in phase_074/SUBMITTED_STATEMENT_REQ2.md, with centers ±2e3, the boundaries have an actually exposed transverse intersection circle at a contact height in the recorded interval. The angle between the two actual outward normals on that circle is an irrational multiple of pi. Consequently the two exact sound-soft obstacles cannot have identical full complex far fields for the same fixed coefficient-one incident plane. The stated normalization returns this conclusion to every fixed original k>0 and d, for the prescribed rotated/scaled pair.

No whole-family F exclusion, neighborhood exclusion for arbitrary real or nonzonal controls, original-class uniqueness, exact counterpair, or resolution of the original alternative is accepted or inferred. C080 residual bounds and the rest of phase_074 assertions A-D were not reviewed. C040 is not needed for the implication used here and was not substituted for C033.

## Frozen inputs and executable checks

The exact six requested screen files were read. The full original C033 file was read, including the entire finite-boundary-order lemma, Lemmas A-E, and the physical hypotheses. The exact phase_074 statement was read to verify the definition of the two obstacles and all 18 rational controls.

The supplied MANIFEST entries all match their files. In particular:

- PROOF.md SHA256: `1a17f7654cbfb86be18ca4285e32da7766d383627fee7c4c1df7fa0b5ead2900`.
- contact_screen.py SHA256: `1256c57afdc7d22cb90ed87594fae3f053b585d0ee83f3fd42d000e85cd4fe71`.
- C033 SHA256: `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c`.
- phase_074 statement SHA256: `70d9a3f09fde0f679b579031e925b79b0b3145159a0462f6b536dd05f2060b95`.

The original program was inspected before execution. It writes `Path(__file__).with_suffix('.json')`. A byte-identical copy named `contact_screen_replay.py` was therefore placed in this review directory, at the same directory depth as the original. Its native source lookup resolves to the same actual phase_074 file, while its JSON is written only here as `contact_screen_replay.json`. No code or output was silently substituted. Re-execution succeeded, and the replay JSON is semantically identical to the frozen JSON. See `replay_output.txt`.

A second implementation, `independent_check.py`, does not import or execute the original arithmetic. It uses unrounded rational de Casteljau evaluation of the Bernstein controls, their degree-seven derivative controls, 85 exact inverse bisections, a separate decimal-rational height bracket, 36-term exact rational arctangent sums with next-term remainder bounds, and trial-factorization totients. It exhausts every reduced numerator for every eligible denominator. Its successful receipt is `INDEPENDENT_RECEIPTS.json`; stdout is `independent_run_output.txt`.

Before/after SHA256 checks confirm the six frozen screen files and both native source dependencies remained byte-for-byte unchanged. All generated files are confined to this review directory.

## 1. The contact is in the actual common fluid

Every Bernstein basis function is nonnegative on t in [0,1] and the basis sums to one. The controls lie in [-1/5,9/5], giving 29/5 <= R <= 39/5. The profile is a polynomial in omega3, so the positive radial graph about its own center is a smooth analytic embedded sphere with a well-defined solid and outward normal.

The derivative identity is R'(u)=4 sum_j (beta_(j+1)-beta_j) B_j^7((u+1)/2). Every adjacent difference has absolute value at most 2, so |R'|<=8 and |grad_S R|<=8. For y=c e3+R omega, c=±2, the outward normal direction N=R omega-grad_S R satisfies

    y dot N >= R(R-2)-2|grad_S R| >= (29/5)(19/5)-16 = 151/25 > 0.

The origin is inside each solid because it is distance 2 from its center. Along any ray from the origin all boundary crossings are transverse exits, by the strict positive dot product. A ray cannot reenter. Thus both solids are strictly star-shaped about the common origin. Their individual exteriors and their common exterior are connected: each exterior point can move radially to a large sphere, which connects all such paths. At any shared boundary point, a short radial outward path lies outside both solids. Hence every shared boundary point considered here belongs to the boundary of the unbounded common exterior E. The proof does not evaluate the opposite field on a wall inside its solid.

## 2. Own-wall parameters, normals, and transversality

The parameters are separately defined by z=2+u r(u)=-2+v s(v). They are not a common spherical parameter. On the two selected branches, the interval monotonicity checks certify A=R+wR'>0. The branch endpoint values cover z in [1/2,1], so the inverses used in the bisection exist on the actual radial surfaces.

The independent implementation certifies a contact in

    0.57834608998 <= z0 <= 0.57834609,

with F(left)<0<F(right). The frozen code gives the substantially tighter bracket printed in its proof. All sign decisions are rational. The independent broad interval already proves rho²>33 and A±>6.

For a point with cylindrical radius rho, N has meridian components (A rho/R, B), with B=wR-(1-w²)R'. Since A/R>0, the actual outward normal direction is positively proportional to (rho,t), t=RB/A. Differentiating q(z)=R(w(z))²-(z-c)² gives q'=-2t. Therefore F'=2(t_minus-t_plus). Independent bounds are

    3.5816282659331824 < F' < 3.5816282661039542

(the displayed decimals summarize retained rational endpoints). The strict positive derivative isolates the contact locally and makes the two walls transverse. Rotation yields a full smooth embedded circle, open in the local intersection and closed by compactness, hence a connected component of the transverse intersection set. It is exposed by the preceding argument.

The exact intervals prove t_plus<0<t_minus and Q=rho²+t_plus t_minus>32. Thus the outward-normal angle is acute, and its tangent is rho(t_minus-t_plus)/Q. The positive scaling of each normal is essential and has been verified.

## 3. Algebraic equations and the joint degree bound

The contact solves

    f(u,v)=v s(v)-u r(u)-4=0,
    g(u,v)=s(v)²-r(u)²-8u r(u)-16=0.

Both leading profile coefficients are nonzero. Thus the total degrees are exactly 9 and 16; in particular g is not the less useful degree-18 radius equation. On the diagonal in the local coordinates z_plus=2+u r(u), z_minus=-2+v s(v), g=-F. The determinant is

    det D_(u,v)(f,g) = A_plus A_minus F'(z0) > 0.

This proves an isolated complex common zero, not merely a real crossing.

The possibility of other common components does not invalidate the argument. Let h=gcd(f,g) over Q. If h vanished at the present point, grad f=f0 grad h and grad g=g0 grad h there, forcing the determinant to vanish. Hence h does not vanish at this point. The coprime quotients retain it and have degrees m<=9,n<=16. Coprimeness over Q suffices over C: a common complex component of rational polynomials would force their elimination resultant to vanish identically over Q, hence a nontrivial gcd over Q by Gauss's lemma.

After a generic rational linear coordinate change, the leading coefficients in the eliminated variable are nonzero constants. The resultant is nonzero. In each Sylvester determinant term there are n coefficients of the first polynomial and m of the second; the sum of their eliminated-variable degrees is mn. Their other-variable degree is therefore at most 2mn-mn=mn. Choose the projection also to separate the finitely many common zeros. There are at most mn<=144 distinct common zeros. Two independent such rational projections show the coordinates are algebraic.

For K=Q(u,v), characteristic zero supplies [K:Q] distinct embeddings. The images of the coordinate pair are distinct common zeros. Since h(u,v) and the Jacobian are nonzero, their images remain nonzero; all conjugates survive the gcd removal. Therefore the JOINT degree [K:Q]<=144 is justified. No multiplication of separate degree bounds is being hidden here.

## 4. The exact angle has the claimed field membership

The formula

    cos(2 theta) = 2(rho²+t_plus t_minus)² /
                  ((rho²+t_plus²)(rho²+t_minus²)) - 1

uses no square root. Here rho²=r(u)²(1-u²) and both t-values are rational functions in u,v with nonzero denominators. Consequently cos(2 theta) lies in K. It is unnecessary, and was not asserted, that the unit normal coordinates or cos(theta) themselves belong to K.

If theta/pi=a/b in lowest terms and b>2, zeta=exp(2 pi i a/b) is primitive of order b. The cyclotomic irreducibility fact gives degree phi(b), while its real trace field has index two: zeta is nonreal, the trace field is real, and zeta satisfies a quadratic over it. Thus [Q(cos(2 theta)):Q]=phi(b)/2<=144 and phi(b)<=288. The cyclotomic factor/mod-p argument given in the proof is the standard valid proof: otherwise distinct integer factors acquire a common factor modulo p, contradicting the squarefreeness of X^b-1 when p does not divide b. Cases b=1,2 are outside the certified acute interval and are also covered by enumeration.

## 5. Exhaustion and trigonometric enclosure are valid

For n=product p^a,

    phi(n)²/n = product p^(a-2)(p-1)² >= 1/2.

All odd-prime factors are >=1; only p=2,a=1 contributes 1/2. Thus phi(b)<=288 implies b<=165888. This is an a priori exhaustive bound, not an arbitrary cutoff.

The frozen sieve gives 576 eligible denominators, maximum 1260. Trial factorization independently gives exactly those summary values. The original width condition ensures at most one integer numerator lies in the interval for each denominator, and floor(b*lower), floor(b*lower)+1 cover all possibilities, including endpoint equality. The independent computation additionally tests all 85,459 reduced positive numerators below their denominator. There are no hits.

The original fixed-grid interval operations are outward enclosures. Fraction floor division correctly rounds negative values down; negated floor gives ceilings. Multiplication tests all four endpoint products, reciprocal is used only away from zero, the square routine handles intervals crossing zero, and integer-square-root lower/upper bounds enclose the true square root. The arctangent routine sums signed interval terms and adds/subtracts a valid next-term upper bound. Machin's identity fixes pi on the correct branch, and pi's denominator interval is positive. No floating point enters a decision.

The independent rational result is

    49209441265499 / 500000000000000
        <= theta/pi <=
    49209441268047 / 500000000000000.

This interval contains the much narrower frozen interval. Both are disjoint from all allowed rational angles. Independent full-numerator enumeration finds 31/315 nearest, at a certified distance at least

    194799726437 / 31500000000000000 > 6.18e-6.

The large gap is a display of the result; the proof of irrationality is the exhaustive algebraic denominator bound and exact disjointness.

## 6. C033 was checked as a proof premise in its actual scope

C033 assumes bounded open one-sided C-infinity obstacles with connected individual exteriors, full Dirichlet trace zero on each entire boundary, outgoing scattered fields, and equality of full complex far fields for the same coefficient-one plane. It defines E as the unbounded component of the common exterior. Its transverse set T includes only points on boundary(E), and its angle uses the actual outward normals. Those are exactly the hypotheses established and used here.

Its equality-of-fields argument uses outgoing spherical harmonics outside a large sphere and unique continuation only through E. The real component of each physical total field cannot vanish on any open subset of its connected exterior, because on x=(2 pi N/k)d it tends to 1.

The finite-boundary-order lemma is carried in full, not replaced by an old verdict. I checked the weighted identities with H=int v²w, I=int |grad v|²w², J=int (X dot grad v)²w. They yield

    s H'=(n+2)H+I/2,
    s I'=(n+2)I+8J+B,
    B=int_boundary (X dot nu)|grad v|²w².

The sign of B is correct: the Rellich vector has boundary flux -(X dot nu)|grad v|². The displaced center y=A r² e_n makes X dot nu>=0 on the required graph cap. The weight comparisons and three-radius logarithmic convexity give a dyadic growth bound with summable O(r) losses; infinite vanishing contradicts it. The harmonic lift exp(kt)u is valid for (Delta+k²)u=0.

The no-tangent-secondary-sheet lemma uses a smooth extension only to define jets; every PDE identity and every open vertical segment used for the zero trace stays on the true solution side. An accumulating open zero set forces all jets of the gap quotient to vanish. Its leading jet is the normal derivative of the first homogeneous harmonic Taylor polynomial; zero Dirichlet and normal data on a plane force that polynomial to vanish, a contradiction. The two tangent orientations, propagation of coincident patches, and compactness of T are consequently justified without hidden cavity continuation.

At a transverse exposed point, equality on E gives equality of all boundary jets by taking limits from E. The first nonzero common jet is a harmonic polynomial vanishing on the two tangent planes. Expanding along their intersection line and choosing its highest nonzero axial power gives a planar homogeneous harmonic polynomial vanishing on two lines. Its zero-line angle, and hence the outward-normal angle, is rational in units of pi. Continuity into pi Q gives constancy on a connected component. This is the specific carrying implication required by the screen; the proof does not assume analytic continuation across an arbitrary smooth wall.

## 7. Consequence and review boundary

The exact exposed circle's irrational angle contradicts the rational-angle implication under equal far fields. Hence the exact beta² pair is excluded. The transformation y=k R^T x preserves exposure, smoothness and normal angles, sends the coefficient-one incident wave to exp(i y3), and scales far fields by k^-1 with the stated rotation. Equality is therefore equivalent before and after normalization.

This closes the exact endpoint screen at the level of this independent nonauthor review. It does not close the original inverse-scattering uniqueness problem, certify a broad family exclusion, or replace a requested native verifier/formalization stage.
